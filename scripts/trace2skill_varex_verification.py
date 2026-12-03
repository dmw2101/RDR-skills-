"""Task verification for the VAREX Trace2Skill build.

The official updater still authors, translates and merges patches. This adapter
scores candidate skills before admitting their patches to the merge.
"""

import difflib
import json
import logging
import os
import random
import re
import shutil
import subprocess
import sys
from dataclasses import asdict
from pathlib import Path

from run_varex_trace2skill_build import (
    BASE_URL, MODEL, SCORER_REV, UPSTREAM, WORKERS, hashes, read_json, save,
    static_spec, worker_cli, write_receipt,
)


VALIDATION_BUDGET = 978
ALLOWED_FILE = re.compile(r"^(?:SKILL\.md|references/[\w.-]+\.md)$")
sys.path.insert(0, str(UPSTREAM))
from skill_evolver.parallel_evolving_agent import OpenAIClient, ParallelSkillEvolver, Patch, PatchEdit


def make_evolver(output, skill, artifacts, cls=ParallelSkillEvolver, **kwargs):
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    client = OpenAIClient(
        model=MODEL, base_url=BASE_URL, api_key="EMPTY",
        cache_path=str(output / "evolution-cache"), generation_config={"seed": 42},
    )
    return cls(
        client, skill, output_dir=artifacts, parse_failure_dir=artifacts / "parse-failures",
        batch_size=1, merge_batch_size=2, max_workers=WORKERS, temperature=0.6,
        max_tokens=8192, prompt_variant="generic", patch_pipeline="json", **kwargs,
    )


def from_record(record):
    return Patch(
        reasoning=record["reasoning"], edits=[PatchEdit(**item) for item in record["edits"]],
        changelog_entries=record["changelog_entries"], batch_index=record["batch_index"],
    )


def safe_patch(patch):
    return bool(patch.edits) and all(ALLOWED_FILE.fullmatch(edit.file) for edit in patch.edits)


def draft_patches(output):
    """Save provenance and exact edits for each native MAP patch, in learning order."""
    records = read_json(output / "parsed_error_records.json")
    order = {row["task_id"]: index for index, row in enumerate(read_json(output / "selection.json"))}
    records.sort(key=lambda record: order[record["instance_id"]])
    directory = output / "candidate-drafts"
    directory.mkdir(exist_ok=True)
    raw_path = directory / "map-patches.json"
    evolver = make_evolver(output, output / "base-skill", directory)
    state = evolver.read_skill_state()
    if raw_path.exists():
        drafts = read_json(raw_path)
    else:
        drafts = [asdict(patch) for patch in evolver.run_map_phase(state, records)]
        save(raw_path, drafts)
    report = []
    for index, draft in enumerate(drafts, 1):
        task_id = records[draft["batch_index"] - 1]["instance_id"]
        target = directory / f"patch-{index:04d}.json"
        report.append({"index": index, "source_task": task_id, "path": str(target)})
        if target.exists():
            continue
        raw = from_record(draft)
        if safe_patch(raw):
            evolver.output_dir = directory / f"translation-{index:04d}"
            patch = evolver.run_translation_phase(state, raw)
        else:
            patch = raw
        save(target, {"raw": draft, "translated": asdict(patch)})
    seen = {item["source_task"] for item in report}
    save(directory / "index.json", {
        "patches": report, "failures_without_draft": [key for key in order if key not in seen],
    })
    return len(report)


def verify_format(output, skill, log):
    checker = output / "runner/skills/skill-creator/scripts/quick_validate.py"
    with log.open("a", encoding="utf-8") as messages:
        process = subprocess.run([sys.executable, "-B", str(checker), str(skill)],
                                 stdout=messages, stderr=subprocess.STDOUT)
    return process.returncode == 0


