"""Offline incremental learning: each document runs on the tree learned so far, with fake models."""

import json
import os
import shutil
import sys
import tempfile
import threading
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch

from rdr_engine.learned import CONTEXT_KEY
from rdr_service.backend import RDRBackend
from rdr_service.server import make_server
from skill_agent.experiments import episode_filename, load_run
from skill_agent.http import HTTPStatusError
from skill_agent.learned_features import JudgeError, judge_context
from skill_agent.models import ModelResponse
from skill_agent.storage import read_json, write_json
from trace_learner.incremental import IncrementalLearner
from trace_learner.passing import PassingTraces, affected_tasks
from trace_learner.pipeline import load_learner_config
from trace_learner.records import Interrupted, episode_key, was_interrupted
from trace_learner.report import incremental_report
from trace_learner.verifier import VerifierSession
from trace_learner.workspace import SkillWorkspace

ROOT = Path(__file__).resolve().parents[2]
MARKER = "Always list AcroForm fields with pypdf get_fields() first."
USAGE = {"input_tokens": 3, "output_tokens": 1, "cached_input_tokens": 0, "cost_usd": 0.0}
TASK = "Extract the requested information from this PDF"
# Learning order. As in VAREX, the task sentence is the same; only the PDFs (materials) differ.
ORDER = ["forms_a", "names", "forms_b", "totals"]
MATERIALS = {"forms_a": "PDF text layer: an application with form fields Name and Date",
             "names": "PDF text layer: a list of names", "forms_b": "PDF text layer: a claim with form fields",
             "totals": "PDF text layer: a totals table"}


def call(name, arguments):
    return {"role": "assistant", "content": None, "tool_calls": [
        {"id": "c1", "type": "function", "function": {"name": name, "arguments": json.dumps(arguments)}}]}


class AnswerTool:
    definition = {"type": "function", "function": {"name": "answer", "parameters": {
        "type": "object", "properties": {"saw_guidance": {"type": "boolean"}}}}}

    def __init__(self, session):
        self.session = session

    async def execute(self, arguments):
        self.session.answer = arguments
        return {"saved": True}


class Session:
    def __init__(self, task):
        self.prompt, self.answer = task["task"], None
        self.tools = {"answer": AnswerTool(self)}

    async def collect(self):
        return self.answer

    async def close(self):
        pass


class Adapter:
    snapshot_fingerprint = "toy-pdf-v1"
    system_prompt = "Extract data from the PDF."

    async def prepare_runtime(self):
        return {}

    def tasks(self, split, limit=None):
        return [{"id": name, "task": TASK} for name in ORDER][:limit]

    async def open_session(self, task, **_):
        return Session(task)

    def judge_materials(self, task):
        return MATERIALS[task["id"]]

    def score(self, records, output_dir):
        return {"summaries": [], "document_metrics": []}


class Hooks:
    """Form documents pass only if the worker saw the learned guidance; the others always pass."""

    benchmark = "toy PDF extraction"

    def __init__(self, adapter):
        self.adapter = adapter

    def outcomes(self, records, output_dir):
        return {episode_key(r): not r["task_id"].startswith("forms")
                or bool((r["prediction"] or {}).get("saw_guidance")) for r in records}

    def ground_truth(self, task):
        return {"saw_guidance": True}

    async def rescore(self, task, prediction):
        return {"passed": prediction.get("saw_guidance") is True}

    async def open_inspection(self, task):
        return Session(task)


class AgentModel:
    """The worker: reports whether the learned guidance was in its prompt, then finishes."""

    calls, refuse_at = 0, None  # Call number (counted across instances) that the provider refuses.

    async def complete(self, messages, tools):
        AgentModel.calls += 1
        if AgentModel.calls == AgentModel.refuse_at:
            raise HTTPStatusError(429, "openrouter.ai")
        if messages[-1]["role"] == "tool":
            return ModelResponse({"role": "assistant", "content": "done"}, dict(USAGE), {})
        return ModelResponse(call("answer", {"saw_guidance": MARKER in messages[0]["content"]}), dict(USAGE), {})


