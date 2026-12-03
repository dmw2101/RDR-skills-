"""Run the official Trace2Skill updater on saved VAREX learning failures."""

import argparse
import csv
import json
import os
import shutil
import signal
import socket
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from openai import OpenAI


RDR = Path(__file__).resolve().parents[1]
LEARNING = RDR / "experiments/learning/learn-jev-rootonly150"
UPSTREAM = RDR.parent / "Trace2Skill"
MODEL_SERVER = RDR.parent / "gpu-tests/serve_27b.sh"
MODEL = "qwen3.8-27b-int4"
BASE_URL = "http://127.0.0.1:8001/v1"
ROUNDS = (0, 1, 14, 26)
WORKERS = 2


def read_json(path):
    return json.loads(path.read_text())


def write_json(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def trace_text(episode, failures):
    initial = next((event for event in episode["events"] if event["type"] == "model_request"), None)
    messages = initial["messages"] if initial else []
    sections = [f"## {message['role']}\n{message['content']}" for message in messages]
    for event in episode["events"]:
        if event["type"] == "model_response":
            message = event["message"]
            sections.append(
                "## Worker response\n"
                + json.dumps({key: message.get(key) for key in ("reasoning", "content", "tool_calls")},
                             ensure_ascii=False)
            )
        elif event["type"] == "tool":
            sections.append(f"## Tool result ({event['name']})\n"
                            + json.dumps(event["result"], ensure_ascii=False))
    sections.append("## Final status and answer\n" + json.dumps(
        {key: episode[key] for key in ("status", "error", "prediction")}, ensure_ascii=False
    ))
    sections.append("## VAREX training scorer feedback: mismatched fields\n"
                    + json.dumps(failures, indent=2, ensure_ascii=False))
    return "\n\n".join(sections) + "\n"


def prepare(output):
    rounds = read_json(LEARNING / "rounds.json")
    baseline_config = read_json(RDR / "experiments/results/test149-full/manifest.json")["config"]["skill"]
    cases = []
    for index in ROUNDS:
        info = rounds[str(index)]
        run = LEARNING / "rounds" / f"r{index:03d}"
        episode_path, = (run / "run/episodes").glob("*.json")
        episode = read_json(episode_path)
        task = episode["task_id"]
        if info["tasks"] != [task] or any(info["passed"].values()) or not info["accepted"]:
            raise ValueError(f"Round {index} is not an accepted-rule source failure for {task}")
        with (run / "scores/agent_reduced_0.csv").open(newline="") as f:
            failures = [
                {key: row[key] for key in ("field", "gt_value", "pred_value")}
                for row in csv.DictReader(f)
                if row["doc_id"] == task and row["exact_match_normalized"] == "0"
            ]
        if not failures:
            raise ValueError(f"No scorer mismatches for {task}")
        cases.append(({
            "task_id": task,
            "learning_round": index + 1,
            "mcrdr_version_at_attempt": info["version_before"],
            "episode": str(episode_path),
            "record_sha256": episode["record_sha256"],
            "mismatched_fields": len(failures),
        }, trace_text(episode, failures)))
    output.mkdir(parents=True, exist_ok=False)
    seed = output / "base-skill"
    seed.mkdir()
    shutil.copyfile(baseline_config["full_markdown"], seed / "SKILL.md")
    for name, source_name in baseline_config["files"].items():
        source = Path(source_name)
        if source.is_dir():
            shutil.copytree(source, seed / name, ignore=shutil.ignore_patterns("__pycache__"))
        else:
            shutil.copyfile(source, seed / name)
    shutil.copytree(seed, output / "evolved-skill")
    traces = output / "traces"
    traces.mkdir()
    for case, trace in cases:
        (traces / f"{case['task_id']}.md").write_text(trace, encoding="utf-8")
    write_json(output / "selection.json", [case for case, _ in cases])
    print("Prepared", [(c["task_id"], c["mismatched_fields"], len(t)) for c, t in cases], flush=True)


def analyze(output, client, cases):
    sys.path.insert(0, str(UPSTREAM))
    from analysis.report_parsing import collect_error_records, parse_error_items
    from analysis.run_error_analysis_llm import analyze_instance, write_prompt_log

    prompt_dir = UPSTREAM / "analysis"
    system = (prompt_dir / "error_analysis_system_llm.txt").read_text()
    system = system.replace("spreadsheet manipulation tasks", "PDF-to-JSON field extraction tasks")
    system = system.replace(
        "no file system, no code execution tools, no ground-truth file.",
        "no file system and no code execution tools. Training-score mismatches are appended as diagnostic evidence.",
    )
    system = system.replace(
        "the agent made a wrong decision, incorrect assumption, or produced an erroneous result.",
        "the agent misread PDF text or form fields, mapped a field incorrectly, or serialized an incorrect value.",
    )
    system = system.replace(
        "The agent only had access to: " + chr(96) + "input.xlsx" + chr(96)
        + ", the task description, and others mentioned by its system prompt.",
        "The worker used the PDF, output schema, and its active skill. Use appended training scorer feedback to "
        "identify mismatches, without mentioning it in any proposed procedure. Do not copy document-specific "
        "values into reusable memory items. Separate tool or budget failures from fixable skill gaps.",
    )
    user = (prompt_dir / "error_analysis_user_llm.txt").read_text()
    reports = output / "analysis"
    reports.mkdir(exist_ok=True)

    def analyze_case(case):
        task = case["task_id"]
        log_path = output / "traces" / f"{task}.md"
        report_path = reports / f"error_analysis_{task}.md"
        if report_path.is_file():
            items = parse_error_items(report_path.read_text(encoding="utf-8"))
            if any(item["type"] == "failure_memory" and item["content"] for item in items):
                print(f"Reused analysis for {task}", flush=True)
                return
        prompt_log = reports / f"error_analysis_{task}_prompt.md"
        normal = [(4096, True), (8192, True)]
        concise = [(4096, False)]
        # A saved prompt without a completed report marks an unfinished analysis.
        # Try without extended reasoning first when resuming that case.
        attempts = (concise + normal) if prompt_log.exists() else (normal + concise)
        for cap, thinking in attempts:
            generation = {"temperature": 0.6, "top_p": 0.95, "seed": 42, "max_tokens": cap}
            if not thinking:
                generation["extra_body"] = {"chat_template_kwargs": {"enable_thinking": False}}
            messages, report = analyze_instance(client, MODEL, system, user, str(log_path), generation)
            report = report or ""
            write_prompt_log(prompt_log, messages, report)
            items = parse_error_items(report)
            if any(item["type"] == "failure_memory" and item["content"] for item in items):
                pending = report_path.with_suffix(".tmp")
                pending.write_text(report, encoding="utf-8")
                pending.replace(report_path)
                if not thinking:
                    write_json(reports / f"{task}-analysis-fallback.json",
                               {"enable_thinking": False, "max_tokens": cap})
                print(f"Analyzed {task}: {len(items)} parsed items", flush=True)
                return
        raise RuntimeError(f"Trace2Skill analysis produced no complete failure memory for {task}")

    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        list(pool.map(analyze_case, cases))
    records, _, _ = collect_error_records(str(reports))
    if {record["instance_id"] for record in records} != {case["task_id"] for case in cases}:
        raise ValueError("Parsed analysis records do not match the selected pilot cases")
    write_json(output / "parsed_error_records.json", records)


def start_server(output, client, owned, *, model=MODEL, port=8001, script=MODEL_SERVER):
    host = "127.0.0.1"
    with socket.socket() as sock:
        sock.settimeout(1)
        listening = sock.connect_ex((host, port)) == 0
    if not listening:
        with (output / "model.log").open("a") as model_log:
            owned.append(subprocess.Popen(["bash", str(script)], stdout=model_log,
                                          stderr=subprocess.STDOUT, start_new_session=True))
    deadline = time.monotonic() + 240
    while time.monotonic() < deadline:
        if owned and owned[0].poll() is not None:
            raise RuntimeError("Local GPU model server exited. See model.log.")
        try:
            models = client.with_options(timeout=4, max_retries=0).models.list()
        except (OSError, TimeoutError):
            time.sleep(2)
            continue
        except Exception as exc:
            from openai import APIConnectionError
            if not isinstance(exc, APIConnectionError):
                raise
            time.sleep(2)
            continue
        if model not in {entry.id for entry in models.data}:
            raise RuntimeError(f"Port {port} is serving a different model")
        return
    raise TimeoutError(f"GPU model {model} did not become ready")


def run(output, validator, analysis_from):
    cases = read_json(output / "selection.json")
    if (output / "status.json").exists():
        raise FileExistsError("This pilot directory already has a run")
    runner_dir = output / "runner"
    checker = runner_dir / "skills/skill-creator/scripts/quick_validate.py"
    checker.parent.mkdir(parents=True)
    shutil.copyfile(validator, checker)
    env = {**os.environ, "PYTHONPATH": str(UPSTREAM)}
    subprocess.run([sys.executable, "-B", str(checker), str(output / "base-skill")], check=True)
    if analysis_from:
        records_file = analysis_from / "parsed_error_records.json"
        records = read_json(records_file)
        if {r["instance_id"] for r in records} != {c["task_id"] for c in cases}:
            raise ValueError("Saved analyses do not match the pilot cases")
        if read_json(analysis_from / "selection.json") != cases:
            raise ValueError("Saved analyses refer to different worker traces")
        shutil.copyfile(records_file, output / "parsed_error_records.json")
    owned = []
    client = OpenAI(base_url=BASE_URL, api_key="EMPTY", timeout=900, max_retries=1)
    started = time.monotonic()
    timings = {}
    if analysis_from:
        timings["analysis_reused_from"] = str(analysis_from)
        timings["original_analysis_seconds"] = read_json(analysis_from / "status.json")["analysis_seconds"]

    def status(phase):
        write_json(output / "status.json", {"phase": phase, **timings})
        print(phase, flush=True)

    try:
        status("starting local GPU model")
        start_server(output, client, owned)
        timings["model_start_seconds"] = round(time.monotonic() - started, 2)
        if not analysis_from:
            phase_start = time.monotonic()
            status("analyzing training failures")
            analyze(output, client, cases)
            timings["analysis_seconds"] = round(time.monotonic() - phase_start, 2)
        phase_start = time.monotonic()
        status("building Trace2Skill patches")
        subprocess.run([
            sys.executable, "-B", "-m", "skill_evolver.run_parallel_skill_evolution",
            "--input-json", str(output / "parsed_error_records.json"),
            "--skill-dir", str(output / "evolved-skill"),
            "--model", MODEL, "--base-url", BASE_URL, "--api-key", "EMPTY",
            "--input-mode", "records", "--prompt", "generic", "--patch-pipeline", "json",
            "--batch-size", "1", "--merge-batch-size", "2", "--max-workers", str(WORKERS),
            "--seed", "42", "--max-tokens", "8192",
            "--save-intermediates", "--intermediates-dir", str(output / "intermediates"),
            "--parse-failure-dir", str(output / "parse-failures"),
            "--changelog", str(output / "changelog.md"), "--patch-file", str(output / "skill.patch"),
        ], cwd=runner_dir, env=env, check=True)
        timings["evolution_seconds"] = round(time.monotonic() - phase_start, 2)
        timings["total_seconds"] = round(time.monotonic() - started, 2)
        patch = output / "skill.patch"
        status("complete" if patch.exists() and patch.stat().st_size else "complete, no patch produced")
    except BaseException:
        timings["total_seconds"] = round(time.monotonic() - started, 2)
        status("failed")
        raise
    finally:
        if owned and owned[0].poll() is None:
            os.killpg(owned[0].pid, signal.SIGTERM)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("prepare", "run"))
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--validator", type=Path)
    parser.add_argument("--analysis-from", type=Path)
    args = parser.parse_args()
    if args.phase == "prepare":
        prepare(args.output.resolve())
    else:
        if args.validator is None:
            parser.error("run needs --validator pointing to quick_validate.py")
        run(args.output.resolve(), args.validator.resolve(), args.analysis_from)
