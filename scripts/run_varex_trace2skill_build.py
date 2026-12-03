"""Build a Trace2Skill PDF skill from the exact VAREX documents used for MCRDR learning."""

import argparse
import csv
import difflib
import fcntl
import hashlib
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import time
from collections import Counter, defaultdict
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path

from openai import OpenAI

from run_varex_trace2skill_pilot import (
    BASE_URL, LEARNING, MODEL, RDR, UPSTREAM, WORKERS,
    analyze, read_json, start_server, trace_text,
)


CONFIGS = RDR / "experiments/configs"
RESULTS = RDR / "experiments/results"
WORKER_PY = RDR / ".venv/bin/python"
WORKER_SERVER = RDR.parent / "gpu-tests/serve_4b.sh"
PDF_TOOLS = RDR.parent / "micromamba/envs/pdftools/bin"
VALIDATOR = (RDR.parent / ".claude/remote/plugins/947ece24/17d77099c2641e61"
             / "skills/skill-creator/scripts/quick_validate.py")
UPSTREAM_REV = "3d0b52a140f002a512930252b613c49048f7d5ac"
SCORER_REV = "3cce9c18530748cfc843f38c02e2f43e0694d167"
MCRDR_SECONDS = 142290
SEEDS = (42, 43, 44)
DEFAULT_EVALUATION_SEED = 43


def save(path, data):
    pending = path.with_suffix(path.suffix + ".tmp")
    pending.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    pending.replace(path)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def hashes(directory):
    return {p.relative_to(directory).as_posix(): digest(p)
            for p in sorted(directory.rglob("*")) if p.is_file() and "__pycache__" not in p.parts}


def stamp():
    return datetime.now(timezone.utc).isoformat()


def static_spec(directory, receipt, asset_names):
    markdown = directory / "SKILL.md"
    return {
        "id": "pdf", "receipt": str(receipt), "full_markdown": str(markdown),
        "files": {name: str(directory / name) for name in asset_names},
        "resolver": {"factory": "skill_agent.resolvers:static_skill_from_files", "options": {
            "skill_id": "pdf", "receipt": str(receipt), "markdown_path": str(markdown),
        }},
    }


def write_receipt(directory, receipt):
    manifest = hashes(directory)
    artifact = hashlib.sha256(json.dumps(manifest, sort_keys=True).encode()).hexdigest()
    save(receipt, {"artifact_id": artifact, "source_fingerprint": manifest["SKILL.md"],
                   "resolver_revision": "static-v1"})


def worker_args(config):
    config["model"]["options"]["peers"] = []
    config["benchmark"]["options"]["python_executable"] = str(WORKER_PY)


