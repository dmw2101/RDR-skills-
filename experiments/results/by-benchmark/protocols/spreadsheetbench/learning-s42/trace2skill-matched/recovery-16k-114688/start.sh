set -eu
export PYTHONPATH="$HOME/Trace2Skill:$HOME/Trace2Skill/src"
export PYTHONUNBUFFERED=1 OPENAI_API_KEY=EMPTY
for i in $(seq 1 120); do
 if python3 -c "from urllib.request import urlopen; import json; assert json.load(urlopen('http://127.0.0.1:8001/v1/models',timeout=3))['data'][0]['max_model_len']==114688" 2>/dev/null; then
   script_path="$PWD/resume.py"
   cd ..
   exec "$HOME/RDR-skills-/.venv/bin/python" "$script_path"
 fi
 sleep 3
done
echo '114688-token server did not become ready' >&2
exit 1
