"""ALFWorld training-only Llama diagnostics. No tree edits, skill evolution or evaluation."""
import asyncio, csv, json, random, hashlib, time, fcntl, sys, os
from collections import Counter
from dataclasses import asdict
from pathlib import Path
from copy import deepcopy
from urllib.request import urlopen

P=Path(__file__).resolve().parent
L=P.parent/'llama-144-180-jev-s42'
sys.path.insert(0,str(L))
from alfbench import Adapter,Episode,Hooks
from skill_agent.models import SwitchingClient
from skill_agent.runtime import run_episode,NoSkillPolicy
from skill_agent.experiments import factory
from skill_agent.learned_features import make_feature_judge
from trace_learner.verifier import verifier_prompt,verify_episode
from trace_learner.proposals import Diagnosis
from trace_learner.incremental import IncrementalLearner,SkillWorkspace
from trace_learner.pipeline import load_learner_config
from trace_learner.records import episode_key,was_interrupted

def load(p): return json.loads(p.read_text())
def save(p,obj):
    p.parent.mkdir(exist_ok=True,parents=True)
    tmp=p.with_suffix('.pending')
    tmp.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
    tmp.replace(p)
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def phase(label):
    print(time.strftime('%FT%T'),label,flush=True)
    (P/'phase').write_text(label)
    with (P/'timing.jsonl').open('a') as out: print(json.dumps([time.time(),label]),file=out)
def rnd(t): return L/'mcrdr/learning/rounds'/('r%03d'%int(t.split(':')[1]))
def file(t):
    f,=(rnd(t)/'run/episodes').glob('*.json')
    return f
def first(r):return next(e for e in r['events'] if e['type']=='model_request')
def original(t):
    x=load(file(t))
    assert x['status']=='completed' and x['task_id']==t and t.startswith('train:')
    return x
def olddiag(t):
    f,=[p for p in (rnd(t)/'diagnoses').glob('*.json') if '.retry.' not in p.name]
    return load(f)
def options():
    w=load(L/'worker.json')['model']['options']
    v=load(L/'mcrdr/learner.json')['verifier']['model']['options']
    b=dict(w,temperature=.2,top_p=.9,presence_penalty=0.)
    d=dict(b,**{k:v[k] for k in ('model','base_url','peers')})
    return dict(A=w,B=b,C=b,D=d,inspector=dict(v,temperature=.2,top_p=.9,presence_penalty=0.))
def plan():
    rng=random.Random(42)
    a=Adapter()
    train=[t['id'] for t in a.tasks('dev')]
    assert len(train)==144 and all(t.startswith('train:') for t in train)
    family=lambda t:a.entries[t]['task_type']
    families=sorted(set(map(family,train)))
    ids=sorted(t for k in families for t in rng.sample([t for t in train if family(t)==k],3))
    assert len(set(ids))==18
    bad=[t for t in ids if not original(t)['prediction']['won']]
    inspect=[rng.choice([t for t in bad if family(t)==k]) for k in families if any(family(t)==k for t in bad)]
    inspect=sorted(inspect+rng.sample([t for t in bad if t not in inspect],10-len(inspect)))
    assert len(set(inspect))==10
    for t in ids:
        assert sha(L/'data'/a.entries[t]['gamefile'])==a.entries[t]['sha256']
        assert first(original(t))['messages'][0]['content']==first(original(ids[0]))['messages'][0]['content']
    judge=load(L/'mcrdr/learner.json')['judge']['model']
    assert judge['options']['model']=='jev-1.14.0'
    prm=verifier_prompt(Hooks.benchmark)
    assert prm==(Path('src/trace_learner/prompts/alfworld.md')).read_text()
    assert all(k not in prm.lower() for k in ['pdf','varex','spreadsheet','form field'])
    return dict(worker_ids=ids,inspector_ids=inspect,task_types={t:family(t) for t in ids},seed=42,
          limits=dict(actions=50,inspection_calls=30,seconds=1800),models=options(),judge=judge,
          choice_arms=['C','D'],baseline='saved Llama MCRDR worker, no accepted rules',
          inspection_source='saved original failures, original version and earlier passing examples',
          traces={t:sha(file(t)) for t in ids},source={p.name:sha(p) for p in [Path(__file__),L/'alfbench.py',L/'games.json',L/'weights.json',L/'split.json',L/'llama.jinja',Path('src/trace_learner/prompts/alfworld.md'),Path('src/trace_learner/verifier.py'),Path('src/skill_agent/runtime.py'),Path('src/skill_agent/models.py')]})