def prepare(output, validator):
    source = read_json(CONFIGS / "learn-jev-rootonly150.json")
    training_root = Path(source["benchmark"]["options"]["data_dir"])
    actual_rounds = sorted(read_json(LEARNING / "rounds.json").values(), key=lambda r: r["round"])
    train = [task for row in actual_rounds for task in row["tasks"]]
    train_split = read_json(training_root / "splits.json")[source["run"]["split"]]
    tests = {}
    for seed in SEEDS:
        name = "test149-learned" + (f"-s{seed}" if seed != 42 else "")
        tests[seed] = read_json(CONFIGS / f"{name}.json")
        recorded = read_json(RESULTS / name / "manifest.json")
        if seed == 42:
            first_recorded = recorded
        if recorded["config"]["model"]["options"]["seed"] != seed:
            raise ValueError(f"MCRDR evaluation seed mismatch for {name}")
        tests[seed]["run"]["task_ids"] = [t["id"] for t in recorded["tasks"]]
    evaluation_root = Path(tests[42]["benchmark"]["options"]["data_dir"])
    evaluation_split = read_json(evaluation_root / "splits.json")
    evaluation = evaluation_split["test"]
    if (len(set(train)) != 150 or train != train_split or len(set(evaluation)) != 149
            or set(train) & set(evaluation) or len(evaluation_split["dev"]) != 30
            or len(evaluation_split["heldout"]) != 119
            or evaluation != evaluation_split["dev"] + evaluation_split["heldout"]
            or any(config["run"]["task_ids"] != evaluation for config in tests.values())):
        raise ValueError("Prepared split does not match the recorded MCRDR learning and evaluation rounds")
    datasets = {name: read_json(root / "provenance.json")
                for name, root in (("learning", training_root), ("evaluation", evaluation_root))}
    if any(p["scorer_revision"] != SCORER_REV for p in datasets.values()):
        raise ValueError("Expected the original pinned VAREX scorer in both sets")
    if source["model"]["options"]["seed"] != 42:
        raise ValueError("Expected seed 42 for trace collection")
    checked_out = subprocess.check_output(["git", "-C", str(UPSTREAM), "rev-parse", "HEAD"], text=True).strip()
    if checked_out != UPSTREAM_REV:
        raise ValueError("Trace2Skill checkout is at the wrong revision")
    original = Path(source["skill"]["full_markdown"])
    mcrdr_seed = LEARNING / "versions/v0/pdf/initial.md"
    if digest(original) != digest(mcrdr_seed):
        raise ValueError("Base PDF skill differs from the root-only MCRDR v0 source")
    output.mkdir(parents=True)
    base = output / "base-skill"
    base.mkdir()
    shutil.copyfile(original, base / "SKILL.md")
    for name, filename in source["skill"]["files"].items():
        origin = Path(filename)
        if origin.is_dir():
            shutil.copytree(origin, base / name, ignore=shutil.ignore_patterns("__pycache__"))
        else:
            shutil.copyfile(origin, base / name)
    write_receipt(base, output / "base-receipt.json")
    checker = output / "runner/skills/skill-creator/scripts/quick_validate.py"
    checker.parent.mkdir(parents=True)
    shutil.copyfile(validator, checker)
    subprocess.run([sys.executable, "-B", str(checker), str(base)], check=True)

    assets = sorted(source["skill"]["files"])
    source["skill"] = static_spec(base, output / "base-receipt.json", assets)
    source["run"].update(conditions=["preloaded"], task_ids=train, output_dir=str(output / "training"))
    worker_args(source)
    save(output / "train-config.json", source)
    config_folder = output / "evaluation-configs"
    config_folder.mkdir()
    snapshot = LEARNING / "versions/v130/pdf"
    mcrdr_receipt = read_json(Path(tests[42]["skill"]["receipt"]))
    if first_recorded["skill_receipt"] != mcrdr_receipt:
        raise ValueError("MCRDR evaluation receipt differs from the originally evaluated tree")
    save(output / "mcrdr-receipt.json", mcrdr_receipt)
    for seed, mcrdr in tests.items():
        worker_args(mcrdr)
        mcrdr["run"]["output_dir"] = str(output / "evaluation" / f"mcrdr-s{seed}")
        mcrdr["skill"]["receipt"] = str(output / "mcrdr-receipt.json")
        save(config_folder / f"mcrdr-s{seed}.json", mcrdr)
        trace2skill = {**mcrdr, "run": {**mcrdr["run"], "conditions": ["preloaded"],
                          "output_dir": str(output / "evaluation" / f"trace2skill-s{seed}")}}
        trace2skill["skill"] = static_spec(output / "evolved-skill", output / "evolved-receipt.json",
                                          [*assets, "references"])
        # The updater may create references/ even when the original skill has none.
        save(config_folder / f"trace2skill-s{seed}.json", trace2skill)
    worker_checkpoint = re.search(r"^MODEL=(.*)$", WORKER_SERVER.read_text(), re.MULTILINE).group(1)
    author_server = RDR.parent / "gpu-tests/serve_27b.sh"
    author_checkpoint = re.search(r"^MODEL=(.*)$", author_server.read_text(), re.MULTILINE).group(1)
    save(output / "build-manifest.json", {
        "model_checkpoints": {"worker": worker_checkpoint, "author": author_checkpoint},
        "model_server_scripts_sha256": {"worker": digest(WORKER_SERVER), "author": digest(author_server)},
        "prepared_at": stamp(), "trace2skill_revision": checked_out,
        "harness_revision": subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
        "harness_source_sha256": hashes(RDR / "src/skill_agent"),
        "runner_sha256": digest(Path(__file__)),
        "trace_adapter_sha256": digest(Path(__file__).with_name("run_varex_trace2skill_pilot.py")),
        "format_validator_sha256": digest(checker), "base_skill_files": hashes(base),
        "datasets": {name: {"data_revision": p["data_revision"], "scorer_revision": p["scorer_revision"],
                           "provenance_sha256": digest(root / "provenance.json")}
                     for (name, p), root in zip(datasets.items(), (training_root, evaluation_root))},
        "learning_task_ids": train, "evaluation_task_ids": evaluation,
        "evaluation_subsets": {"dev": evaluation_split["dev"], "heldout": evaluation_split["heldout"]},
        "worker": source["model"], "worker_limits": {
            k: source["run"][k] for k in ("max_calls", "timeout_seconds", "concurrency", "replicates")},
        "author": {"model": MODEL, "workers": WORKERS, "seed": 42,
                   "patch_pipeline": "json", "batch_size": 1, "merge_batch_size": 2},
        "mcrdr_frozen_tree": {"path": str(snapshot), "receipt": mcrdr_receipt},
        "mcrdr_logged_learning_seconds_including_retries": MCRDR_SECONDS,
        "evaluation": "prepared; separate launch required",
    })
    print(f"Prepared {len(train)} ordered learning documents and {len(evaluation)} disjoint evaluation documents.")
    print(f"Evaluation configs: {config_folder}. Evaluation requires a separate launch.", flush=True)