class VerifierModel:
    """The inspector: one instance per diagnosed episode."""

    episodes, refuse_next = 0, False
    script = [
        call("compare_with_ground_truth", {}),
        call("rescore", {"prediction": {"saw_guidance": True}}),
        call("submit_diagnosis", {"diagnosis": {
            "attribution": "skill_missing", "failing_turn": 0, "root_cause": "form fields were never read",
            "proposal": {"kind": "replace", "target_node_id": 2, "guidance_text": MARKER,
                         "conditions": [{"new_feature": {
                             "name": "lf_form_fields", "description": "The input document has form fields."}}],
                         "rationale": "Form PDFs need field extraction."}}}),
    ]

    def __init__(self):
        VerifierModel.episodes += 1
        self.turn = 0

    async def complete(self, messages, tools):
        if VerifierModel.refuse_next:
            VerifierModel.refuse_next = False
            raise HTTPStatusError(429, "openrouter.ai")
        self.turn += 1
        return ModelResponse(self.script[min(self.turn, len(self.script)) - 1], dict(USAGE), {})


class BroadThenNarrowVerifier(VerifierModel):
    """First proposes a condition true for every PDF; told it matched a passing document, a narrower one."""

    prompts = []

    async def complete(self, messages, tools):
        response = await super().complete(messages, tools)
        # A retry's feedback is in the system prompt of a fresh inspection, or in the last user
        # message of a continued one (decision I13).
        feedback = next((m["content"] for m in reversed(messages) if m["role"] == "user"
                         and "PREVIOUS ATTEMPT" in (m.get("content") or "")), "")
        if self.turn == 1:
            BroadThenNarrowVerifier.prompts.append(messages[0]["content"] + feedback)
        retry = "PREVIOUS ATTEMPT" in messages[0]["content"] or bool(feedback)
        if self.turn >= len(self.script) and not retry:
            broad = json.loads(json.dumps(self.script[-1]))
            arguments = json.loads(broad["tool_calls"][0]["function"]["arguments"])
            arguments["diagnosis"]["proposal"]["conditions"] = [
                {"new_feature": {"name": "lf_is_pdf", "description": "The input is a PDF."}}]
            broad["tool_calls"][0]["function"]["arguments"] = json.dumps(arguments)
            return ModelResponse(broad, dict(USAGE), {})
        return response


class JudgeModel:
    cut_off_next = 0  # Answer this many times as if it ran out of output tokens.

    async def complete(self, messages, tools):
        if JudgeModel.cut_off_next:
            JudgeModel.cut_off_next -= 1
            return ModelResponse({"role": "assistant", "content": "Let me think"}, dict(USAGE),
                                 {"finish_reason": "length"})
        names = tools[0]["function"]["parameters"]["required"]
        visible = messages[1]["content"].split("<visible_context>")[1]
        return ModelResponse(call("report_features", {
            name: "true" if name == "lf_is_pdf" or "form fields" in visible else "false" for name in names}),
            dict(USAGE), {})


