#!/bin/bash
set -euo pipefail
out="$(cd "$(dirname "$0")" && pwd)"
cd $REPO
exec 9>"$out/launch.lock"
flock -n 9
export PYTHONUNBUFFERED=1
arm=preflight
log() { printf '%s %s\n' "$(date -Iseconds)" "$*" | tee -a "$out/phases.log"; }
trap 'status=$?; if ((status)); then log "Stopped in $arm (exit $status)"; fi' EXIT

.venv/bin/python - "$out" <<'PY'
import hashlib
import json
from pathlib import Path
import sys

out = Path(sys.argv[1])
protocol = json.loads((out/'protocol.json').read_text())
for arm in protocol['arm_order']:
    p = out/'configs'/f'{arm}.json'
    assert hashlib.sha256(p.read_bytes()).hexdigest()==protocol['arms'][arm]['config_sha256']
PY

for arm in trace2skill mcrdr; do
  if [[ ! -s "$out/$arm/summary.json" ]]; then
    log "Evaluating $arm on 200 held-out sheets"
    resume=()
    if [[ -f "$out/$arm/manifest.json" ]]; then resume=(--resume); fi
    .venv/bin/python "$out/run_no_deadline.py" --config "$out/configs/$arm.json" "${resume[@]}" >> "$out/$arm.log" 2>&1
    log "Scoring $arm with the official SpreadsheetBench scorer"
    .venv/bin/python -m skill_agent summarize "$out/$arm" >> "$out/$arm.log" 2>&1
  fi
done
log 'Complete: Trace2Skill and MCRDR scored'
