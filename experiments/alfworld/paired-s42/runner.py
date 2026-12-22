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


from copy import deepcopy
from alfbench import J,Adapter,Hooks
from skill_agent.experiments import run_experiment,load_run,make_resolvers,load_config,source_fingerprint
from skill_agent.contracts import ResolveSkillRequest
from skill_agent.runtime import preloaded_skill_section
from trace_learner.incremental import RESOLVER,RDRBackend
from trace_learner.records import Interrupted,was_interrupted
OUT=J/'trace2skill'
REPO=Path.cwd()
UPSTREAM=REPO.parent/'Trace2Skill'
OLD=REPO/'experiments/spreadsheetbench/learning-s42'
BASE=J/'base'
VALIDATOR=OLD/'skills/skill-creator/scripts/quick_validate.py'
INPUT=OUT/'failure-records.json'
SRC=REPO/'skills/alfworld'
ARM=['mcrdr','trace2skill','base']
def phase(name):
    (J/'phase').write_text(name)
    with (J/'timing.jsonl').open('a') as h:
        h.write(json.dumps({'phase':name,'epoch':time.time(),'local':datetime.now().isoformat()})+'\n')
    print(datetime.now().isoformat(),name,flush=True)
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
                                     {'type':'failure_memory','title':'Reusable ALFWorld guidance',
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
    save(gen, {'top_p':options['top_p'], 'timeout':4500, 'extra_body':extra})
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



def setup():
    table=read_json(J/'games.json')
    train=[r['id'] for r in table.values() if r['split']=='train']
    test=[r['id'] for r in table.values() if r['split']=='test']
    assert len(train)==39 and len(test)==134 and not set(train)&set(test)
    assert all(table[k]['demo_success'] for k in train)
    BASE.mkdir(exist_ok=True)
    (BASE/'SKILL.md').write_text('---\nname: alfworld\ndescription: Complete household tasks in ALFWorld text games.\n---\n\n'+(SRC/'initial.md').read_text().replace('\n---\n\n','\n'))
    subprocess.run([sys.executable,str(VALIDATOR),str(BASE)],check=True)
    conf=read_json(OLD/'trace2skill-matched/learner.json')
    w=read_json(OLD/'trace2skill-matched/worker.json')
    w['model']['options'].update(max_tokens=512,chat_template_kwargs={'enable_thinking':False})
    w['benchmark']={'factory':'alfbench:Adapter','options':{}}
    w['skill']={'id':'alfworld','full_markdown':str(SRC/'initial.md'),'receipt':str(J/'root-receipt.json')}
    w['run'].update(split='dev',task_ids=train,max_calls=50,timeout_seconds=1800,output_dir=str(J/'worker'))
    assert w['run']['concurrency']==w['run']['replicates']==1 and w['run']['skill_loading']=='initial'
    save(J/'worker.json',w)
    w['run'].update(split='test',task_ids=test,output_dir=str(J/'heldout'))
    save(J/'heldout.json',w)
    conf.update(skill_dir=str(SRC),run_config=str(J/'worker.json'),hooks={'factory':'alfbench:Hooks'})
    conf['verifier']['model']['options'].update(chat_template_kwargs={'enable_thinking':True})
    conf['judge']['model']['options'].update(max_tokens=8192)
    conf['validation']['judge_model']=deepcopy(conf['judge']['model'])
    conf['merge']['model']['options'].update(max_tokens=64000,timeout=4500,chat_template_kwargs={'enable_thinking':True})
    assert not conf['validation']['enabled'] and not conf['validation']['check_prior_successes']
    assert conf['base_tree']=='root_only' and conf['batch_size']==1
    for name in ARM[:2]:
        conf.update(output_dir=str(J/name/'learning'),name='alfworld-'+name)
        save(J/name/'learner.json',conf)
    save(J/'protocol.json',{'seed':42,'models':model_inventory(),'upstream':subprocess.check_output(
          ['git','-C',str(UPSTREAM),'rev-parse','HEAD'],text=True).strip(),'sha256':{str(p):hash_file(p)
          for p in [J/'games.json',J/'worker.json',J/'heldout.json',J/'alfbench.py',J/'runner.py',
                    SRC/'initial.md',BASE/'SKILL.md',VALIDATOR,*[J/n/'learner.json' for n in ARM[:2]]]},
          'source':source_hashes(),'split_mapping':{'dev':'train','test':'valid_unseen','reserved':'valid_seen'},
          'stages':['mcrdr-online','trace2skill-frozen','trace2skill-draft-and-merge','heldout-mcrdr','heldout-trace2skill','heldout-base']})

def learners():
    a,b=[load_learner_config(J/n/'learner.json') for n in ARM[:2]]
    ignore=('name','output_dir')
    assert {k:v for k,v in a.items() if k not in ignore}=={k:v for k,v in b.items() if k not in ignore}
    return IncrementalLearner(a),FrozenLearning(b)

def queued(learner,name,v=0,evolved=None):
    cfg=load_config(J/'heldout.json')
    out=J/('preflight' if name.startswith('check-') else 'heldout')/name
    cfg['run']['output_dir']=str(out)
    skill=cfg['skill']
    if evolved:
        text=evolved.read_text()
        art=source_fingerprint(text)
        receipt=dict(artifact_id=art,source_fingerprint=art,resolver_revision='static-v1',skill_id='alfworld')
        skill['full_markdown']=str(evolved)
        skill['resolver']={'factory':'skill_agent.resolvers:static_skill_from_files','options':{
            'skill_id':'alfworld','receipt':str(out/'receipt.json'),'markdown_path':str(evolved)}}
    else:
        receipt=RDRBackend(learner.validation['store']).prepare(learner.version_dir(v))
        skill['resolver']={'factory':RESOLVER,'options':{'base_url':learner.validation['service_url'],
            'judge_model':learner.validation['judge_model']}}
    skill['receipt']=str(out/'receipt.json')
    save(out/'receipt.json',receipt)
    save(out/'config.json',cfg)
    return cfg

async def preflight():
    setup()
    a,b=learners()
    for learner in (a,b):
        learner.root.mkdir(exist_ok=True,parents=True)
        learner.initialize()
    assert a.tasks==b.tasks and len(a.tasks)==39
    assert a.run_config==b.run_config
    cfg=queued(a,'base')
    root,res=make_resolvers(cfg)
    save(J/'root-receipt.json',root)
    expected=preloaded_skill_section((BASE/'SKILL.md').read_text(),[])
    for config in [cfg,queued(b,'check-root'),queued(b,'check-static',evolved=BASE/'SKILL.md')]:
        rec,rs=make_resolvers(config)
        view=await rs['reduced'].resolve(ResolveSkillRequest('alfworld',a.tasks[0]['task'],{},rec['artifact_id']))
        actual=preloaded_skill_section(view.markdown,[])
        if actual!=expected:
            (J/'expected.txt').write_text(expected)
            (J/'actual.txt').write_text(actual)
            raise RuntimeError('Root differs from base skill')
        assert view.resolver_revision==rec['resolver_revision']
    hk=Hooks(a.adapter)
    assert (await hk.rescore(a.tasks[0],hk.ground_truth(a.tasks[0])))['passed']
    print('PASS: identical starting text, tasks, inspector, worker, simulator scoring, resolver and models',model_inventory())

async def evaluate(a,b):
    patch=read_json(OUT/'patch-result.json')
    if patch['status']=='fallback-patch': raise RuntimeError('Incomplete merge, review before evaluation')
    evolved=Path(patch['artifacts'])/'evolved-skill/SKILL.md' if patch['status']=='merged-patch' else BASE/'SKILL.md'
    if any(p!=evolved for p in evolved.parent.rglob('*.md')): raise RuntimeError('Extra skill files require review')
    configs=[queued(a,'mcrdr',a.state()['current_version']),queued(b,'trace2skill',evolved=evolved),queued(b,'base')]
    def match(c):
        return [c['model'],c['benchmark'],{k:v for k,v in c['run'].items() if k!='output_dir'}]
    assert all(match(c)==match(configs[0]) for c in configs)
    totals={'trace2skill_patch':patch,'results':{}}
    for name,cfg in zip(ARM,configs):
        phase('heldout-'+name)
        out=Path(cfg['run']['output_dir'])
        await run_experiment(cfg,resume=(out/'manifest.json').exists())
        manifest,records=load_run(out)
        assert len(records)==134
        scored=Adapter().score(records,out/'scores')
        errors=[r['task_id'] for r in records if r['status']!='completed']
        totals['results'][name]=dict(**scored['summaries'][0],incomplete=errors)
        save(J/'summary.json',totals)
        print(name,totals['results'][name])
    phase('complete')

async def main():
    if sys.argv[1:] == ['prepare']:
        await preflight()
        return
    saved=read_json(J/'protocol.json')
    assert all(hash_file(p)==sha for p,sha in saved['sha256'].items()) and source_hashes()==saved['source']
    print('Serial plan',saved['stages'])
    a,b=learners()
    for name,learner in zip(ARM[:2],(a,b)):
        phase('learn-'+name)
        for attempt in range(3):
            try:
                await learner.learn()
                break
            except Interrupted as e:
                if attempt>=2: raise
                print('Interrupted, resuming from checkpoint',e,flush=True)
                await asyncio.sleep(15)
        assert learner.state()['round']==39
        print('training wins',sum(sum(item['passed'].values()) for item in learner.rounds().values()))
        phase('completed-worker-and-inspection-'+name)
    evolve(b,failure_records(b))
    phase('learning-complete')
    await evaluate(a,b)

if __name__=='__main__':
    with (J/'run.lock').open('w') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        try: asyncio.run(main())
        except BaseException:
            if 'prepare' not in sys.argv: phase('stopped-error')
            raise