@contextmanager
def model_server(output, *, author):
    port, model = (8001, MODEL) if author else (8000, "qwen3.5-4b")
    script = RDR.parent / "gpu-tests/serve_27b.sh" if author else WORKER_SERVER
    owned = []
    client = OpenAI(base_url=BASE_URL if author else f"http://127.0.0.1:{port}/v1",
                    api_key="EMPTY", timeout=900, max_retries=1)
    start = time.monotonic()
    try:
        start_server(output, client, owned, model=model, port=port, script=script)
        yield client, round(time.monotonic() - start, 3)
    finally:
        if owned and owned[0].poll() is None:
            os.killpg(owned[0].pid, signal.SIGTERM)
            try:
                owned[0].wait(timeout=60)
            except subprocess.TimeoutExpired:
                os.killpg(owned[0].pid, signal.SIGKILL)
                owned[0].wait()


def worker_cli(*args, stdout=None):
    env = {**os.environ, "PATH": f"{PDF_TOOLS}:{os.environ.get('PATH', '')}",
           "HF_HUB_OFFLINE": "1", "HF_DATASETS_OFFLINE": "1"}
    command = [str(WORKER_PY), "-Bu", "-m", "skill_agent", *map(str, args)]
    if stdout is None:
        subprocess.run(command, cwd=RDR, env=env, check=True)
    else:
        with stdout.open("a", encoding="utf-8") as log:
            subprocess.run(command, cwd=RDR, env=env, check=True, stdout=log)


def export_failures(output, manifest):
    training = output / "training"
    score = read_json(training / "scores/scoring-result.json")
    if score["scorer_revision"] != SCORER_REV:
        raise ValueError("Training scorer revision changed")
    perfect = {r["task_id"]: r["numerator"] == 1 for r in score["document_metrics"]
               if r["metric"] == "perfect_document"}
    episodes = {r["task_id"]: r for r in map(read_json, (training / "episodes").glob("*.json"))}
    ordered = manifest["learning_task_ids"]
    if set(ordered) != set(episodes) or set(ordered) != set(perfect):
        raise ValueError("Expected a worker attempt and official score for every learning document")
    wrong = defaultdict(list)
    with (training / "scores/agent_preloaded_0.csv").open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["exact_match_normalized"] == "0":
                wrong[row["doc_id"]].append({k: row[k] for k in ("field", "gt_value", "pred_value")})
    traces = output / "traces"
    traces.mkdir(exist_ok=True)
    attempts, failures = [], []
    for doc in ordered:
        episode = episodes[doc]
        record = {"task_id": doc, "status": episode["status"], "answered": episode["prediction"] is not None,
                  "perfect": perfect[doc], "record_sha256": episode["record_sha256"]}
        attempts.append(record)
        if record["perfect"] and record["answered"]:
            continue
        failures.append(record)
        (traces / f"{doc}.md").write_text(trace_text(episode, wrong[doc]), encoding="utf-8")
    save(output / "selection.json", failures)
    manifest.update(learning_attempts=attempts, failed_task_ids=[r["task_id"] for r in failures],
                    worker_status_counts=Counter(r["status"] for r in attempts),
                    unanswered_count=sum(not r["answered"] for r in attempts))
    save(output / "build-manifest.json", manifest)
    return failures


