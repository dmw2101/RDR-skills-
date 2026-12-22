import fcntl
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
from dataclasses import asdict
from datetime import datetime
from pathlib import Path
from urllib.request import urlopen

from skill_evolver import run_parallel_skill_evolution as cli
from skill_evolver.parallel_evolving_agent import ParallelSkillEvolver, Patch, PatchEdit, chunk_list
from src.react_agent.models import OpenAIClient

OUT = Path(__file__).resolve().parent
OLD = OUT.parent / 'patch-20261212-050320'
INPUTS = OLD / 'intermediates'
CAP = 64000
REQUEST_TIMEOUT = 4500
CONTEXT = 114688

def record(event, **fields):
    entry = dict(time=datetime.now().astimezone().isoformat(timespec='seconds'), event=event, **fields)
    with (OUT / 'events.jsonl').open('a') as f:
        f.write(json.dumps(entry) + '\n')
    print(entry, flush=True)

def load_patch(data):
    return Patch(reasoning=data['reasoning'], edits=[PatchEdit(**e) for e in data['edits']],
                 changelog_entries=data['changelog_entries'], batch_index=data['batch_index'], raw_json=data.get('raw_json', {}))

def read_patches(folder):
    return [load_patch(json.loads(f.read_text())) for f in sorted(folder.glob('*.json'))]

class Recovery(ParallelSkillEvolver):
    def run_map_phase(self, state, records):
        drafts = read_patches(INPUTS / 'map_patches')
        assert len(drafts) == len(records) == 89
        return drafts

    def run_reduce_phase(self, state, patches):
        first = read_patches(INPUTS / 'merge_level_1')
        second = read_patches(INPUTS / 'merge_level_2')
        assert len(first) == 18 and len(second) == 8
        assert first[10:15] == second[2:7]
        checkpoints = OUT / 'merge-checkpoints'
        checkpoints.mkdir(exist_ok=True)
        successes = {1: second[:1], 2: second[1:2], 4: second[7:]}
        failed = set()
        current = first
        original_cap = self.max_tokens
        self.max_tokens = CAP
        try:
            for level in range(2, 7):
                groups = [current] if level == 6 else chunk_list(current, self.merge_batch_size)
                following = []
                for idx, group in enumerate(groups, 1):
                    key = hashlib.sha256(json.dumps([asdict(p) for p in group], sort_keys=True).encode()).hexdigest()
                    file = checkpoints / (key + '.json')
                    if level == 2 and idx in successes:
                        result = successes[idx]
                        record('reuse-original', level=level, batch=idx)
                    elif file.exists():
                        result = [load_patch(x) for x in json.loads(file.read_text())]
                        record('reuse-recovery', level=level, batch=idx)
                    elif key in failed:
                        result = []
                        record('same-failed-input', level=level, batch=idx)
                    else:
                        record('merge-start', level=level, batch=idx, inputs=len(group), input_hash=key)
                        result = self._run_single_merge(state, group, level, idx)
                        if result:
                            pending = file.with_suffix('.tmp')
                            pending.write_text(json.dumps([asdict(p) for p in result]))
                            pending.replace(file)
                        else:
                            failed.add(key)
                        record('merge-end', level=level, batch=idx, outputs=len(result))
                    if level == 6:
                        final = self._coalesce_patches(result)
                        if final is None:
                            raise RuntimeError(f'Final merge failed at {CAP} tokens; see usage and parse-failures')
                        return final
                    following.extend(result or group)
                if len(following) == 1:
                    return following[0]
                current = following
        finally:
            self.max_tokens = original_cap

original_send = OpenAIClient._send_request_with_retry
def measured_send(self, messages, config):
    response = original_send(self, messages, config)
    choice = response.choices[0]
    record('model-response', finish=choice.finish_reason, requested_cap=config.get('max_tokens'),
           usage=response.usage.model_dump() if response.usage else None,
           visible_chars=len(choice.message.content or ''))
    return response

def main():
    if (OUT / 'completed.json').exists():
        return
    models = json.load(urlopen('http://127.0.0.1:8001/v1/models', timeout=10))['data']
    assert models[0]['max_model_len'] == CONTEXT
    options = json.loads((OUT.parent / 'learner.json').read_text())['merge']['model']['options']
    run = OUT / datetime.now().strftime('attempt-%Y%m%d-%H%M%S')
    run.mkdir()
    working = run / 'working-skill'
    originals = list(OLD.glob('working-skill_backup_*'))
    assert len(originals) == 1
    shutil.copytree(originals[0], working)
    record('resume', context=CONTEXT, merge_output=CAP, request_timeout=REQUEST_TIMEOUT,
           original=str(OLD), artifacts=str(run))
    generation = json.loads((OLD/'generation.json').read_text())
    assert generation['extra_body']['chat_template_kwargs']['enable_thinking'] is True
    generation['timeout'] = REQUEST_TIMEOUT
    generation_path = run/'generation.json'
    generation_path.write_text(json.dumps(generation, indent=2) + '\n')
    OpenAIClient._send_request_with_retry = measured_send
    cli.ParallelSkillEvolver = Recovery
    sys.argv = ['resume', '--input-json', str(OUT.parent/'failure-records.json'), '--input-mode','records',
                '--skill-dir',str(working),'--model',options['model'],'--base-url',options['base_url'],
                '--seed',str(options['seed']),'--temperature',str(options['temperature']),
                '--max-tokens',str(CAP),'--batch-size','1','--merge-batch-size','5',
                '--max-workers','1','--prompt','generic','--patch-pipeline','json',
                '--cache-path',str(OUT/'response-cache-64k'),'--generation-config',str(generation_path),
                '--save-intermediates','--intermediates-dir',str(run/'intermediates'),
                '--parse-failure-dir',str(run/'parse-failures'),'--changelog',str(run/'changelog.md'),
                '--patch-file',str(run/'skill.patch'),'--output-dir',str(run/'evolved-skill')]
    cli.main()
    assert (run/'skill.patch').stat().st_size
    validator = OUT.parent.parent/'skills/skill-creator/scripts/quick_validate.py'
    subprocess.run([sys.executable,str(validator),str(run/'evolved-skill')],check=True)
    (OUT/'completed.json').write_text(json.dumps({'status':'merged-and-validated','artifacts':str(run)}))
    record('complete', artifacts=str(run))

if __name__ == '__main__':
    lock = (OUT/'resume.lock').open('a')
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    try:
        main()
    except BaseException as error:
        record('stopped', error=str(error))
        raise
