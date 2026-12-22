#!/usr/bin/env bash
set -euo pipefail
umask 077
cd $REPO
root="$PWD/experiments/results/varex-trace2skill-full-150"
work="$root/mcrdr-source-only"
py="$PWD/.venv/bin/python"
models=$HOME/gpu-tests
exec 9>"$work/run.lock"
flock -n 9
source $HOME/.typesafe.env
export PATH="$HOME/micromamba/envs/pdftools/bin:$PATH" HF_HUB_OFFLINE=1 HF_DATASETS_OFFLINE=1
unset PDF_STABLE_LS
worker_pid=
inspector_pid=
service_pid=

log() { echo "$(date -Is) $*"; }
timing() { printf '%s\t%s\t%s\n' "$(date -Is)" "$1" "$2" >> "$work/timing.tsv"; }
phase() { log "$*"; printf '%s\n' "$*" > "$work/phase"; }
request() {
    "$py" - "$@" <<'PY_HTTP'
from http.client import HTTPConnection
import sys

method, port, path, timeout = sys.argv[1:]
connection = HTTPConnection("127.0.0.1", int(port), timeout=int(timeout))
try:
    connection.request(method, path, body=b"" if method == "POST" else None)
    response = connection.getresponse()
    if response.status != 200:
        raise SystemExit(f"{method} {path}: HTTP {response.status} {response.reason}")
    response.read()
finally:
    connection.close()
PY_HTTP
}
healthy() { request GET "$1" /health 4 >/dev/null 2>&1; }

wait_ready() {
    local deadline=$((SECONDS + 1800))
    until healthy "$1"; do
        kill -0 "$2" 2>/dev/null || return 1
        (( SECONDS < deadline )) || return 1
        sleep 4
    done
}

stop_owned_models() {
    local pid
    for pid in "$worker_pid" "$inspector_pid"; do
        if [[ -n "$pid" ]]; then
            kill -TERM -- "-$pid" 2>/dev/null || true
        fi
    done
    for pid in "$worker_pid" "$inspector_pid"; do
        if [[ -n "$pid" ]]; then wait "$pid" 2>/dev/null || true; fi
    done
    worker_pid=
    inspector_pid=
}
cleanup() {
    local rc=$?
    [[ -z "$service_pid" ]] || kill "$service_pid" 2>/dev/null || true
    stop_owned_models
    if (( rc != 0 )); then phase "failed (exit $rc)"; fi
}
trap cleanup EXIT
trap 'exit 143' TERM INT

ensure_models() {
    if healthy 8000 && healthy 8001; then return; fi
    stop_owned_models
    if ss -H -ltn '( sport = :8000 or sport = :8001 )' | grep -q .; then
        log "Model ports are busy; the experiment will leave their owners running."
        return 1
    fi
    local used start
    used=$(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits | head -n1)
    (( used <= 1000 )) || { log "GPU is occupied ($used MiB)."; return 1; }
    start=$SECONDS
    setsid "$models/serve_27b.sh" >> "$work/model-27b.log" 2>&1 9>&- &
    inspector_pid=$!
    wait_ready 8001 "$inspector_pid" || return 1
    request POST 8001 '/sleep?level=1' 900 || return 1
    setsid "$models/serve_4b.sh" >> "$work/model-4b.log" 2>&1 9>&- &
    worker_pid=$!
    wait_ready 8000 "$worker_pid" || return 1
    timing model_startup "$((SECONDS - start))"
    log "Both owned model servers are ready."
}

phase "queued after the Trace2Skill build on the shared GPU"
while true; do
    state=$("$py" -c 'import json,sys; print(json.load(open(sys.argv[1]))["phase"])' "$root/status.json")
    if [[ "$state" == complete* ]]; then
        if flock -n "$root/build.lock" true; then break; fi
    elif [[ "$state" == failed* ]] && flock -n "$root/build.lock" true; then
        log "Trace2Skill exited with phase '$state'; MCRDR can run independently."
        break
    fi
    sleep 15
done
phase "starting MCRDR from the root on 150 learning documents"
start_total=$SECONDS
if ss -H -ltn 'sport = :18766' | grep -q .; then
    log "The RDR service port is in use."
    exit 1