def check_documents(output, skill, tasks, directory):
    """Run the original worker and official scorer on these learning documents."""
    if not tasks:
        return {}
    directory.mkdir(parents=True, exist_ok=True)
    config_path = directory / "config.json"
    run = directory / "run"
    if not config_path.exists():
        config = read_json(output / "train-config.json")
        receipt = directory / "receipt.json"
        write_receipt(skill, receipt)
        assets = [name for name in ("FORMS.md", "REFERENCE.md", "scripts", "references")
                  if (skill / name).exists()]
        config["skill"] = static_spec(skill, receipt, assets)
        config["run"].update(task_ids=tasks, output_dir=str(run))
        save(config_path, config)
    if read_json(config_path)["run"]["task_ids"] != tasks:
        raise ValueError(f"Cannot resume a different task selection in {directory}")
    result = run / "scores/scoring-result.json"
    if not result.exists():
        args = ["--resume"] if (run / "manifest.json").is_file() else []
        worker_cli("run", "--config", config_path, *args)
        worker_cli("summarize", run, stdout=directory / "summary.log")
    scores = read_json(result)
    if scores["scorer_revision"] != SCORER_REV:
        raise ValueError("VAREX scorer revision changed")
    perfect = {r["task_id"]: r["numerator"] == 1 for r in scores["document_metrics"]
               if r["metric"] == "perfect_document"}
    if set(perfect) != set(tasks):
        raise ValueError(f"Wrong scorer task selection in {directory}")
    return perfect


def select_patches(output):
    """Keep a patch only if the cumulative skill fixes its source and protects passing docs."""
    directory = output / "candidate-validation"
    directory.mkdir(exist_ok=True)
    drafts = read_json(output / "candidate-drafts/index.json")["patches"]
    ledger_path = directory / "ledger.json"
    ledger = read_json(ledger_path) if ledger_path.exists() else []
    share = VALIDATION_BUDGET // len(drafts) if drafts else 0
    if drafts and share < 2:
        raise ValueError("Candidate budget cannot cover all drafts")
    baseline = [r["task_id"] for r in read_json(output / "build-manifest.json")["learning_attempts"]
                if r["perfect"] and r["answered"]]
    random.Random(42).shuffle(baseline)
    active = output / "base-skill"
    accepted_sources = []
    for row in ledger:
        if row["accepted"]:
            active = Path(row["candidate_skill"])
            accepted_sources.append(row["source_task"])
    checked = sum(row["episodes"] for row in ledger)
    for item in drafts[len(ledger):]:
        idx, task = item["index"], item["source_task"]
        case = directory / f"patch-{idx:04d}"
        case.mkdir(exist_ok=True)
        candidate = case / "skill"
        row = {**item, "accepted": False, "episodes": 0}

        def test_patch():
            patch = from_record(read_json(Path(item["path"]))["translated"])
            if not safe_patch(patch):
                return "empty or invalid patch"
            if not candidate.exists():
                staging = case / "staging"
                if staging.exists():
                    shutil.rmtree(staging)
                shutil.copytree(active, staging)
                # Applying exact translated edits requires no author model calls.
                evolver = make_evolver(output, staging, case / "apply")
                state = evolver.read_skill_state()
                patch.edits = evolver._sanitize_translated_edits(state, patch.edits)
                edits, _, _ = evolver.run_apply_phase_programmatic(state, patch)
                evolver._evolver.apply_edits(edits)
                staging.replace(candidate)
            if hashes(candidate) == hashes(active):
                return "no change after applying edits"
            if not verify_format(output, candidate, case / "format.log"):
                return "invalid format"
            if active != output / "base-skill":
                current = check_documents(output, active, [task], case / "before")
                row["episodes"] += 1
                if current[task]:
                    return "source already passes with accepted patches"
            panel = [d for d in dict.fromkeys([*reversed(accepted_sources), *baseline]) if d != task]
            panel = panel[:share - 2]
            tasks = [task, *panel]
            passed = check_documents(output, candidate, tasks, case / "after")
            row.update(episodes=row["episodes"] + len(tasks), protected=panel,
                       source_passed=passed[task], regressions=[d for d in panel if not passed[d]])
            if not passed[task]:
                return "source still fails"
            if row["regressions"]:
                return "previously passing document regressed"
            row.update(accepted=True, candidate_skill=str(candidate))
            return "accepted"

        row["decision"] = test_patch()
        checked += row["episodes"]
        if checked > VALIDATION_BUDGET:
            raise RuntimeError("Candidate validation budget exceeded")
        if row["accepted"]:
            active = candidate
            accepted_sources.append(task)
        ledger.append(row)
        save(ledger_path, ledger)
        print(f"Patch {idx}/{len(drafts)} ({task}): {row['decision']}; {checked}/{VALIDATION_BUDGET} episodes", flush=True)
    accepted = [row for row in ledger if row["accepted"]]
    save(directory / "summary.json", {
        "budget": VALIDATION_BUDGET, "episodes": checked, "draft_patches": len(drafts),
        "accepted_patches": len(accepted), "per_patch_max": share,
        "cumulative_skill": str(active),
    })
    return len(accepted)


