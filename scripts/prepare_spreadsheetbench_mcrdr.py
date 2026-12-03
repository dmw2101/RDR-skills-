"""Prepare the pinned SpreadsheetBench-Verified assets and MCRDR root-only base bundle."""

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TRACE2SKILL_REVISION = "3d0b52a140f002a512930252b613c49048f7d5ac"
DATASET_SHA256 = "bcecaa89a005bd4e3bbe98da150a86e8062c27f262e575d5e47bd9861b3525e7"
SCORER_REVISION = "49b73a94775fb489063f60ca1865e3a650079a79"
SCORER_SHA256 = "4ae77cee8df01d1f34684fceab972810d696886533d33be2e89373de6b4d3de3"
SKILL_ID = "spreadsheetbench_xlsx_base"


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def strip_front_matter(text):
    if not text.startswith("---"):
        raise ValueError("base XLSX skill has no YAML front matter")
    end = text.find("\n---", 3)
    if end < 0:
        raise ValueError("base XLSX skill front matter is not closed")
    return text[end + 4:].lstrip("\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--trace2skill-repo", type=Path,
                        default=Path("/home/f20230459/Trace2Skill"))
    parser.add_argument("--data-dir", type=Path, default=Path(
        "/home/f20230459/Trace2Skill/data/spreadsheetbench_verified/spreadsheetbench_verified_400"))
    parser.add_argument("--scorer-source", type=Path, default=Path(
        "/home/f20230459/RDR-skills-/experiments/results/spreadsheetbench-verified-smoke/"
        "scorer/evaluation_official.py"))
    args = parser.parse_args()

    upstream = args.trace2skill_repo.resolve()
    skill_source = upstream / "spreadsheet_agent/skills/xlsx/SKILL.md"
    recalc_source = upstream / "spreadsheet_agent/skills/xlsx/recalc.py"
    license_source = upstream / "spreadsheet_agent/skills/xlsx/LICENSE.txt"
    source_revision = subprocess.check_output(
        ["git", "-C", str(upstream), "rev-parse", "HEAD"], text=True).strip()
    if source_revision != TRACE2SKILL_REVISION:
        raise ValueError(f"Trace2Skill checkout revision changed: {source_revision}")
    if not skill_source.is_file() or not recalc_source.is_file() or not license_source.is_file():
        raise ValueError("Trace2Skill base XLSX skill bundle is incomplete")
    source_hash, recalc_hash, license_hash = map(sha256, (skill_source, recalc_source, license_source))

    data_dir = args.data_dir.resolve()
    dataset = data_dir / "dataset.json"
    if not dataset.is_file() or sha256(dataset) != DATASET_SHA256:
        raise ValueError("SpreadsheetBench-Verified dataset differs from the pinned snapshot")
    rows = json.loads(dataset.read_text(encoding="utf-8"))
    if len(rows) != 400 or len({str(row["id"]) for row in rows}) != 400:
        raise ValueError("expected 400 unique SpreadsheetBench task IDs")
    data_files = []
    for row in rows:
        directory = (data_dir / row.get("spreadsheet_path", f"spreadsheet/{row['id']}")).resolve()
        if not directory.is_relative_to(data_dir) or not directory.is_dir():
            raise ValueError(f"missing or unsafe task directory for {row['id']}")
        files = sorted(directory.glob("*.xlsx"))
        inputs = [p for p in files if ("answer" not in p.name.lower()
                                       and "golden" not in p.name.lower()
                                       and "output" not in p.name.lower())]
        gold = [p for p in files if p.name.endswith(("_answer.xlsx", "_golden.xlsx"))
                or p.name == "golden.xlsx"]
        if len(inputs) != 1 or len(gold) != 1:
            raise ValueError(f"task {row['id']} does not have one input and one golden workbook")
        data_files.extend({"task_id": str(row["id"]),
                           "path": path.relative_to(data_dir).as_posix(),
                           "sha256": sha256(path)} for path in (inputs[0], gold[0]))

    scorer_source = args.scorer_source.resolve()
    if not scorer_source.is_file() or sha256(scorer_source) != SCORER_SHA256:
        raise ValueError("official scorer copy is missing or differs from the pinned source")
    scorer_dir = ROOT / "benchmarks/local-data/spreadsheetbench_verified_400/scorer"
    scorer_dir.mkdir(parents=True, exist_ok=True)
    scorer_target = scorer_dir / "evaluation_official.py"
    if scorer_target.exists() and sha256(scorer_target) != SCORER_SHA256:
        raise ValueError("refusing to overwrite a different pinned scorer")
    if not scorer_target.exists():
        shutil.copyfile(scorer_source, scorer_target)
    write_json(scorer_dir / "manifest.json", {
        "repository": "https://github.com/RUCKBReasoning/SpreadsheetBench",
        "revision": SCORER_REVISION,
        "relative_source": "evaluation/evaluation.py",
        "sha256": SCORER_SHA256,
        "local_filename": "evaluation_official.py",
    })
    write_json(ROOT / "benchmarks/local-data/spreadsheetbench_verified_400/manifest.json", {
        "benchmark": "SpreadsheetBench-Verified",
        "trace2skill_repository_revision": TRACE2SKILL_REVISION,
        "data_directory": str(data_dir),
        "dataset_sha256": DATASET_SHA256,
        "instances": len(rows),
        "ordered_split": {"dev": [0, 200], "heldout": [200, 400]},
        "input_and_golden_files": data_files,
        "official_scorer_revision": SCORER_REVISION,
        "official_scorer_sha256": SCORER_SHA256,
    })

    bundle = ROOT / "skills" / SKILL_ID
    initial = strip_front_matter(skill_source.read_text(encoding="utf-8-sig"))
    initial_path = bundle / "initial.md"
    bundle.mkdir(parents=True, exist_ok=True)
    if initial_path.exists() and initial_path.read_text(encoding="utf-8") != initial:
        raise ValueError("existing MCRDR base skill differs; refusing to replace it")
    if not initial_path.exists():
        initial_path.write_text(initial, encoding="utf-8", newline="")
    files_dir = bundle / "files"
    files_dir.mkdir(exist_ok=True)
    for source, target in ((recalc_source, files_dir / "recalc.py"),
                           (license_source, bundle / "LICENSE.txt")):
        if target.exists() and sha256(target) != sha256(source):
            raise ValueError(f"existing skill asset differs; refusing to replace {target}")
        if not target.exists():
            shutil.copyfile(source, target)

    feature_catalog = json.loads((ROOT / "skills/feature_schemas.json").read_text(encoding="utf-8"))
    if "spreadsheetbench" not in feature_catalog:
        raise ValueError("the existing spreadsheet feature schema is missing")
    write_json(bundle / "feature_schema.json", {SKILL_ID: feature_catalog["spreadsheetbench"]})
    source_record = {
        "benchmark": "SpreadsheetBench-Verified",
        "skill_role": "unmodified pre-learning base skill",
        "source_repository": str(upstream),
        "source_revision": source_revision,
        "source_skill_path": "spreadsheet_agent/skills/xlsx/SKILL.md",
        "source_skill_sha256_including_front_matter": source_hash,
        "front_matter_removed_for_compilation": True,
        "compiled_markdown_sha256": hashlib.sha256(initial.encode("utf-8")).hexdigest(),
        "recalc_source_path": "spreadsheet_agent/skills/xlsx/recalc.py",
        "recalc_sha256": recalc_hash,
        "license_path": "spreadsheet_agent/skills/xlsx/LICENSE.txt",
        "license_sha256": license_hash,
        "excluded_from_this_bundle": [
            "released_skills/xlsx-35B",
            "released_skills/xlsx-122B",
            "released_skills/trace2skill-xlsx-35B-combined",
            "released_skills/trace2skill-xlsx-122B-combined",
        ],
    }
    write_json(bundle / "source.json", source_record)

    sys.path.insert(0, str(ROOT / "src"))
    from rdr_engine.skill_compiler import FeatureSchema, LineRange, SkillBundle, SkillIR
    from rdr_engine.skill_cases import SkillConditionEvaluator
    from rdr_engine import RDREngine
    compiled = bundle / "compiled"
    if (compiled / "manifest.json").is_file():
        tree, _ = SkillBundle.load(bundle)
        if len(tree.nodes) != 1 or tree.nodes[0].id != 0:
            raise ValueError("existing base skill bundle is not root-only")
    else:
        line_count = len(initial.splitlines(keepends=True))
        schema = FeatureSchema.from_file(bundle / "feature_schema.json", SKILL_ID)
        ir = SkillIR(root=[LineRange(start=1, end=line_count)], rules=[], excluded=[])
        write_json(compiled / "ir.json", ir.model_dump())
        tree, _ = SkillBundle.build(
            bundle, ir_path=compiled / "ir.json", feature_schema=schema,
            model_id="source-exact-manual-root-only", tree_shape="root_only")
    if len(tree.nodes) != 1 or tree.nodes[0].id != 0:
        raise ValueError("compiled MCRDR root must contain exactly node 0")

    from rdr_service.backend import RDRBackend
    receipt_path = ROOT / "experiments/spreadsheetbench/receipt-base-skill.json"
    receipt = RDRBackend(ROOT / "experiments/snapshots").prepare(bundle)
    write_json(receipt_path, receipt)

    print(json.dumps({
        "dataset_manifest": str(ROOT / "benchmarks/local-data/spreadsheetbench_verified_400/manifest.json"),
        "scorer": str(scorer_target),
        "skill_bundle": str(bundle),
        "tree_nodes": len(tree.nodes),
        "root_fragments": len(tree.nodes[0].conclusion["fragments"]),
        "receipt": str(receipt_path),
        "artifact_id": receipt["artifact_id"],
        "scorer_sha256": SCORER_SHA256,
        "base_skill_sha256": source_hash,
        "recalc_sha256": recalc_hash,
        "dataset_tasks": len(rows),
        "inputs_and_golden_files_hashed": len(data_files),
        "split": {"dev": 200, "heldout": 200},
    }, indent=2))


if __name__ == "__main__":
    main()