def evolve(output, attempt):
    stage = output / f"evolution-attempt-{attempt}"
    stage.mkdir()
    skill = stage / "skill"
    shutil.copytree(output / "base-skill", skill)
    subprocess.run([
        sys.executable, "-B", "-m", "skill_evolver.run_parallel_skill_evolution",
        "--input-json", str(output / "parsed_error_records.json"),
        "--skill-dir", str(skill), "--model", MODEL, "--base-url", BASE_URL, "--api-key", "EMPTY",
        "--input-mode", "records", "--prompt", "generic", "--patch-pipeline", "json",
        "--batch-size", "1", "--merge-batch-size", "2", "--max-workers", str(WORKERS),
        "--seed", "42", "--max-tokens", "8192", "--cache-path", str(output / "evolution-cache"),
        "--save-intermediates", "--intermediates-dir", str(stage / "intermediates"),
        "--parse-failure-dir", str(stage / "parse-failures"),
        "--changelog", str(stage / "changelog.md"), "--patch-file", str(stage / "skill.patch"),
    ], cwd=output / "runner", env={**os.environ, "PYTHONPATH": str(UPSTREAM)}, check=True)
    return stage


def audit_fences(original, evolved):
    before = original.read_text().splitlines()
    after = evolved.read_text().splitlines()
    added = set()
    for tag, _, _, start, end in difflib.SequenceMatcher(None, before, after, autojunk=False).get_opcodes():
        if tag in ("insert", "replace"):
            added.update(range(start, end))
    warnings = []
    fence = None
    for number, line in enumerate(after):
        match = re.match(r"^\s*(" + chr(96) + r"{3,}|~{3,})(.*)$", line)
        if match:
            marker, suffix = match.groups()
            if fence is None:
                fence = marker
            elif marker[0] == fence[0] and len(marker) >= len(fence) and not suffix.strip():
                fence = None
        elif fence and number in added and re.match(r"^\s*(#{2,6}\s|[-*]\s)", line):
            warnings.append({"line": number + 1, "text": line})
    return warnings


def publish(output, source):
    checker = output / "runner/skills/skill-creator/scripts/quick_validate.py"
    skill = source / "skill" if source else output / "base-skill"
    start = time.monotonic()
    subprocess.run([sys.executable, "-B", str(checker), str(skill)], check=True)
    warnings = audit_fences(output / "base-skill/SKILL.md", skill / "SKILL.md")
    save(output / "validation.json", {"format_valid": True, "guidance_inside_fences": warnings,
                                     "seconds": round(time.monotonic() - start, 3)})
    if warnings:
        print(f"Markdown audit: {len(warnings)} new guidance lines inside code fences", flush=True)
    if (hashes(skill) != hashes(output / "base-skill")
            and (not source or not (source / "skill.patch").is_file() or not (source / "skill.patch").stat().st_size)):
        raise ValueError("Skill changed without a nonempty upstream patch")
    evolved = output / "evolved-skill"
    if not evolved.exists():
        staging = output / "prepared-evolved-skill"
        if not staging.exists():
            shutil.copytree(skill, staging)
        (staging / "references").mkdir(exist_ok=True)
        if hashes(staging) != hashes(skill):
            raise ValueError("Staged final skill does not match the validated artifact")
        staging.replace(evolved)
    if source:
        for name in ("skill.patch", "changelog.md"):
            if (source / name).is_file():
                shutil.copyfile(source / name, output / name)
    write_receipt(evolved, output / "evolved-receipt.json")


