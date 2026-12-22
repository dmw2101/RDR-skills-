#!/usr/bin/env bash
set -euo pipefail
umask 077
cd $REPO
root="$PWD/experiments/results/varex-trace2skill-full-150"
work="$root/mcrdr-source-only"
eval_dir="$root/evaluation"
py="$PWD/.venv/bin/python"
source $HOME/.typesafe.env
export PATH="$HOME/micromamba/envs/pdftools/bin:$PATH" HF_HUB_OFFLINE=1 HF_DATASETS_OFFLINE=1
unset PDF_STABLE_LS
worker_pid=
service_pid=
exec 9>"$eval_dir/run-s43.lock"
flock -n 9
log() { echo "$(date -Is) $*"; }
phase() { log "$*"; printf '%s\n' "$*" > "$eval_dir/phase-s43"; }
cleanup() {
    local rc=$?
    if [[ -n "$worker_pid" ]]; then kill -TERM -- "-$worker_pid" 2>/dev/null || true; fi
    if [[ -n "$service_pid" ]]; then kill "$service_pid" 2>/dev/null || true; fi
    if (( rc != 0 )); then phase "failed (exit $rc)"; fi
}
trap cleanup EXIT
trap 'exit 143' TERM INT
healthy() {
    "$py" -c 'from urllib.request import urlopen; import sys; urlopen(f"http://127.0.0.1:{sys.argv[1]}/health", timeout=4).close()' "$1" >/dev/null 2>&1
}
wait_ready() {
    local deadline=$((SECONDS + 1800))
    until healthy "$1"; do
        kill -0 "$2" 2>/dev/null || return 1
        (( SECONDS < deadline )) || return 1
        sleep 4
    done
}

phase "queued after MCRDR final 150-document check"
exec 8<>"$work/run.lock"
flock -s 8
grep -q '^complete;' "$work/phase" || { log "MCRDR learning-set check did not finish."; exit 1; }
if ss -H -ltn '( sport = :8000 or sport = :8001 or sport = :18766 )' | grep -q .; then
    log "A required port is busy. Left its owner running."
    exit 1
fi
used=$(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits | head -n1)
(( used <= 1000 )) || { log "GPU is occupied ($used MiB)."; exit 1; }

phase "starting evaluation worker and frozen-tree service"
"$py" -Bu -m rdr_service serve --store "$PWD/experiments/snapshots" --port 18766 >> "$eval_dir/service-s43.log" 2>&1 8>&- 9>&- &
service_pid=$!
setsid $HOME/gpu-tests/serve_4b.sh >> "$eval_dir/model-s43.log" 2>&1 8>&- 9>&- &
worker_pid=$!
wait_ready 18766 "$service_pid"
wait_ready 8000 "$worker_pid"
log "Qwen3.5-4B and RDR service ready."

run_arm() {
    local label=$1 config=$2 output=$3
    local -a resume=()
    phase "$label on 149 documents, seed 43"
    if [[ -e "$output/manifest.json" ]]; then resume=(--resume); fi
    if ! "$py" -Bu -m skill_agent run --config "$config" "${resume[@]}" 8>&- 9>&-; then
        log "$label stopped early. Retrying once with saved episodes."
        "$py" -Bu -m skill_agent run --config "$config" --resume 8>&- 9>&-
    fi
    "$py" -Bu -m skill_agent summarize "$output" > "$eval_dir/$label-official-summary.log" 8>&- 9>&-
    log "$label scored."
}
run_arm trace2skill "$root/evaluation-configs/trace2skill-s43.json" "$eval_dir/trace2skill-s43"
run_arm mcrdr "$work/evaluation-config-s43.json" "$work/evaluation-s43"
phase "reporting paired evaluation results"
"$py" - "$root" "$work" <<'PY'
import json
from pathlib import Path
import sys
from skill_agent.experiments import load_run
from skill_agent.storage import write_json

root, work = map(Path, sys.argv[1:])
manifest = json.loads((root/"build-manifest.json").read_text())
ids = manifest["evaluation_task_ids"]
splits = {"all":ids, **manifest["evaluation_subsets"]}
arms = {"trace2skill":root/"evaluation/trace2skill-s43", "mcrdr":work/"evaluation-s43"}
results = {}
for arm, path in arms.items():
    run, records = load_run(path)
    if [t["id"] for t in run["tasks"]] != ids or run["config"]["model"]["options"]["seed"] != 43:
        raise ValueError(f"Unexpected task order or seed for {arm}")
    score = json.loads((path/"scores/scoring-result.json").read_text())
    if score["scorer_revision"] != manifest["datasets"]["evaluation"]["scorer_revision"]:
        raise ValueError(f"Unexpected scorer for {arm}")
    metrics = {(row["task_id"], row["metric"]): (row["numerator"],row["denominator"])
               for row in score["document_metrics"]}
    unanswered = {record["task_id"] for record in records if record["prediction"] is None}
    results[arm] = {}
    for name, docs in splits.items():
        fields = [metrics[(doc,"normalized_field_em")] for doc in docs]
        correct = [doc for doc in docs if metrics[(doc,"perfect_document")][0] == 1]
        results[arm][name] = {
            "documents":len(docs), "fully_correct":len(correct), "fully_correct_ids":correct,
            "normalized_field_em":sum(n for n,_ in fields)/sum(d for _,d in fields),
            "unanswered":len(unanswered.intersection(docs)),
        }
comparison = {}
for name in splits:
    tree, trace = results["mcrdr"][name], results["trace2skill"][name]
    comparison[name] = {
        metric:tree[metric]-trace[metric] for metric in ("fully_correct","normalized_field_em","unanswered")
    }
    comparison[name]["mcrdr_only_correct"] = sorted(set(tree["fully_correct_ids"])-set(trace["fully_correct_ids"]))
    comparison[name]["trace2skill_only_correct"] = sorted(set(trace["fully_correct_ids"])-set(tree["fully_correct_ids"]))
write_json(root/"evaluation/comparison-s43.json",{
    "seed":43, "results":results, "mcrdr_minus_trace2skill":comparison,
})
print("Saved paired results for all documents, dev, and held-out.")
PY
phase "complete"