def merge_accepted(output, stage):
    """Use native consolidation on the patches that passed candidate validation."""
    accepted = [row for row in read_json(output / "candidate-validation/ledger.json") if row["accepted"]]
    drafts = [read_json(Path(row["path"]))["raw"] for row in accepted]
    return merge_drafts(output, stage, drafts)


def merge_drafts(output, stage, drafts):
    """Run native consolidation on already authored MAP patches."""
    patches = [from_record(draft) for draft in drafts]

    class ValidatedPatchEvolver(ParallelSkillEvolver):
        def run_map_phase(self, skill_state, records):
            return patches

    stage.mkdir()
    skill = stage / "skill"
    shutil.copytree(output / "base-skill", skill)
    evolver = make_evolver(output, skill, stage / "intermediates", cls=ValidatedPatchEvolver)
    prior = Path.cwd()
    os.chdir(output / "runner")
    try:
        result = evolver.run([], input_mode="records")
    finally:
        os.chdir(prior)
    (stage / "changelog.md").write_text("\n".join(result["changelog"]) + "\n", encoding="utf-8")
    return str(stage)


def check_final(output, merged):
    """Select the merged skill if it preserves the verified gains; otherwise keep the checked cumulative one."""
    directory = output / "final-training-check"
    directory.mkdir(exist_ok=True)
    ledger = [row for row in read_json(output / "candidate-validation/ledger.json") if row["accepted"]]
    protected = sorted({d for row in ledger for d in [row["source_task"], *row["protected"]]})
    ids = read_json(output / "build-manifest.json")["learning_task_ids"]
    fallback = Path(ledger[-1]["candidate_skill"])
    if verify_format(output, merged / "skill", directory / "format.log"):
        passed = check_documents(output, merged / "skill", ids, directory / "merged")
        regressions = [doc for doc in protected if not passed[doc]]
        if not regressions and hashes(merged / "skill") != hashes(output / "base-skill"):
            save(directory / "selection.json", {"source": "merged", "protected_regressions": []})
            return str(merged / "skill")
    else:
        regressions = protected
    check_documents(output, fallback, ids, directory / "cumulative")
    save(directory / "selection.json", {"source": "cumulative", "protected_regressions": regressions})
    return str(fallback)


def release(output, skill, output_dir, *, upstream_changelog=None):
    """Write an actual base-to-final diff, including any corrections made by the updater."""
    base = output / "base-skill"
    output_dir.mkdir(exist_ok=True)
    target = output_dir / "skill"
    if not target.exists():
        shutil.copytree(skill, target)
    if hashes(target) != hashes(skill):
        raise ValueError("Final skill differs from its verified snapshot")
    left, right = hashes(base), hashes(skill)
    diff = []
    for name in sorted(left.keys() | right.keys()):
        if left.get(name) == right.get(name):
            continue
        old = (base / name).read_text(encoding="utf-8").splitlines(keepends=True) if name in left else []
        new = (skill / name).read_text(encoding="utf-8").splitlines(keepends=True) if name in right else []
        diff.extend(difflib.unified_diff(old, new, f"a/{name}" if name in left else "/dev/null",
                                         f"b/{name}" if name in right else "/dev/null"))
    (output_dir / "skill.patch").write_text("".join(diff), encoding="utf-8")
    selection = read_json(output / "final-training-check/selection.json")
    text = f"Selected {selection['source']} skill after checking the 150 learning documents.\n"
    if upstream_changelog is not None:
        changes = upstream_changelog.read_text(encoding="utf-8").strip()
        if changes:
            text += "\n" + changes + "\n"
    if (output / "candidate-validation/ledger.json").is_file():
        text += "Candidate decisions appear in candidate-validation/ledger.json.\n"
    (output_dir / "changelog.md").write_text(text, encoding="utf-8")
    return str(output_dir)