def build(output, *, per_patch=False, post_merge_only=False):
    with (output / "build.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        run_build(output, per_patch=per_patch, post_merge_only=post_merge_only)


def run_build(output, *, per_patch=False, post_merge_only=False):
    manifest = read_json(output / "build-manifest.json")
    status_path = output / "status.json"
    status = read_json(status_path) if status_path.is_file() else {"stages": {}, "model_startups": []}
    first_mode = status.get("build_mode")
    mode = "post_merge_only" if post_merge_only else "per_patch" if per_patch else "default"
    if first_mode is not None and mode != first_mode:
        if (first_mode, mode) != ("per_patch", "post_merge_only") or "candidate_validation" in status["stages"]:
            raise ValueError("Cannot switch modes after candidate verification")
        if not (output / "candidate-drafts/map-patches.json").is_file():
            raise ValueError("Complete native draft generation before switching modes")
        manifest.pop("per_patch_verification", None)
        draft = status["stages"]["draft_patches"][-1]
        if draft["state"] == "running":
            draft["seconds"] = round((datetime.now(timezone.utc) - datetime.fromisoformat(draft["started_at"])).total_seconds(), 3)
            draft["state"] = "checkpointed_after_map"
        status["protocol_switched_at"] = stamp()
    if per_patch and "patch_creation" in status["stages"]:
        raise ValueError("Per-patch verification must be enabled before the default patch stage")
    status["build_mode"] = mode
    if per_patch:
        import trace2skill_varex_verification as verification
        manifest["per_patch_verification"] = {
            "scorer": SCORER_REV, "training_only": True, "episode_budget": verification.VALIDATION_BUDGET,
            "adapter_sha256": digest(Path(verification.__file__)), "runner_sha256": digest(Path(__file__)),
        }
        save(output / "build-manifest.json", manifest)
    if post_merge_only:
        import trace2skill_varex_verification as verification
        manifest["validation_protocol"] = {
            "policy": "single training-set check after native patch consolidation",
            "candidate_task_reruns": 0, "scorer": SCORER_REV, "runner_sha256": digest(Path(__file__)),
        }
        save(output / "build-manifest.json", manifest)
    save(status_path, status)

    def stage(name, operation):
        tries = status["stages"].setdefault(name, [])
        if tries and tries[-1]["state"] == "complete":
            return tries[-1].get("result")
        if tries and tries[-1]["state"] == "running":
            tries[-1]["state"] = "interrupted"
        attempt = {"state": "running", "started_at": stamp()}
        tries.append(attempt)
        status["phase"] = name
        save(status_path, status)
        print(f"{stamp()} {name} (attempt {len(tries)})", flush=True)
        start = time.monotonic()
        try:
            result = operation(len(tries))
        except BaseException:
            attempt.update(state="failed", seconds=round(time.monotonic() - start, 3))
            status["phase"] = f"failed: {name}"
            save(status_path, status)
            raise
        attempt.update(state="complete", seconds=round(time.monotonic() - start, 3), result=result)
        save(status_path, status)
        return result

    def needs(name):
        return not status["stages"].get(name) or status["stages"][name][-1]["state"] != "complete"

    def collect(_attempt):
        path = output / "training"
        config = output / "train-config.json"
        resume = ["--resume"] if (path / "manifest.json").is_file() else []
        print(f"First learning document: {manifest['learning_task_ids'][0]}; 150 attempts total.", flush=True)
        worker_cli("run", "--config", config, *resume)

    def score(_attempt):
        with (output / "training-summary.log").open("a", encoding="utf-8") as log:
            env = {**os.environ, "PATH": f"{PDF_TOOLS}:{os.environ.get('PATH', '')}"}
            subprocess.run([str(WORKER_PY), "-Bu", "-m", "skill_agent", "summarize",
                            str(output / "training")], cwd=RDR, env=env, stdout=log, check=True)
        return len(export_failures(output, manifest))

    def startup(label, seconds):
        status["model_startups"].append({"model": label, "seconds": seconds, "ready_at": stamp()})
        save(status_path, status)
        print(f"{label} serving after {seconds:.1f}s", flush=True)

    print("Evaluation prepared for a separate launch; this job only builds the skill.", flush=True)
    if needs("trace_collection"):
        status["phase"] = "starting Qwen3.5-4B"
        save(status_path, status)
        with model_server(output, author=False) as (_, seconds):
            startup("qwen3.5-4b", seconds)
            stage("trace_collection", collect)
    num_failures = stage("official_training_scoring", score)
    if num_failures and post_merge_only:
        drafts = read_json(output / "candidate-drafts/map-patches.json")
        ids = [r["instance_id"] for r in read_json(output / "parsed_error_records.json")]
        if len(ids) != num_failures or set(ids) != set(manifest["failed_task_ids"]):
            raise ValueError("Parsed records do not cover every scored failure")
        manifest["map_drafts_reused"] = len(drafts)
        source = None
        if drafts:
            if needs("patch_creation"):
                with model_server(output, author=True) as (_, seconds):
                    startup(MODEL, seconds)
                    merged = stage("patch_creation", lambda i: verification.merge_drafts(
                        output, output / f"post-merge-attempt-{i}", drafts))
            else:
                merged = status["stages"]["patch_creation"][-1]["result"]
            merged_skill = Path(merged) / "skill"

            def check_merged(_attempt):
                directory = output / "final-training-check"
                directory.mkdir(exist_ok=True)
                if not verification.verify_format(output, merged_skill, directory / "format.log"):
                    raise ValueError("The consolidated skill failed its format check")
                passed = verification.check_documents(
                    output, merged_skill, manifest["learning_task_ids"], directory / "merged")
                original = {row["task_id"] for row in manifest["learning_attempts"] if row["perfect"]}
                current = {doc for doc, passed in passed.items() if passed}
                outcome = {
                    "source": "merged", "original_passes": len(original), "merged_passes": len(current),
                    "regressions": sorted(original - current), "recoveries": sorted(current - original),
                }
                save(directory / "selection.json", outcome)
                print(f"Final training check: {len(current)}/150 perfect vs {len(original)}/150 original", flush=True)
                return outcome

            if needs("final_training_check"):
                with model_server(output, author=False) as (_, seconds):
                    startup("qwen3.5-4b", seconds)
                    stage("final_training_check", check_merged)
            source = Path(stage("release_merged_skill", lambda _: verification.release(
                output, merged_skill, output / "merged-release",
                upstream_changelog=Path(merged) / "changelog.md")))
    elif num_failures and per_patch:
        if needs("failure_analysis") or needs("draft_patches"):
            with model_server(output, author=True) as (client, seconds):
                startup(MODEL, seconds)
                stage("failure_analysis", lambda _: analyze(output, client, read_json(output / "selection.json")))
                stage("draft_patches", lambda _: verification.draft_patches(output))
        if needs("candidate_validation"):
            with model_server(output, author=False) as (_, seconds):
                startup("qwen3.5-4b", seconds)
                accepted = stage("candidate_validation", lambda _: verification.select_patches(output))
        else:
            accepted = status["stages"]["candidate_validation"][-1]["result"]
        ids = [r["instance_id"] for r in read_json(output / "parsed_error_records.json")]
        if len(ids) != num_failures or set(ids) != set(manifest["failed_task_ids"]):
            raise ValueError("Parsed records do not cover every scored failure")
        source = None
        if accepted:
            if needs("merge_verified_patches"):
                with model_server(output, author=True) as (_, seconds):
                    startup(MODEL, seconds)
                    merged = stage("merge_verified_patches", lambda i: verification.merge_accepted(output, output / f"merge-attempt-{i}"))
            else:
                merged = status["stages"]["merge_verified_patches"][-1]["result"]
            if needs("final_training_check"):
                with model_server(output, author=False) as (_, seconds):
                    startup("qwen3.5-4b", seconds)
                    selected = stage("final_training_check", lambda _: verification.check_final(output, Path(merged)))
            else:
                selected = status["stages"]["final_training_check"][-1]["result"]
            source = Path(stage("release_verified_skill", lambda _: verification.release(
                output, Path(selected), output / "verified-release")))
    elif num_failures:
        if needs("failure_analysis") or needs("patch_creation"):
            status["phase"] = "starting Qwen3.8-27B INT4"
            save(status_path, status)
            with model_server(output, author=True) as (client, seconds):
                startup(MODEL, seconds)
                stage("failure_analysis", lambda _: analyze(output, client, read_json(output / "selection.json")))
                stage("patch_creation", lambda attempt: str(evolve(output, attempt)))
        records = read_json(output / "parsed_error_records.json")
        ids = [r["instance_id"] for r in records]
        if len(ids) != num_failures or set(ids) != set(manifest["failed_task_ids"]):
            raise ValueError("Parsed records do not cover every scored failure")
        source = Path(status["stages"]["patch_creation"][-1]["result"])
    else:
        ids, source = [], None
    stage("validation", lambda _: publish(output, source))
    # Upstream format checks also run within patch_creation; this is the standalone final check.
    status["logged_stage_seconds"] = round(sum(
        attempt.get("seconds", 0) for tries in status["stages"].values() for attempt in tries
    ), 3)
    status["retry_stage_seconds"] = round(sum(
        attempt.get("seconds", 0) for tries in status["stages"].values() for attempt in tries[:-1]
    ), 3)
    status["end_to_end_logged_seconds"] = round(status["logged_stage_seconds"] + sum(
        item["seconds"] for item in status["model_startups"]
    ), 3)
    status["ratio_to_historical_mcrdr_logged_time"] = round(status["end_to_end_logged_seconds"] / MCRDR_SECONDS, 4)
    status["phase"] = "complete" if (output / "skill.patch").is_file() and (output / "skill.patch").stat().st_size else "complete: no patch produced"
    save(status_path, status)
    manifest.update(analyzed_failure_ids=ids, evolved_skill_files=hashes(output / "evolved-skill"),
                    outcome=status["phase"], completed_at=stamp())
    save(output / "build-manifest.json", manifest)
    print(f"{status['phase']}; evaluation queued for separate launch.", flush=True)


def report(output, seed):
    manifest = read_json(output / "build-manifest.json")
    rows = {}
    for arm in ("trace2skill", "mcrdr"):
        path = output / "evaluation" / f"{arm}-s{seed}"
        reports = read_json(path / "scores/scoring-result.json")
        if reports["scorer_revision"] != SCORER_REV:
            raise ValueError(f"Wrong scorer revision for {arm}-s{seed}")
        episode_ids = [t["id"] for t in read_json(path / "manifest.json")["tasks"]]
        if episode_ids != manifest["evaluation_task_ids"]:
            raise ValueError(f"Wrong document order or selection for {arm}-s{seed}")
        episodes = {r["task_id"]: r for r in map(read_json, (path / "episodes").glob("*.json"))}
        metrics = {(r["task_id"], r["metric"]): (r["numerator"], r["denominator"])
                   for r in reports["document_metrics"]}
        rows[f"{arm}-s{seed}"] = {}
        for label, ids in {"all": episode_ids, **manifest["evaluation_subsets"]}.items():
            fields = [metrics[(d, "normalized_field_em")] for d in ids]
            rows[f"{arm}-s{seed}"][label] = {
                "documents": len(ids), "fully_correct": sum(metrics[(d, "perfect_document")][0] for d in ids),
                "normalized_field_em": sum(x for x, _ in fields) / sum(y for _, y in fields),
                "unanswered": sum(episodes[d]["prediction"] is None for d in ids),
            }
    deltas = {str(seed): {split: {metric: rows[f"trace2skill-s{seed}"][split][metric] - rows[f"mcrdr-s{seed}"][split][metric]
                                 for metric in ("fully_correct", "normalized_field_em", "unanswered")}
                          for split in ("all", "dev", "heldout")}}
    save(output / "evaluation-report.json", {"results": rows, "trace2skill_minus_mcrdr": deltas})
    print(json.dumps({"results": rows, "trace2skill_minus_mcrdr": deltas}, indent=2))


if __name__ == "__main__":
    os.umask(0o077)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("prepare", "build", "report"))
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--validator", type=Path, default=VALIDATOR)
    validation = parser.add_mutually_exclusive_group()
    validation.add_argument("--per-patch", action="store_true", help="Verify each patch on VAREX learning tasks")
    validation.add_argument("--post-merge-only", action="store_true", help="Reuse native drafts and check the merged skill once")
    parser.add_argument("--seed", type=int, choices=SEEDS, default=DEFAULT_EVALUATION_SEED,
                        help="Evaluation seed for the paired report (default: %(default)s)")
    args = parser.parse_args()
    output = args.output.resolve()
    if args.phase == "prepare":
        prepare(output, args.validator.resolve())
    elif args.phase == "build":
        build(output, per_patch=args.per_patch, post_merge_only=args.post_merge_only)
    else:
        report(output, args.seed)