class Choice(SwitchingClient):
    async def _post(self,payload):
        choices=['<action>'+x+'</action>' for x in sorted(self.session.st.admissible_commands)]
        assert choices
        return await super()._post(dict(payload,structured_outputs={'choice':choices}))

def expand(schema):
    defs=schema.pop('$defs',{})
    def visit(d):
        if isinstance(d,list): return [visit(x) for x in d]
        if not isinstance(d,dict):return d
        if '$ref' in d:return visit(defs[d['$ref'].split('/')[-1]])
        return {k:visit(v) for k,v in d.items() if k not in ('default','title','description')}
    return visit(schema)
class Inspector(SwitchingClient):
    async def complete(self,messages,tools,**kwargs):
        tools=deepcopy(tools)
        for tool in tools:
            f=tool['function']
            if f['name']=='submit_diagnosis':
                f['parameters']['properties']['diagnosis']=expand(Diagnosis.model_json_schema())
                f['description']='Submit a complete diagnosis object with the supported attribution and evidence.'
            if f['name']=='rescore':
                f['parameters']['properties']['prediction']=dict(type='object',required=['actions'],additionalProperties=False,properties=dict(actions=dict(type='array',minItems=1,maxItems=50,items=dict(type='string'))))
            if f['name']=='inspect_shell':
                f['description']='Execute one ALFWorld command or reset in an independent game.'
            if f['name']=='compare_with_ground_truth':
                f['description']='Check the recorded game result against the goal.'
            f['description']=f['description'].replace('document','game')
        self.schema=tools
        return await super().complete(messages,tools,tool_choice='required')

async def worker(t,name,opts):
    anchor=original(t)
    session=Episode(Adapter().entries[t])
    prompt=first(anchor)['messages']
    assert prompt[1]['content']==session.prompt
    client=(Choice if name in ['C','D'] else SwitchingClient)(**opts)
    client.session=session
    result=await run_episode(model=client,session=session,skill_context=None,system_prompt=prompt[0]['content'],
            policy=NoSkillPolicy(),max_calls=50,timeout_seconds=1800)
    r=dict(task_id=t,condition='reduced',replicate=0,**asdict(result))
    assert first(r)['request_sha256']==first(anchor)['request_sha256']
    if r['status']!='completed':
        save(P/'errors'/f'{name}-{t}.json',r)
        raise RuntimeError(str(r['error'])[:400])
    if name in ['C','D']:assert r['prediction']['invalid']==0
    return r
def get_inputs(t):
    learner=IncrementalLearner(load_learner_config(L/'mcrdr/learner.json'))
    i=int(t.split(':')[1])
    task=learner.tasks[i]
    v=learner.rounds()[str(i)]['version_before']
    r=original(t)
    assert t==task['id'] and not r['prediction']['won']
    passing=learner._passing_traces(i,v,[r],{episode_key(r):False})
    judge=make_feature_judge(factory(learner.config['judge']['model']), log=P/'judge_calls.jsonl')
    return dict(task=task,record=r,hooks=learner.hooks,workspace=SkillWorkspace(learner.version_dir(v)),
                max_calls=30,timeout_seconds=1800,passing_traces=passing,learned_only=True,judge=judge,materials=learner.materials(task))
