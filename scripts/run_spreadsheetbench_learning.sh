#!/bin/bash
set -euo pipefail
# Use a prepared run directory with split.json, mcrdr-learner.json, and
# trace2skill/{worker,analysis,evolution}-generation.json. For patch validation,
# populate skills/skill-creator/scripts/quick_validate.py in that directory.
if [[ $# -lt 1 || $# -gt 2 ]]; then
    printf 'Usage: %s RUN_DIRECTORY [--preflight]\n' "$0" >&2
    exit 2
fi
out="$(cd "$1" && pwd)"
shift
if [[ $# -eq 1 && "$1" != "--preflight" ]]; then
    printf 'Unknown option: %s\n' "$1" >&2
    exit 2
fi
repo="$(cd "$(dirname "$0")/.." && pwd)"
upstream="$(cd "$repo/../Trace2Skill" && pwd)"
trace="$out/trace2skill"
data="$upstream/data/spreadsheetbench_verified/spreadsheetbench_verified_400"
scorer="$repo/benchmarks/local-data/spreadsheetbench_verified_400/scorer"
py="$repo/.venv/bin/python"
export PATH="$repo/.venv/bin:$PATH"
export PYTHONPATH="$scorer:$upstream:$upstream/src:$repo/src"
export PYTHONUNBUFFERED=1
export OPENAI_API_KEY=EMPTY

phase() {
    printf '%s %s\n' "$(date -Iseconds)" "$1" | tee -a "$out/phases.log"
    printf '%s\n' "$1" > "$out/phase"
}

if [[ $# -eq 1 && "$1" == "--preflight" ]]; then
    cd "$upstream"
    "$py" - <<'PY'
import pathlib
import evaluate_with_official
import openpyxl
import pandas
from analysis.run_error_analysis import main
from skill_evolver.run_parallel_skill_evolution import main
import evaluation_official
assert evaluate_with_official.official_compare_workbooks is evaluation_official.compare_workbooks
assert '/benchmarks/local-data/' in str(pathlib.Path(evaluation_official.__file__).resolve())
print('Native pipeline, official scorer and spreadsheet libraries import successfully.')
PY
    python -c 'import openpyxl,pandas'
    command -v libreoffice
    "$py" "$out/skills/skill-creator/scripts/quick_validate.py" "$upstream/spreadsheet_agent/skills/xlsx"
    exit
fi

exec 9>"$out/launch.lock"
flock -n 9
trap 'code=$?; if (( code )); then printf "%s stopped in %s with exit %s\n" "$(date -Iseconds)" "$(cat "$out/phase" 2>/dev/null || echo startup)" "$code" >> "$out/phases.log"; fi' EXIT

cd "$upstream"
phase trace2skill-collect
OPENAI_BASE_URL=http://127.0.0.1:8000/v1 "$py" run_spreadsheetbench.py \
  --data_path "$data" --output_dir "$trace/outputs" --working_dir "$trace/work" \
  --agent cli_skill_preloaded --skills_dir spreadsheet_agent/skills --model qwen3.5-4b \
  --generation_config "$trace/worker-generation.json" --temperature 1.0 --seeds 42 \
  --start_idx 0 --end_idx 200 --max_turns 100 --workers 1 \
  --log_dir "$trace/logs" --log_format markdown --results_file "$trace/results.json" > "$trace/worker.log" 2>&1

phase trace2skill-score-learning-traces
"$py" -c 'from evaluate_with_official import official_compare_workbooks; assert official_compare_workbooks is not None'
"$py" evaluate_with_official.py --data_path "$data" --output_dir "$trace/outputs" \
  --start_idx 0 --end_idx 200 --results_file "$trace/official-scores.json" > "$trace/scorer.log" 2>&1

failure_ids="$("$py" - "$out" <<'PY'
import json, sys
from pathlib import Path
out = Path(sys.argv[1])
trace = out / 'trace2skill'
ids = json.loads((out / 'split.json').read_text())['learning']
scores = json.loads((trace / 'official-scores.json').read_text())['results']
assert [str(row['id']) for row in scores] == ids, 'The scorer did not return the full ordered learning split'
failed = [str(row['id']) for row in scores if not row['success']]
(trace / 'failed-ids.json').write_text(json.dumps(failed, indent=2) + '\n')
print(','.join(failed))
PY
)"
if [[ -n "$failure_ids" ]]; then
    phase trace2skill-failure-analysis
    "$py" - <<'PY'
from skill_agent.models import _hand_over
_hand_over("http://127.0.0.1:8001", ["http://127.0.0.1:8000"])
PY
    "$py" analysis/run_error_analysis.py --data_path "$data" --work_dir "$trace/work" \
      --logs_dir "$trace/logs" --output_dir "$trace/error-analysis" --instance_ids "$failure_ids" \
      --model qwen3.8-27b-int4 --base_url http://127.0.0.1:8001/v1 --seed 42 --workers 2 \
      --max_turns 30 --generation_config "$trace/analysis-generation.json" \
      --parsed_output "$trace/parsed-error-records.json" > "$trace/analysis.log" 2>&1
    if "$py" -c 'import json,sys; sys.exit(0 if json.load(open(sys.argv[1])) else 1)' "$trace/parsed-error-records.json"; then
        phase trace2skill-patch-evolution
        cp -r "$upstream/spreadsheet_agent/skills/xlsx" "$trace/working-skill"
        cd "$out"
        "$py" -m skill_evolver.run_parallel_skill_evolution \
          --input-json "$trace/parsed-error-records.json" --skill-dir "$trace/working-skill" \
          --model qwen3.8-27b-int4 --base-url http://127.0.0.1:8001/v1 --seed 42 \
          --batch-size 1 --max-workers 2 --max-tokens 8192 --prompt generic --patch-pipeline json \
          --generation-config "$trace/evolution-generation.json" --save-intermediates \
          --intermediates-dir "$trace/intermediates" --parse-failure-dir "$trace/parse-failures" \
          --changelog "$trace/changelog.md" --patch-file "$trace/skill.patch" \
          --output-dir "$trace/evolved-skill" > "$trace/evolution.log" 2>&1
        if [[ -s "$trace/skill.patch" ]]; then
            "$py" "$out/skills/skill-creator/scripts/quick_validate.py" "$trace/evolved-skill" > "$trace/validation.log" 2>&1
        else
            printf '%s\n' 'Trace2Skill completed without a patch.' > "$trace/no-patch.txt"
        fi
    else
        printf '%s\n' 'The upstream analyzer produced no pass-gated records.' > "$trace/no-patch.txt"
    fi
else
    printf '%s\n' 'The base skill passed all 200 learning tasks.' > "$trace/no-patch.txt"
fi

phase mcrdr-learn
cd "$repo"
"$py" -m trace_learner learn --config "$out/mcrdr-learner.json" > "$out/mcrdr.log" 2>&1
phase learning-complete
