set -eu
export PYTHONPATH="$HOME/Trace2Skill:$HOME/Trace2Skill/src"
export PYTHONUNBUFFERED=1 OPENAI_API_KEY=EMPTY
script_path="$PWD/retry_batch3.py"
for i in $(seq 1 30); do
 if python3 - <<'PYNET'
import json
from urllib.request import urlopen

base = 'http://127.0.0.1:8001'
assert json.load(urlopen(base+'/v1/models', timeout=3))['data'][0]['max_model_len'] == 114688
metrics = urlopen(base+'/metrics', timeout=3).read().decode().splitlines()
counts = [float(x.split()[-1]) for x in metrics if x.startswith(('vllm:num_requests_running{','vllm:num_requests_waiting{'))]
assert counts == [0,0]
PYNET
 then
   cd ..
   exec "$HOME/RDR-skills-/.venv/bin/python" "$script_path"
 fi
 sleep 2
done
echo 'Model server did not become idle' >&2
exit 1