async def inspection(t,opts):
    client=Inspector(**opts)
    r=await verify_episode(model=client,**get_inputs(t))
    save(P/'inspector-tools.json',client.schema)
    if was_interrupted(r) or (r.get('error') and 'HTTP ' in r['error']):
        save(P/'errors'/f'inspector-{t}.json',r)
        raise RuntimeError(str(r['error'])[:400])
    return r

async def check(m):
    from skill_agent.jev import question
    for name in ['B','D']:
        op=m['models'][name]
        with urlopen(op['base_url']+'/models',timeout=5) as f: info,=json.load(f)['data']
        assert info['id']==op['model'] and info['root']==load(L/'weights.json')['worker' if name=='B' else 'inspector']['path']
    ans=await factory(m['judge']).ask('A red toy.',{'toy':question({'description':'There is a toy.','examples':[],'counterexamples':[]})})
    assert ans.message['answers']['toy']['choice']=='true'
    print('Jev ready')
    test=m['inspector_ids'][0]
    inputs=get_inputs(test)
    from trace_learner.verifier import VerifierSession
    session=VerifierSession(**{k:v for k,v in inputs.items() if k not in ('max_calls','timeout_seconds')})
    tools=[t.definition for t in session.tools.values()]
    await session.close()
    client=Inspector(**dict(m['models']['inspector'],max_tokens=160))
    r=await client.complete([{'role':'system','content':'This is a tool connectivity check.'},{'role':'user','content':'Call read_trace for turns 0 to 1.'}],tools)
    assert r.message.get('tool_calls'),str(r.metadata)[:250]
    print('Inspector tool call:',r.message['tool_calls'][0]['function']['name'])
    for name in ['D','C']:
        c=Choice(**m['models'][name])
        from types import SimpleNamespace
        c.session=SimpleNamespace(st=SimpleNamespace(admissible_commands=['look','inventory']))
        r=await c.complete([{'role':'user','content':'Choose look or inventory.'}],[])
        assert r.message['content'] in ['<action>look</action>','<action>inventory</action>']
        print('Choice ready',name)
    save(P/'manifest.json',m)
    print('PASS',m['worker_ids'],m['inspector_ids'])

def metrics(r):
    a=r.get('prediction') or {}
    return dict(won=a.get('won'),steps=a.get('steps'),invalid=a.get('invalid'),status=r['status'],seconds=r['seconds'])
def verdict(r):
    return dict(status=r['status'],eligible=r['eligible'],validated=bool(r.get('fix_validated')),attribution=(r.get('diagnosis') or {}).get('attribution'),seconds=r['seconds'],calls=sum(e['type']=='model_request' for e in r['events']),rescore_won=any(e['type']=='tool' and e['name']=='rescore' and e['result'].get('passed') for e in r['events']))
async def main():
    m=plan()
    if sys.argv[1:]==['prepare']:
        return await check(m)
    assert not sys.argv[1:] and load(P/'manifest.json')==m
    out={'A':{t:metrics(original(t)) for t in m['worker_ids']},'original_inspector':{t:verdict(olddiag(t)) for t in m['inspector_ids']}}
    save(P/'progress.json',out)
    for name in ['B','C','D','inspector']:
        inspect=name=='inspector'
        ids=m['inspector_ids' if inspect else 'worker_ids']
        out[name]={}
        for i,t in enumerate(ids):
            path=P/'records'/name/(t+'.json')
            if not path.exists():
                phase(f'{name} {i+1}/{len(ids)} {t}')
                r=await inspection(t,m['models'][name]) if inspect else await worker(t,name,m['models'][name])
                save(path,r)
            r=load(path)
            assert r['task_id']==t
            out[name][t]=(verdict if inspect else metrics)(r)
            save(P/'progress.json',out)
            print(name,t,out[name][t])
    save(P/'summary.json',out)
    phase('complete')
if __name__=='__main__':
    with (P/'pilot.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        try:asyncio.run(main())
        except BaseException:
            phase('stopped-error')
            raise
