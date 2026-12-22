"""Wait for the matched MCRDR run, then run serial Trace2Skill on its harness."""
import asyncio
from datetime import datetime
import fcntl
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time
from urllib.request import urlopen

from skill_agent.experiments import code_revision, dependency_versions, skill_file_hashes, skill_files
from skill_agent.models import _hand_over
from skill_agent.runtime import strip_front_matter
from skill_agent.storage import read_json, write_json
from trace_learner.incremental import IncrementalLearner
from trace_learner.pipeline import load_learner_config
from trace_learner.verifier import verifier_prompt

OUT = Path(__file__).resolve().parent
EXPERIMENT = OUT.parent
MCRDR = EXPERIMENT / 'mcrdr-worker-thinking-off'
REPO = Path.cwd()
UPSTREAM = REPO.parent / 'Trace2Skill'
BASE = UPSTREAM / 'spreadsheet_agent/skills/xlsx'
VALIDATOR = EXPERIMENT / 'skills/skill-creator/scripts/quick_validate.py'
INPUT = OUT / 'failure-records.json'
PROTOCOL = OUT / 'protocol.json'


def require(ok, description):
    if not ok:
        raise RuntimeError(description)


def save(path, value):
    path = Path(path)
    pending = path.with_suffix(path.suffix + '.tmp')
    write_json(pending, value)
    pending.replace(path)