fi
"$py" -Bu -m rdr_service serve --store "$PWD/experiments/snapshots" --port 18766 >> "$work/service.log" 2>&1 9>&- &
service_pid=$!
wait_ready 18766 "$service_pid"
interrupts=0
crashes=0
attempt=0
while true; do
    ensure_models
    attempt=$((attempt + 1))
    start=$SECONDS
    log "Learning attempt $attempt started."
    code=0
    "$py" -Bu -m trace_learner learn --config "$work/learner.json" 9>&- || code=$?
    timing "learning_attempt_$attempt" "$((SECONDS - start))"
    log "Learning attempt $attempt returned $code."
    if (( code == 0 )); then break; fi
    if (( code == 3 )); then
        interrupts=$((interrupts + 1))
        (( interrupts <= 5 )) || exit "$code"
    else
        crashes=$((crashes + 1))
        (( crashes <= 1 )) || exit "$code"
    fi
    sleep 30
    timing learning_retry_pause 30
done
"$py" -m trace_learner status --config "$work/learner.json" > "$work/learning-status.json"
"$py" - "$work" <<'PY'
import json
from pathlib import Path
import sys
from rdr_service.backend import RDRBackend
from skill_agent.storage import write_json

work = Path(sys.argv[1])
status = json.loads((work / "learning-status.json").read_text())
settings = json.loads((work / "learner.json").read_text())
assert status["rounds_done"] == status["rounds_total"] == 150
ledger = [entry for file in sorted((work / "learning/rounds").glob("r*/ledger.json"))
          for entry in json.loads(file.read_text())]
checks = [entry["validation"] for entry in ledger if "validation" in entry]
assert all(set(c["fixed"]) == set(c["passes"]) and not c["regressions"] for c in checks)
write_json(work / "candidate-check-summary.json", {
    "candidates": len(ledger), "accepted": status["accepted"],
    "failed_source_replays": sum(len(attempts) for c in checks for attempts in c["passes"].values()),
    "prior_success_replays": 0,
})
receipt = RDRBackend(settings["validation"]["store"]).prepare(Path(status["current_skill"]))
write_json(work / "final-receipt.json", receipt)
print(f'Frozen MCRDR tree v{status["current_version"]}; {status["accepted"]} accepted rules.')
PY
phase "one final training-set verification using official VAREX scoring"
ensure_models
start=$SECONDS
resume=()
if [[ -e "$work/final-training-check/manifest.json" ]]; then resume=(--resume); fi
code=0
"$py" -Bu -m skill_agent run --config "$work/final-training-config.json" "${resume[@]}" 9>&- || code=$?
if (( code != 0 )); then
    timing final_training_check_retry_attempt "$((SECONDS - start))"
    ensure_models
    start=$SECONDS
    "$py" -Bu -m skill_agent run --config "$work/final-training-config.json" --resume 9>&-
fi
"$py" -Bu -m skill_agent summarize "$work/final-training-check" 9>&-
"$py" - "$root" "$work" <<'PY'
import json
from pathlib import Path
import sys
from skill_agent.storage import write_json

root, work = map(Path, sys.argv[1:])
protocol = json.loads((work / "protocol.json").read_text())
task_ids = protocol["training_documents"]
if len(task_ids) != 150 or len(set(task_ids)) != 150:
    raise ValueError("Expected exactly 150 distinct learning documents")

def perfect_documents(path):
    score = json.loads(path.read_text())
    if score["scorer_revision"] != protocol["dataset"]["scorer_revision"]:
        raise ValueError(f"Unexpected official VAREX scorer version in {path}")
    rows = [r for r in score["document_metrics"] if r["metric"] == "perfect_document"]
    if len(rows) != len(task_ids) or {r["task_id"] for r in rows} != set(task_ids):
        raise ValueError(f"Unexpected document set in {path}")
    return {r["task_id"] for r in rows if r["numerator"] == 1}

baseline_score = root / "training/scores/scoring-result.json"
original = perfect_documents(baseline_score)
learned = perfect_documents(work / "final-training-check/scores/scoring-result.json")
regressions = sorted(original - learned)
recoveries = sorted(learned - original)
write_json(work / "final-training-check/comparison.json", {
    "baseline": "original PDF Markdown, preloaded",
    "baseline_score": str(baseline_score),
    "learned": "frozen MCRDR tree",
    "document_count": len(task_ids),
    "original_passes": len(original),
    "learned_passes": len(learned),
    "regressions": regressions,
    "recoveries": recoveries,
})
print(f"Final training check: {len(learned)}/{len(task_ids)} perfect vs {len(original)}/{len(task_ids)} original")
print(f"{len(regressions)} pass-to-fail and {len(recoveries)} fail-to-pass.")
PY
timing final_training_check "$((SECONDS - start))"
timing end_to_end_after_queue "$((SECONDS - start_total))"
phase "complete; 149-document evaluation prepared for a separate launch"
