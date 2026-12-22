import asyncio
import copy
import hashlib
import json
import shutil
from pathlib import Path
from urllib.request import urlopen

from rdr_service.backend import RDRBackend
from skill_agent.contracts import ResolveSkillRequest, fingerprint, source_fingerprint
from skill_agent.experiments import factory, load_config, make_resolvers, select_tasks, skill_file_hashes, skill_files
from skill_agent.runtime import strip_front_matter
from skill_agent.storage import read_json, write_json


OUT = Path(__file__).resolve().parent
LEARNING = OUT.parent / 'learning-s42'
MATCHED = LEARNING / 'trace2skill-matched'
MCRDR = LEARNING / 'mcrdr-worker-thinking-off'
ARMS = ('base', 'trace2skill', 'mcrdr')

async def main():
    split = read_json(LEARNING / 'split.json')
    holdout = split['heldout']
    learning = split['learning']
    assert len(set(holdout)) == len(holdout) == 200
    assert len(set(learning)) == len(learning) == 200 and not set(holdout) & set(learning)
    mcrdr_state = read_json(MCRDR / 'learning/state.json')
    trace_state = read_json(MATCHED / 'learning/state.json')
    for state in (mcrdr_state, trace_state):
        assert state['round'] == 200 and state['task_order'] == learning
    recovery = read_json(MATCHED / 'recovery-16k-114688/completed.json')
    assert recovery['status'] == 'merged-and-validated'
    base_run = Path(read_json(MATCHED / 'patch-result.json')['artifacts'])
    bases = list(base_run.glob('working-skill_backup_*'))
    assert len(bases) == 1
    original = bases[0]
    evolved = Path(recovery['artifacts']) / 'evolved-skill'
    config = load_config(MATCHED / 'worker.json')
    skill_id = config['skill']['id']
    tree_version = mcrdr_state['current_version']
    learned = MCRDR / 'learning/versions' / f'v{tree_version}' / skill_id
    learned_tree = read_json(learned / 'compiled/tree.json')
    assert tree_version == 157 and len(learned_tree['nodes']) == 76
    assert strip_front_matter((original / 'SKILL.md').read_text()).strip() == strip_front_matter((learned / 'initial.md').read_text()).strip()
    recalc = Path(config['benchmark']['options']['recalc_path'])
    assert recalc.read_bytes() == (original/'recalc.py').read_bytes() == (evolved/'recalc.py').read_bytes()

    matched = read_json(MATCHED / 'protocol.json')
    adapter = factory(config['benchmark'])
    assert adapter.snapshot_fingerprint == matched['benchmark_fingerprint']
    assert [task['id'] for task in adapter.tasks('heldout')] == holdout
    runtime = await adapter.prepare_runtime()
    assert runtime['libreoffice'] and runtime['stable_shell_metadata']
    worker = json.load(urlopen('http://127.0.0.1:8000/v1/models', timeout=5))['data'][0]
    worker_pin = {key: worker[key] for key in ('id','root','max_model_len')}
    assert worker_pin == matched['models']['8000']
    assert config['model']['options']['seed'] == 42
    assert config['model']['options']['chat_template_kwargs']['enable_thinking'] is False
    config['run'].update(split='heldout', task_ids=holdout, limit=None, conditions=['reduced'])
    assert config['run']['replicates'] == config['run']['concurrency'] == 1
    assert config['run']['skill_loading'] == 'initial'
    assert config['run']['max_calls'] == 100 and config['run']['timeout_seconds'] == 1800

    config['run']['timeout_seconds'] = None
    (OUT/'configs').mkdir(exist_ok=True)
    (OUT/'skills').mkdir(exist_ok=True)
    (OUT/'receipts').mkdir(exist_ok=True)
    protocol = {
        'arm_order': ARMS, 'heldout': holdout, 'learning_overlap': [], 'worker_endpoint': worker_pin,
        'shared_config': {k: v for k, v in config.items() if k not in ('skill','run')} |
                         {'run': {k: v for k, v in config['run'].items() if k != 'output_dir'}},
        'benchmark_fingerprint': adapter.snapshot_fingerprint,
        'runtime_provenance': runtime, 'system_prompt': adapter.system_prompt,
        'arms': {},
    }
    learner = read_json(MCRDR / 'learner.json')
    for arm, origin in zip(ARMS, (original, evolved, learned)):
        arm_config = copy.deepcopy(config)
        skill_dir = OUT / 'skills' / arm
        skill_dir.mkdir(exist_ok=True)
        receipt_path = OUT / 'receipts' / f'{arm}.json'
        files = {'recalc.py': str(recalc)}
        if arm == 'mcrdr':
            tree_copy = skill_dir / skill_id
            shutil.copytree(origin, tree_copy, dirs_exist_ok=True)
            markdown = tree_copy / 'initial.md'
            receipt = RDRBackend(learner['validation']['store']).prepare(tree_copy)
            resolver = {'factory': 'skill_agent.learned_features:LearnedFeatureResolver',
                        'options': {'base_url': learner['validation']['service_url'],
                                    'judge_model': learner['validation']['judge_model']}}
        else:
            markdown = skill_dir/'SKILL.md'
            shutil.copy2(origin/'SKILL.md', markdown)
            if (origin/'references').is_dir():
                shutil.copytree(origin/'references', skill_dir/'references', dirs_exist_ok=True)
                files['references'] = str(skill_dir/'references')
            receipt = {'source_fingerprint': source_fingerprint(markdown.read_bytes().decode('utf-8')),
                       'resolver_revision': 'static-v1'}
            receipt['artifact_id'] = fingerprint({**receipt, 'files': skill_file_hashes(skill_files({'files': files}))})
            resolver = {'factory': 'skill_agent.resolvers:static_skill_from_files',
                        'options': {'skill_id': skill_id, 'receipt': str(receipt_path), 'markdown_path': str(markdown)}}
        write_json(receipt_path, receipt)
        arm_config['skill'] = {'id': skill_id, 'full_markdown': str(markdown), 'files': files,
                               'receipt': str(receipt_path), 'resolver': resolver}
        arm_config['run']['output_dir'] = str(OUT / arm)
        path = OUT/'configs'/f'{arm}.json'
        write_json(path, arm_config)
        checked = read_json(path)
        assert checked['model'] == config['model'] and checked['benchmark'] == config['benchmark']
        assert {k:v for k,v in checked['run'].items() if k!='output_dir'} == protocol['shared_config']['run']
        tasks = select_tasks(adapter, checked['run'])
        assert [task['id'] for task in tasks] == holdout
        _, resolvers = make_resolvers(checked)
        resolver_object = resolvers['reduced']
        resolve = getattr(resolver_object, 'preflight', resolver_object.resolve)
        resolved = await resolve(ResolveSkillRequest(skill_id, tasks[0]['task'], {}, receipt['artifact_id']))
        assert resolved.source_fingerprint == receipt['source_fingerprint']
        assert resolved.resolver_revision == receipt['resolver_revision']
        if arm == 'mcrdr':
            assert len(resolved.metadata['learned_features']) == 71
        protocol['arms'][arm] = {'source': str(origin), 'receipt': receipt, 'resolver': resolver,
                                 'files': skill_file_hashes(skill_files(checked['skill'])),
                                 'config_sha256': hashlib.sha256(path.read_bytes()).hexdigest()}
    write_json(OUT/'protocol.json', protocol)
    print('Verified 200 disjoint held-out sheets, worker checkpoint, all three skill snapshots, and identical eval run settings.')

if __name__ == '__main__':
    asyncio.run(main())