def hash_file(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def git_upstream(*args):
    return subprocess.check_output(['git', '-C', str(UPSTREAM), *args], text=True).strip()


def source_hashes():
    files = [p for name in ('skill_agent', 'trace_learner', 'rdr_engine', 'rdr_service')
             for p in (REPO / 'src' / name).rglob('*') if p.suffix in ('.py', '.md') and p.is_file()]
    return {str(p.relative_to(REPO)): hash_file(p) for p in sorted(files)}


def model_inventory():
    models = {}
    for port in (8000, 8001):
        with urlopen(f'http://127.0.0.1:{port}/v1/models', timeout=5) as response:
            model, = json.load(response)['data']
        models[str(port)] = {k: model[k] for k in ('id', 'root', 'max_model_len')}
    return models


def phase(name):
    stamp = datetime.now().astimezone().isoformat(timespec='seconds')
    print(f'{stamp} {name}', flush=True)
    (OUT / 'phase').write_text(name + '\n')


def worker_signature(config):
    limits = {k:v for k,v in config['run'].items() if k not in ('output_dir', 'task_ids')}
    return {'model': config['model'], 'benchmark':config['benchmark'],
            'skill_files':config['skill']['files'], 'run':limits}


def audit(learner, *, complete):
    original = load_learner_config(MCRDR / 'learner.json')
    state = read_json(MCRDR / 'learning/state.json')
    require(learner.config['verifier'] == original['verifier'] and
            learner.config['judge'] == original['judge'] and learner.config['hooks'] == original['hooks'],
            'Inspector, feature judge, or scoring hooks changed')
    require(learner.config['batch_size'] == original['batch_size'] == 1 and
            learner.run_config['run']['concurrency'] == 1 and
            learner.config['verifier']['concurrency'] == 1, 'Learning is not serial')
    require(learner.base_tree == original['base_tree'] == 'root_only' and
            not original['validation']['enabled'] and not original['validation']['check_prior_successes'],
            'Base tree or candidate validation changed')
    require(learner.config['verifier']['max_calls'] == 30 and
            learner.config['verifier']['timeout_seconds'] == 1800, 'Inspector limits changed')
    require(learner.run_config['run']['max_calls'] == 100 and
            learner.run_config['run']['timeout_seconds'] == 1800 and
            learner.run_config['model']['options']['chat_template_kwargs'] == {'enable_thinking':False},
            'Worker settings changed')
    ids = [t['id'] for t in learner.tasks]
    split = read_json(EXPERIMENT / 'split.json')
    require(ids == state['task_order'] == split['learning'] and len(ids) == 200 and
            not set(ids).intersection(split['heldout']), 'Task order or learning/evaluation split changed')
    expected = {
        'code_revision':code_revision(), 'benchmark_fingerprint':learner.adapter.snapshot_fingerprint,
        'system_prompt':learner.adapter.system_prompt, 'dependency_versions':dependency_versions(),
        'skill_files':skill_file_hashes(skill_files(learner.run_config['skill'])),
        'skill_loading':'initial', 'runtime_provenance':asyncio.run(learner.adapter.prepare_runtime()),
    }
    limit = len(ids) if complete else 1
    for index, task in enumerate(learner.tasks[:limit]):
        root = MCRDR / 'learning/rounds' / f'r{index:03d}/run'
        manifest = read_json(root / 'manifest.json')
        for key, value in expected.items():
            require(manifest[key] == value, f'Round {index + 1}: MCRDR {key} differs')
        require(manifest['tasks'] == [task], f'Round {index + 1}: MCRDR task prompt differs')
        require(worker_signature(manifest['config']) == worker_signature(learner.run_config),
                f'Round {index + 1}: MCRDR worker or limits differ')
    require(strip_front_matter((BASE/'SKILL.md').read_text()).strip() ==
            Path(learner.run_config['skill']['full_markdown']).read_text().strip(),
            'Trace2Skill patch source and MCRDR worker base skill differ')
    require(not git_upstream('status', '--porcelain', '--untracked-files=no'), 'Upstream checkout has tracked edits')
    return {
        'mcrdr_learner_sha256':hash_file(MCRDR/'learner.json'),
        'mcrdr_worker_sha256':hash_file(MCRDR/'worker.json'),
        'matched_learner_sha256':hash_file(OUT/'learner.json'),
        'matched_worker_sha256':hash_file(OUT/'worker.json'),
        'runner_sha256':hash_file(__file__),
        'worker':worker_signature(learner.run_config),
        'inspector':learner.config['verifier'],
        'judge':learner.config['judge'],
        'inspector_prompt_sha256':sha256(verifier_prompt(learner.hooks.benchmark).encode()).hexdigest(),
        'base_skill_sha256':hash_file(BASE/'SKILL.md'), 'base_recalc_sha256':hash_file(BASE/'recalc.py'),
        'validator_sha256':hash_file(VALIDATOR), 'models':model_inventory(),
        'harness_sha256':source_hashes(), 'trace2skill_revision':git_upstream('rev-parse','HEAD'),
        'benchmark_fingerprint':learner.adapter.snapshot_fingerprint, 'task_ids':ids,
        'runtime_provenance':expected['runtime_provenance'],
        'patch_worker_count':1, 'patch_batch_size':1, 'patch_merge_batch_size':5,
        'patch_model':learner.config['merge']['model'],
        'method_differences':[
            'The same worker receives the frozen original skill here. MCRDR can render learned rules.',
            'The same inspector prompt and tools receive the actual worker trace, passing examples and tree state.',
            'MCRDR updates nodes and cornerstones, judges conditions, and can retry a rejected insertion. '
            'This run converts eligible diagnoses into Trace2Skill failure records and drafts and merges patches serially.',
            'This is Trace2Skill patch evolution with the shared inspector. The native Trace2Skill analyzer is excluded.',
            'Upstream JSON merge retries and fallback apply to Trace2Skill. Merge success or fallback is recorded.',
        ],
    }


class FrozenLearning(IncrementalLearner):
    """Use the same scored worker/inspector round with the base version fixed at v0."""

    async def _round(self, index, state):
        tasks = self.batches[index]
        directory = self.round_dir(index)
        directory.mkdir(parents=True, exist_ok=True)
        (directory/'run/.running').unlink(missing_ok=True)  # IncrementalLearner holds the job lock.
        print(f'Round {index+1}/{len(self.batches)}: {tasks[0]["id"]} on frozen base', flush=True)
        records, passed = await self._run_worker(directory, tasks, 0)
        traces = self._passing_traces(index, 0, records, passed)
        outcomes = await self._diagnose(directory, records, passed, 0, traces)
        rounds = self.rounds()
        rounds[str(index)] = {'round':index, 'tasks':[task['id'] for task in tasks],
                              'version_before':0, 'version_after':0, 'passed':passed,
                              'diagnosed':len(outcomes), 'eligible':sum(o['eligible'] for o in outcomes),
                              'accepted':[]}
        save(self.root/'rounds.json', rounds)
        state = {**state, 'round':index + 1}
        save(self.root/'state.json', state)
        return state


def failure_records(learner):
    records = []
    for index in range(len(learner.tasks)):
        for path in sorted((learner.round_dir(index)/'diagnoses').glob('*.json')):
            verdict = read_json(path)
            if not verdict['eligible']:
                continue
            diagnosis = verdict['diagnosis']
            proposal = diagnosis['proposal']
            definitions = [entry['new_feature']['description'] for entry in proposal['conditions']
                           if 'new_feature' in entry]
            guidance = proposal['guidance_text'] or proposal['rationale']
            if definitions:
                guidance = 'Applies when: ' + ' AND '.join(definitions) + '\n' + guidance
            records.append({'instance_id':verdict['task_id'], 'source_file':str(path.relative_to(OUT)),
                            'items':[{'type':'failure_cause','title':'Cause of the failure',
                                      'content':diagnosis['root_cause']},
                                     {'type':'failure_memory','title':'Reusable workbook guidance',
                                      'content':guidance,
                                      'relation_to_skill':proposal['rationale']}]})
    return records


def evolve(learner, records):
    result = OUT/'patch-result.json'
    if result.is_file():
        print('Patch stage is already saved', flush=True)
        return
    save(INPUT, records)
    if not records:
        save(result, {'status':'no-eligible-diagnoses','drafts':0})
        return
    phase('trace2skill-serial-patch-evolution')
    attempt = OUT / datetime.now().strftime('patch-%Y%m%d-%H%M%S')
    attempt.mkdir()
    working = attempt/'working-skill'
    shutil.copytree(BASE, working)
    patch = attempt/'skill.patch'
    evolved = attempt/'evolved-skill'
    options = learner.config['merge']['model']['options']
    extra = {k:options[k] for k in ('top_k','min_p','repetition_penalty') if k in options}
    extra['chat_template_kwargs'] = {'enable_thinking':True}
    gen = attempt/'generation.json'
    save(gen, {'top_p':options['top_p'], 'timeout':1800, 'extra_body':extra})
    env = dict(os.environ, PYTHONPATH=f'{UPSTREAM}:{UPSTREAM/"src"}',
               OPENAI_API_KEY='EMPTY', PYTHONUNBUFFERED='1')
    _hand_over('http://127.0.0.1:8001',['http://127.0.0.1:8000'])
    with (attempt/'evolution.log').open('w') as stream:
        subprocess.run([sys.executable, '-m', 'skill_evolver.run_parallel_skill_evolution',
                        '--input-json',str(INPUT),'--input-mode','records','--skill-dir',str(working),
                        '--model',options['model'],'--base-url',options['base_url'],'--seed',str(options['seed']),
                        '--temperature',str(options['temperature']),'--max-tokens',str(options['max_tokens']),
                        '--batch-size','1','--merge-batch-size','5','--max-workers','1','--prompt','generic',
                        '--patch-pipeline','json','--generation-config',str(gen),'--save-intermediates',
                        '--intermediates-dir',str(attempt/'intermediates'),
                        '--parse-failure-dir',str(attempt/'parse-failures'),'--changelog',str(attempt/'changelog.md'),
                        '--patch-file',str(patch),'--output-dir',str(evolved)],
                       cwd=OUT, env=env, stdout=stream, stderr=subprocess.STDOUT, check=True)
    fallback = 'forced merge failed, returning first patch' in (attempt/'evolution.log').read_text()
    if patch.is_file() and patch.stat().st_size:
        subprocess.run([sys.executable,str(VALIDATOR),str(evolved)], check=True)
        status = 'fallback-patch' if fallback else 'merged-patch'
    else:
        status = 'no-patch-produced'
    save(result, {'status':status,'eligible_diagnoses':len(records),'artifacts':str(attempt)})


def wait_for_mcrdr():
    phase('waiting-for-mcrdr')
    while True:
        state = read_json(MCRDR/'learning/state.json')
        stage = (EXPERIMENT/'phase').read_text().strip()
        if state['round'] == len(state['task_order']) == 200 and stage == 'learning-complete':
            return
        if stage.endswith('-failed'):
            raise RuntimeError(f'MCRDR ended in phase {stage}')
        time.sleep(30)


def main():
    learner = FrozenLearning(load_learner_config(OUT/'learner.json'))
    if sys.argv[1:] == ['--preflight']:
        save(PROTOCOL, audit(learner, complete=False))
        print('Protocol saved. First MCRDR manifest and all 200 task IDs match.')
        return
    with (OUT/'queue.lock').open('w') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        wait_for_mcrdr()
        require(audit(learner, complete=True) == read_json(PROTOCOL), 'Setup changed since preflight')
        phase('trace2skill-serial-worker-and-inspector')
        asyncio.run(learner.learn())
        evolve(learner, failure_records(learner))
        phase('trace2skill-matched-learning-complete')


if __name__ == '__main__':
    try:
        main()
    except Exception:
        if sys.argv[1:] != ['--preflight']:
            phase('trace2skill-matched-failed')
        raise
