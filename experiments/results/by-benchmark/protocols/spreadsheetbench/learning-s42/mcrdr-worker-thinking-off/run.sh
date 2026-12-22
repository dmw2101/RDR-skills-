#!/bin/bash
set -uo pipefail
new="$(cd "$(dirname "$0")" && pwd)"
out="$(dirname "$new")"
cd $REPO || exit 1
exec 9>"$new/launch.lock"
flock -n 9 || exit 1
printf '%s mcrdr-worker-thinking-off\n' "$(date -Iseconds)" >> "$out/phases.log"
printf '%s\n' 'mcrdr-worker-thinking-off' > "$out/phase"
.venv/bin/python -u -m trace_learner learn --config "$new/learner.json" > "$new/mcrdr.log" 2>&1
code=$?
if [[ "$code" == 0 ]]; then
    next=learning-complete
else
    next=mcrdr-worker-thinking-off-failed
fi
printf '%s %s\n' "$(date -Iseconds)" "$next" >> "$out/phases.log"
printf '%s\n' "$next" > "$out/phase"
exit "$code"