class IncrementalTests(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.skill = self.root / "pdf"
        shutil.copytree(ROOT / "skills/pdf", self.skill)
        store = self.root / "store"
        server = make_server(RDRBackend(store), port=0)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()

        def close():
            server.shutdown()
            server.server_close()
            thread.join()
        self.addCleanup(close)
        url = f"http://127.0.0.1:{server.server_port}"
        write_json(self.root / "receipt.json", RDRBackend(store).prepare(self.skill))
        write_json(self.root / "run.json", {
            "version": 1, "model": {"factory": f"{__name__}:AgentModel"},
            "benchmark": {"factory": f"{__name__}:Adapter"},
            "skill": {"id": "pdf", "full_markdown": str(self.skill / "initial.md"),
                      "receipt": str(self.root / "receipt.json"),
                      "resolver": {"factory": "skill_agent.resolvers:HttpSkillResolver", "options": {"base_url": url}}},
            "run": {"output_dir": str(self.root / "unused"), "split": "dev", "limit": None, "replicates": 1,
                    "concurrency": 1, "max_calls": 4, "timeout_seconds": 30, "skill_loading": "rolling",
                    "conditions": ["reduced"]}})
        write_json(self.root / "learner.json", {
            "version": 1, "mode": "incremental", "run_config": str(self.root / "run.json"),
            "skill_dir": str(self.skill), "output_dir": str(self.root / "learning"),
            "hooks": {"factory": f"{__name__}:Hooks"},
            "verifier": {"model": {"factory": f"{__name__}:VerifierModel"}, "max_calls": 6},
            "judge": {"model": {"factory": f"{__name__}:JudgeModel"}},
            "validation": {"enabled": True, "service_url": url, "store": str(store), "replicates": 2}})
        VerifierModel.episodes, VerifierModel.refuse_next = 0, False
        AgentModel.calls, AgentModel.refuse_at = 0, None
        JudgeModel.cut_off_next = 0

    def learner(self):
        return IncrementalLearner(load_learner_config(self.root / "learner.json"))

    async def test_passing_examples_and_impact_selection(self):
        tasks = {str(i): {"id": str(i), "task": "Read a PDF"} for i in range(10)}
        records = []
        for task in tasks:
            node = 3 if task == "8" else 2
            for replicate in range(2):
                records.append({"task_id": task, "condition": "reduced", "replicate": replicate,
                                "status": "completed", "events": [
                    {"type": "skill", "request": {"task": f"context {task}"},
                     "response": {"markdown": "Prior advice", "metadata": {
                         "case": {"operation": "read"}, "terminal_ids": [node]}}},
                ]})
        traces = PassingTraces()
        traces.add_round(0, 0, records, {episode_key(r): r["task_id"] != "9" for r in records},
                         tasks, lambda task: None)
        session = VerifierSession(task=tasks["9"], record=records[-1], hooks=None, workspace=None,
                                  passing_traces=traces)
        tool = session.tools["passing_examples"]
        self.assertEqual([item["task_id"] for item in (await tool.execute({"node_id": 2}))["examples"]],
                         ["7", "6", "5", "4", "3", "2"])
        self.assertEqual(await tool.execute({"node_id": 99}), {"examples": []})

        baseline = SimpleNamespace(schema=SimpleNamespace(features=["operation"]),
                                   render=lambda case: SimpleNamespace(markdown="Prior advice"))
        replay = AsyncMock(side_effect=lambda views, judge: [
            {**case, "changed": context in {"context 7", "context 8"}} for case, context in views])
        candidate = SimpleNamespace(replay_cases=replay, render=lambda case: SimpleNamespace(
            markdown="New advice" if case["changed"] else "Prior advice"))
        self.assertEqual(await affected_tasks(traces, baseline, candidate, None, {"8"}), ["7"])
        # One batch for every view; identical replicates are replayed once per task.
        self.assertEqual(replay.await_count, 1)
        self.assertEqual(len(replay.await_args.args[0]), 8)

    async def test_impact_selected_regression_blocks_candidate(self):
        learner = self.learner()
        learner.batches = learner.batches[:1]
        impacted = AsyncMock(return_value=["names", "totals"])
        validate = AsyncMock(return_value={"fixed": {"forms_a": True}, "regressions": ["names"],
                                           "passes": {}, "accepted": False})
        learner.validation["protected_limit"] = 1
        with patch("trace_learner.incremental.affected_tasks", impacted), patch(
                "trace_learner.incremental.validate_candidate", validate):
            await learner.learn()
        self.assertEqual(validate.call_args.kwargs["fixed_tasks"], ["forms_a"])
        self.assertEqual(validate.call_args.kwargs["protected_tasks"], ["names", "totals"])
        self.assertEqual(learner.rounds()["0"]["accepted"], [])

    async def test_a_later_document_is_passed_by_an_earlier_rule_without_the_inspector(self):
        learner = self.learner()
        state = await learner.learn()
        self.assertEqual((state["round"], state["batch_size"]), (4, 1))
        rounds = learner.rounds()
        self.assertEqual([rounds[str(i)]["tasks"] for i in range(4)], [[name] for name in ORDER])
        self.assertEqual([list(rounds[str(i)]["passed"].values()) for i in range(4)],
                         [[False], [True], [True], [True]])
        # forms_a: rule kept (v1); names: stored as worked fine (v2); forms_b: passes on v2 thanks
        # to the rule; totals: stored (v3).
        self.assertEqual([(rounds[str(i)]["version_before"], rounds[str(i)]["version_after"]) for i in range(4)],
                         [(0, 1), (1, 2), (2, 3), (3, 4)])
        self.assertEqual(rounds["0"]["accepted"], [0])
        self.assertEqual(VerifierModel.episodes, 1)  # Only forms_a ever reached the inspector.
        forms_b = read_json(learner.round_dir(2) / "run" / "episodes" / episode_filename("forms_b", "reduced"))
        judged = [e["response"]["metadata"]["feature_judge"]["values"] for e in forms_b["events"]
                  if e["type"] == "skill"]
        self.assertEqual(judged[0], {"lf_form_fields": "true"})  # From the materials, at the first step.

        # A fresh learner can reconstruct the examples from completed rounds.
        resumed = self.learner()
        traces = resumed._passing_traces(4, state["current_version"], [], {})
        node = next(node for node, examples in traces.by_node.items() if "forms_b" in examples)
        result = traces.examples(node, "forms_a")
        self.assertIn("forms_b", {example["task_id"] for example in result})
        example = next(example for example in result if example["task_id"] == "forms_b")
        self.assertTrue(example["guidance"])
        self.assertEqual(example["tree_version"], 2)
        self.assertEqual(example["round"], 3)

        status = learner.status()
        self.assertEqual((status["attempts"], status["passed"], status["diagnoses"], status["accepted"]),
                         (4, 3, 1, 1))
        final = SkillWorkspace(status["current_skill"])
        base = {"operation": ["extract_content"], "source_kind": "unknown"}
        self.assertIn(MARKER, final.render(final.case_for(
            base, judge_context(TASK, MATERIALS["forms_a"]))).markdown)
        self.assertNotIn(MARKER, final.render(final.case_for(
            base, judge_context(TASK, MATERIALS["names"]))).markdown)
        # The original skill is untouched; working folders of finished rounds are gone.
        self.assertFalse((self.skill / "compiled/learned.json").exists())
        self.assertFalse(any(learner.round_dir(i).joinpath("work").exists() for i in range(4)))
        self.assertFalse((learner.root / ".learning").exists())

        report = incremental_report(learner)
        self.assertEqual([(a["task_id"], a["passed"], a.get("rule")) for a in report["attempts"]],
                         [("forms_a", False, "1.1"), ("names", True, None), ("forms_b", True, None),
                          ("totals", True, None)])
        [rule] = report["rules"]
        self.assertEqual((rule["rule"], rule["decision"], rule["fixed"], rule["tree_after"]),
                         ("1.1", "accepted", {"forms_a": True}, 1))
        self.assertEqual((report["first_half"], report["second_half"]),
                         ({"passed": 1, "attempts": 2}, {"passed": 2, "attempts": 2}))
        self.assertEqual(report["costs"]["2 inspector"]["model_calls"], 3)
        self.assertIn("| 1 | forms_a | 0 | v0 | failed | skill_missing |",
                      (learner.root / "report.md").read_text(encoding="utf-8"))
        # Decision M2: calls and tokens of every role, the learner's own judge calls from their log.
        usage = report["usage"]
        self.assertEqual(usage["inspector"]["model_calls"], 3)
        self.assertEqual(usage["inspector"]["input_tokens"], 3 * USAGE["input_tokens"])
        self.assertEqual(usage["inspector"]["output_tokens"], 3 * USAGE["output_tokens"])
        worker_calls = sum(e["type"] == "model_response" for item in learner.rounds().values()
                           for r in load_run(learner.round_dir(item["round"]) / "run")[1] for e in r["events"])
        self.assertEqual(usage["worker (learning attempts)"]["model_calls"], worker_calls)
        self.assertGreater(worker_calls, 0)
        logged = (learner.root / "judge_calls.jsonl").read_text(encoding="utf-8").splitlines()
        self.assertTrue(logged)
        self.assertEqual(usage["judge (learner: stored cases, rules, condition tests)"]["model_calls"], len(logged))
        self.assertEqual(json.loads(logged[0])["input_tokens"], USAGE["input_tokens"])
        self.assertIn("checker re-runs: worker", usage)
        self.assertIn("## Model calls, tokens and latency", (learner.root / "report.md").read_text(encoding="utf-8"))

        # Every proposed rule is readable in full after each round (decision V1).
        round_log = (learner.round_dir(0) / "rules.md").read_text(encoding="utf-8")
        self.assertIn("### Rule 1.1: ACCEPTED", round_log)
        self.assertIn("Definition: The input document has form fields.", round_log)
        self.assertIn("> " + MARKER, round_log)  # The advice, untruncated.
        self.assertIn("Root cause: form fields were never read", round_log)
        self.assertIn("`lf_form_fields` = true", round_log)
        running = (learner.root / "rules.md").read_text(encoding="utf-8")
        self.assertEqual([line for line in running.splitlines() if line.startswith("## Round")],
                         ["## Round 1: forms_a (tree v0 -> v1)", "## Round 2: names (tree v1 -> v2)",
                          "## Round 3: forms_b (tree v2 -> v3)", "## Round 4: totals (tree v3 -> v4)"])
        self.assertIn("No rule proposed: every attempt passed.", running)
        # The kept rule's tree page shows the learned condition in plain English and the new advice.
        page = (learner.root / "versions" / "v1" / "tree.html").read_text(encoding="utf-8")
        self.assertIn("learned: The input document has form fields.", page)
        self.assertIn("Always list AcroForm fields", page)

        # Running again changes nothing and calls no model.
        again = self.learner()
        with patch.object(AgentModel, "complete", side_effect=AssertionError("worker called")):
            self.assertEqual(await again.learn(), state)

    async def test_an_interrupted_round_resumes_without_repeating_paid_steps(self):
        class Stop(Exception):
            pass

        async def interrupted(self, directory, outcomes):
            raise Stop

        with patch.object(IncrementalLearner, "_proposals", interrupted), self.assertRaises(Stop):
            await self.learner().learn()
        self.assertEqual(VerifierModel.episodes, 1)
        self.assertFalse((self.root / "learning" / ".learning").exists())  # The lock is released.
        state = await self.learner().learn()
        self.assertEqual(VerifierModel.episodes, 1)  # The saved diagnosis was reused.
        self.assertEqual(state["round"], 4)

    async def test_refused_inspector_and_checker_calls_are_retried_not_recorded(self):
        # 1. The inspector's call is refused: no verdict is saved and the round stays open.
        VerifierModel.refuse_next = True
        with self.assertRaisesRegex(Interrupted, "inspector"):
            await self.learner().learn()
        learner = self.learner()
        self.assertEqual(list((learner.round_dir(0) / "diagnoses").glob("*.json")), [])
        self.assertEqual(learner.state()["round"], 0)
        self.assertFalse((learner.root / ".learning").exists())
        # 2. The rerun diagnoses again; then the checker's first re-run (the worker's next call) is refused.
        AgentModel.refuse_at = AgentModel.calls + 1
        with self.assertRaisesRegex(Interrupted, "checker"):
            await self.learner().learn()
        self.assertEqual(VerifierModel.episodes, 2)
        self.assertFalse((learner.round_dir(0) / "ledger.json").exists())  # No decision was recorded.
        # 3. The rerun repeats only the refused re-run, keeps the rule and finishes every round.
        state = await self.learner().learn()
        self.assertEqual(VerifierModel.episodes, 2)
        self.assertEqual(state["round"], 4)
        rounds = learner.rounds()
        self.assertEqual(rounds["0"]["accepted"], [0])
        [diagnosis] = (learner.round_dir(0) / "diagnoses").glob("*.json")
        self.assertEqual(read_json(diagnosis)["diagnosis"]["attribution"], "skill_missing")
        [entry] = read_json(learner.round_dir(0) / "ledger.json")
        self.assertEqual((entry["decision"], entry["validation"]["fixed"]), ("accepted", {"forms_a": True}))

    async def test_a_refused_worker_attempt_is_repeated_not_counted_as_a_failure(self):
        AgentModel.refuse_at = 1  # The very first worker call (round 1).
        with self.assertRaisesRegex(Interrupted, "worker"):
            await self.learner().learn()
        learner = self.learner()
        self.assertEqual(list((learner.round_dir(0) / "run" / "episodes").glob("*.json")), [])
        self.assertFalse((learner.round_dir(0) / "outcomes.json").exists())
        self.assertEqual(VerifierModel.episodes, 0)  # The refusal never reached the inspector.
        state = await self.learner().learn()
        self.assertEqual(state["round"], 4)
        self.assertEqual([list(learner.rounds()[str(i)]["passed"].values()) for i in range(4)],
                         [[False], [True], [True], [True]])

    async def test_an_unusable_judge_answer_rejects_the_rule_documents_it_and_learning_goes_on(self):
        # Decision J6: round 1's first judge call is the rule's insertion. Cut off, its condition counts
        # as unknown, so the rule is rejected; the call is saved as evidence and learning continues.
        JudgeModel.cut_off_next = 1
        state = await self.learner().learn()
        learner = self.learner()
        self.assertEqual(state["round"], 4)  # All rounds finished.
        ledger = read_json(learner.round_dir(0) / "ledger.json")
        self.assertEqual(ledger[0]["decision"], "rejected")
        self.assertEqual(ledger[0]["insert"]["judged"], {"lf_form_fields": "unknown"})
        unusable = list((learner.root / "judge_evidence").glob("*-unusable.json"))
        self.assertEqual(len(unusable), 1)
        self.assertEqual(read_json(unusable[0])["finish_reason"], "length")
        report = incremental_report(learner)
        self.assertEqual(report["judge_answers"]["lf_form_fields"]["unusable"], 1)

    def test_what_counts_as_interrupted(self):
        for error in ("HTTPStatusError: HTTP 429 from openrouter.ai", "RuntimeError: HTTP 503 from x",
                      "JudgeError: judge response was cut off", "URLError: <urlopen error timed out>",
                      "ConnectionResetError: reset", "TimeoutError: read timed out",
                      # J7: a failed judge call, wrapped by the skill refresh (a wrong key is a 4xx).
                      "RuntimeError: skill refresh failed: judge call failed (HTTPStatusError: HTTP 401 from x)",
                      "RuntimeError: skill refresh failed: judge call failed (URLError: <urlopen error lost>)"):
            self.assertTrue(was_interrupted({"status": "failed", "error": error}), error)
        for outcome in ({"status": "failed", "error": None},  # The model simply never finished.
                        {"status": "budget_exhausted", "error": "TimeoutError: "},  # The episode's own budget.
                        {"status": "failed", "error": "cleanup failed: ConnectionResetError: x"},
                        {"status": "failed", "error": "HTTPStatusError: HTTP 400 from openrouter.ai"},
                        {"status": "completed", "error": None}):
            self.assertFalse(was_interrupted(outcome), outcome)

    def use_broad_verifier(self, changed_successes):
        config = read_json(self.root / "learner.json")
        config["verifier"]["model"]["factory"] = f"{__name__}:BroadThenNarrowVerifier"
        config["validation"]["changed_successes"] = changed_successes
        write_json(self.root / "learner.json", config)
        BroadThenNarrowVerifier.prompts = []

    async def test_rerun_mode_keeps_a_broad_rule_whose_changed_success_still_passes(self):
        # "names" passed on v0 and is stored; the broad rule (true for every PDF) changes its advice.
        self.use_broad_verifier("rerun")
        with patch.object(sys.modules[__name__], "ORDER", ["names", "forms_a"]):
            state = await self.learner().learn()
            learner = self.learner()
            ledger = read_json(learner.round_dir(1) / "ledger.json")
            self.assertEqual([e["decision"] for e in ledger], ["accepted"])  # No retry was needed.
            self.assertEqual(len(BroadThenNarrowVerifier.prompts), 1)
            [entry] = ledger
            self.assertEqual(entry["proposal"]["conditions"][0]["new_feature"]["name"], "lf_is_pdf")
            self.assertEqual((entry["level"], entry["changed_documents"]), (2, ["names"]))
            self.assertEqual(entry["insert"]["judged"], {"lf_is_pdf": "true"})
            self.assertEqual(sorted(entry["reruns"]), ["forms_a", "names"])
            selection = read_json(learner.round_dir(1) / "validation" / "c0" / "selection.json")
            self.assertEqual((selection["protected"], selection["mode"]), (["names"], "rerun"))
            # names' stored cases now come from its passing re-run under the kept rule.
            [rerun] = entry["refresh"]["records"].values()
            self.assertIn("validation", rerun["file"])
            origins = read_json(learner.root / "cornerstones.json")
            names_contexts = [c for c, sources in origins.items() if any(s.startswith("names|") for s in sources)]
            self.assertEqual(sorted(names_contexts), sorted(entry["refresh"]["added"]["names"]))
            final = SkillWorkspace(learner.status()["current_skill"])
            stored = {case[CONTEXT_KEY] for case in final.stored_cases() if CONTEXT_KEY in case}
            self.assertTrue(set(entry["refresh"]["added"]["names"]) <= stored)
            # The passing index (inspector examples, impact replay) follows the re-run.
            self.assertEqual(learner._passing_index()["names"]["file"], learner.root / rerun["file"])
            self.assertEqual(state["round"], 2)
            self.assertEqual(await self.learner().learn(), state)  # Rerunning reuses everything.
            # Undoing the round restores names' original stored cases and passing record.
            before_round = read_json(learner.round_dir(1) / "cornerstones_before.json")
            learner.redo_last_round()
            self.assertEqual(read_json(learner.root / "cornerstones.json"), before_round)
            self.assertNotIn("validation", str(learner._passing_index()["names"]["file"]))

    async def test_a_checker_rejection_gets_one_retry_naming_the_failed_document(self):
        self.use_broad_verifier("rerun")
        validate = AsyncMock(side_effect=[
            {"fixed": {"forms_a": True}, "regressions": ["names"], "passes": {"forms_a": [True], "names": [False]},
             "accepted": False},
            {"fixed": {"forms_a": True}, "regressions": [], "passes": {"forms_a": [True]}, "accepted": True}])
        with patch.object(sys.modules[__name__], "ORDER", ["names", "forms_a"]), \
                patch("trace_learner.incremental.validate_candidate", validate):
            await self.learner().learn()
            learner = self.learner()
            ledger = read_json(learner.round_dir(1) / "ledger.json")
            self.assertEqual([e["decision"] for e in ledger], ["rejected", "accepted"])
            self.assertEqual(ledger[0]["reason"], "the checker's re-runs failed")
            self.assertEqual(ledger[1]["retry_of"], 0)
            self.assertEqual(len(BroadThenNarrowVerifier.prompts), 2)
            feedback = BroadThenNarrowVerifier.prompts[1]
            self.assertIn("checker rejected it", feedback)
            self.assertIn("document names passed before", feedback)
            # Decision I13: the retry continued the first inspection's conversation.
            [retry] = (learner.round_dir(1) / "diagnoses").glob("*.retry.json")
            outcome = read_json(retry)
            self.assertTrue(outcome["continued"])
            first = [e for e in outcome["events"] if e["type"] == "model_request"][0]["messages"]
            self.assertIn("ALREADY RUN FOR YOU", first[1]["content"])  # The first inspection's own message.
            self.assertIn("PREVIOUS ATTEMPT", first[-1]["content"])

    async def test_passing_examples_can_be_switched_off(self):
        self.use_broad_verifier("rerun")
        config = read_json(self.root / "learner.json")
        config["verifier"]["passing_examples"] = False
        write_json(self.root / "learner.json", config)
        with patch.object(sys.modules[__name__], "ORDER", ["names", "forms_a"]):
            await self.learner().learn()
        self.assertNotIn("passing_examples", BroadThenNarrowVerifier.prompts[0])
        config["verifier"]["passing_examples"] = "yes"
        write_json(self.root / "bad.json", config)
        with self.assertRaisesRegex(ValueError, "passing_examples"):
            load_learner_config(self.root / "bad.json")

    async def test_a_too_broad_rule_gets_one_inspector_retry_naming_the_conflicting_document(self):
        self.use_broad_verifier("reject")  # Classic RDR: a rule may not change a stored success.
        with patch.object(sys.modules[__name__], "ORDER", ["names", "forms_a"]):
            state = await self.learner().learn()
            learner = self.learner()
            ledger = read_json(learner.round_dir(1) / "ledger.json")
            self.assertEqual([e["decision"] for e in ledger], ["rejected", "accepted"])
            self.assertIn("cornerstone", ledger[0]["reason"])
            self.assertTrue(ledger[0]["insert"]["conflicts"])
            self.assertEqual(ledger[1]["proposal"]["conditions"][0]["new_feature"]["name"], "lf_form_fields")
            self.assertEqual(len(BroadThenNarrowVerifier.prompts), 2)
            self.assertIn("- document names:", BroadThenNarrowVerifier.prompts[1])  # The clash is named.
            self.assertEqual((state["round"], learner.rounds()["1"]["accepted"]), (2, [1]))
            selection = read_json(learner.round_dir(1) / "validation" / "c1" / "selection.json")
            self.assertEqual(selection, {"fixed": ["forms_a"], "protected": ["names"], "impact_based": False, "check_prior_successes": True,
                                         "changed_documents": [], "mode": "reject"})
            self.assertEqual(len(list((learner.round_dir(1) / "diagnoses").glob("*.retry.json"))), 1)
            log = (learner.round_dir(1) / "rules.md").read_text(encoding="utf-8")
            self.assertIn("### Rule 2.1: REJECTED", log)
            self.assertIn("Definition: The input is a PDF.", log)
            self.assertIn("Stored successes it fires on:** names", log)
            self.assertIn("### Rule 2.2: ACCEPTED (retry of rule 2.1)", log)
            # Rerunning reuses everything, including the retry.
            self.assertEqual(await self.learner().learn(), state)
            self.assertEqual(len(BroadThenNarrowVerifier.prompts), 2)

    async def test_redo_last_round_rediagnoses_a_crashed_inspector_and_reuses_the_worker_attempt(self):
        with patch.object(sys.modules[__name__], "ORDER", ["names", "forms_a"]):
            # As earlier versions saved it: a refused inspector call stored as the verdict.
            VerifierModel.refuse_next = True
            with patch("trace_learner.incremental.was_interrupted", return_value=False):
                await self.learner().learn()
            learner = self.learner()
            self.assertEqual(learner.rounds()["1"]["accepted"], [])
            [episode] = (learner.round_dir(1) / "run" / "episodes").glob("*.json")
            attempt = episode.read_bytes()

            learner.redo_last_round()
            self.assertEqual((learner.state()["round"], learner.state()["current_version"]), (1, 1))
            self.assertEqual(list((learner.round_dir(1) / "diagnoses").glob("*.json")), [])
            state = await self.learner().learn()
            item = learner.rounds()["1"]
            self.assertEqual((state["round"], item["accepted"], item["version_before"], item["version_after"]),
                             (2, [0], 1, 2))
            self.assertEqual(VerifierModel.episodes, 2)
            self.assertEqual(episode.read_bytes(), attempt)  # The worker's attempt was reused, not repeated.
            self.assertEqual(len(list((learner.round_dir(1) / "run" / "episodes").glob("*.json"))), 1)

    async def test_redo_last_round_undoes_its_version_and_examples(self):
        learner = self.learner()
        await learner.learn()
        def mentions_totals():
            return any("totals|reduced|0" in sources
                       for sources in read_json(learner.root / "cornerstones.json").values())
        self.assertTrue(mentions_totals())
        learner.redo_last_round()
        self.assertEqual((learner.state()["round"], learner.state()["current_version"]), (3, 3))
        self.assertFalse(learner.version_dir(4).exists())
        self.assertFalse(mentions_totals())
        with patch.object(AgentModel, "complete", side_effect=AssertionError("worker called")):
            state = await self.learner().learn()
        self.assertEqual((state["round"], state["current_version"]), (4, 4))
        self.assertTrue(mentions_totals())

    def test_redo_needs_a_finished_round(self):
        with self.assertRaisesRegex(ValueError, "no finished round"):
            self.learner().redo_last_round()

    async def test_one_learner_per_output_folder(self):
        folder = self.root / "learning"
        folder.mkdir()
        (folder / ".learning").write_text(str(os.getpid()))  # A live process holds the lock.
        with self.assertRaisesRegex(RuntimeError, "another learner"):
            await self.learner().learn()

    def test_config_must_match_the_folder(self):
        config = read_json(self.root / "learner.json")
        config["batch_size"] = 0
        write_json(self.root / "bad.json", config)
        with self.assertRaisesRegex(ValueError, "batch_size"):
            load_learner_config(self.root / "bad.json")
        del config["run_config"]
        config["batch_size"] = 1
        write_json(self.root / "bad.json", config)
        with self.assertRaisesRegex(ValueError, "run_config"):
            load_learner_config(self.root / "bad.json")


class RootOnlyIncrementalTests(unittest.IsolatedAsyncioTestCase):
    """The same learning run starting from the whole skill at a lone root (base_tree root_only)."""

    async def asyncSetUp(self):
        await IncrementalTests.asyncSetUp(self)
        config = read_json(self.root / "learner.json")
        write_json(self.root / "learner.json", {**config, "base_tree": "root_only"})
        # Only the root fires on a root-only tree; the inspector proposes an alternative there.
        script = json.loads(json.dumps(VerifierModel.script))
        arguments = json.loads(script[-1]["tool_calls"][0]["function"]["arguments"])
        arguments["diagnosis"]["proposal"].update(kind="add", target_node_id=0)
        script[-1]["tool_calls"][0]["function"]["arguments"] = json.dumps(arguments)
        patcher = patch.object(VerifierModel, "script", script)
        patcher.start()
        self.addCleanup(patcher.stop)

    def learner(self):
        return IncrementalLearner(load_learner_config(self.root / "learner.json"))

    async def test_learning_adds_every_child_under_the_whole_skill(self):
        learner = self.learner()
        await learner.learn()
        v0 = SkillWorkspace(learner.version_dir(0))
        rounds = learner.rounds()
        self.assertEqual([list(rounds[str(i)]["passed"].values()) for i in range(4)],
                         [[False], [True], [True], [True]])
        self.assertEqual(len(v0.engine.nodes), 1)  # v0: the root alone, holding the whole skill.
        final = SkillWorkspace(learner.status()["current_skill"])
        whole = v0.engine.nodes[0].conclusion["fragments"]
        [child] = final.engine.nodes[0].children
        self.assertEqual(final.engine.nodes[child].conclusion["fragments"][:len(whole)], whole)
        base = {"operation": ["extract_content"], "source_kind": "unknown"}
        forms = final.render(final.case_for(base, judge_context(TASK, MATERIALS["forms_a"]))).markdown
        names = final.render(final.case_for(base, judge_context(TASK, MATERIALS["names"]))).markdown
        self.assertIn(MARKER, forms)
        self.assertNotIn(MARKER, names)
        # The new advice comes first in its own block; the whole skill is kept after it.
        self.assertTrue(forms.startswith("<learned_rules>\n"))
        self.assertEqual(forms.split("</learned_rules>\n\n", 1)[1], names)
        self.assertEqual(learner.state()["base_tree"], "root_only")

    async def test_an_output_folder_keeps_its_base_tree(self):
        await self.learner().learn()
        config = read_json(self.root / "learner.json")
        write_json(self.root / "learner.json", {**config, "base_tree": "compiled"})
        with self.assertRaisesRegex(ValueError, "base tree"):
            self.learner().initialize()


if __name__ == "__main__":
    unittest.main()
