import re, json, time, hashlib, os
from pathlib import Path
from importlib.metadata import version
import textworld
from alfworld.agents.environment.alfred_tw_env import AlfredDemangler, AlfredInfos
from skill_agent.storage import read_json,write_json
from trace_learner.records import episode_key
J=Path(__file__).resolve().parent
D=J/'data'
S=Path('benchmarks/skillopt/data/alfworld_path_split')
LIMIT=50

def start(row):
    env=textworld.start(str(D/row['gamefile']),textworld.EnvInfos(won=True,admissible_commands=True),
                        wrappers=[AlfredDemangler(shuffle=False),AlfredInfos])
    env.seed(42)
    return env,env.reset()

def prep():
    table={}
    for split,n in [('train',39),('val',18),('test',134)]:
        rows=read_json(S/split/'items.json')
        assert len(rows)==n
        for row in rows:
            path=D/row['gamefile']
            assert path.is_file() and row['id'] not in table
            rec=dict(row,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),split=split)
            if split!='val':
                e,s=start(row)
                try:
                    rec['task']=s.feedback.strip()
                    assert 'Your task is to:' in rec['task']
                    if split=='train':
                        actions=read_json(path)['walkthrough']
                        for a in actions[:LIMIT]:
                            s,_,done=e.step(a)
                            if done: break
                        rec['demo_success']=bool(s.won)
                        if not s.won: print('training demo failed',row['id'],a,s.feedback[:140])
                finally: e.close()
            table[row['id']]=rec
        print(split,n,flush=True)
    assert len({r['gamefile'] for r in table.values()})==191
    assert len({r['sha256'] for r in table.values()})==191
    print('training demos won',sum(r.get('demo_success',False) for r in table.values()))
    write_json(J/'games.json',table)

def obs(s):
    return s.feedback.strip()+'\nAdmissible actions: '+', '.join(sorted(s.admissible_commands))

class Episode:
    collect_on_failure=True
    def __init__(self,row):
        self.env,self.st=start(row)
        assert self.st.feedback.strip()==row['task']
        self.actions=[]
        self.invalid=0
        self.prompt=obs(self.st)
        self.tools={}
        self.done=False
    def advance(self,action):
        self.actions.append(action)
        if action not in self.st.admissible_commands:
            self.invalid+=1
            return 'Invalid action. Choose one listed action.\n'+obs(self.st)
        self.st,_,self.done=self.env.step(action)
        return obs(self.st)
    async def customer_response(self,message):
        matches=re.findall(r'<action>\s*([^<>]*?)\s*</action>',message.get('content') or '',flags=re.I)
        feedback=self.advance(matches[0].strip() if len(matches)==1 else '')
        return None if self.done or self.st.won or len(self.actions)>=LIMIT else feedback
    async def collect(self):
        return dict(won=bool(self.st.won),actions=self.actions,steps=len(self.actions),invalid=self.invalid)
    async def close(self):
        self.env.close()

class Adapter:
    system_prompt=('You are an ALFWorld household agent. Complete the given goal in at most 50 steps. '
                   'At each step return exactly one action from the current admissible list verbatim in '
                   '<action>...</action>. Keep any planning brief. Each reply costs one step. '
                   'Feedback comes from the simulator.')
    def __init__(self):
        self.entries=read_json(J/'games.json')
        self.snapshot_fingerprint=hashlib.sha256((J/'games.json').read_bytes()).hexdigest()
    def tasks(self,split,limit=None):
        if split=='dev': split='train'
        assert split in ('train','test')
        return [dict(id=r['id'],task=r['task'].split('Your task is to:')[-1].strip()) for r in self.entries.values() if r['split']==split][:limit]
    def judge_materials(self,task): return self.entries[task['id']]['task']
    async def prepare_runtime(self):
        return dict(alfworld=version('alfworld'),textworld=version('textworld'),seed=42,shuffle=False,
                    adapter_sha=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    async def open_session(self,task,**kw):
        row=self.entries[task['id']]
        assert hashlib.sha256((D/row['gamefile']).read_bytes()).hexdigest()==row['sha256']
        print(time.strftime('%FT%T'),'starting',task['id'],flush=True)
        return Episode(row)
    def score(self,records,output_dir):
        rows=[dict(task_id=r['task_id'],condition=r['condition'],replicate=r['replicate'],
                   metric='alfworld_success',numerator=int(bool((r['prediction'] or {}).get('won'))),denominator=1,
                   status=r['status'],task_type=self.entries[r['task_id']]['task_type']) for r in records]
        result={'summaries':[dict(passed=sum(r['numerator'] for r in rows),total=len(rows))],'document_metrics':rows}
        write_json(Path(output_dir)/'scoring-result.json',result)
        return result

class Inspect:
    def __init__(self,row):
        self.row=row
        self.ep=Episode(row)
        self.tools={'shell':self}
    async def execute(self,args):
        cmd=args['command'].strip()
        if cmd=='reset':
            await self.ep.close()
            self.ep=Episode(self.row)
        if cmd in ('reset','look around','') or self.ep.done: return {'observation':obs(self.ep.st)}
        return {'observation':self.ep.advance(cmd),'won':bool(self.ep.st.won)}
    async def close(self): await self.ep.close()

class Hooks:
    benchmark=('ALFWorld household text games. The goal is to win in <=50 actions. The prediction is an '
               'object with an actions array of exact simulator commands. The gold walkthrough is one possible '
               'solution. To validate a fix call rescore with the corrected full actions array from the initial '
               'state. inspect_shell accepts only one game action or reset. Propose reusable procedures, never '
               'specific object numbers or locations from a walkthrough. Conditions must be decidable using '
               'only the starting room description and goal, before the first action.')
    rescore_description=' Pass prediction={"actions":["go to desk 1", ...]} from reset. No action tags.'
    def __init__(self,adapter): self.adapter=adapter
    def outcomes(self,records,output_dir):
        self.adapter.score(records,output_dir)
        for r in records:
            if r['status'] in ('setup_failed','failed'):
                raise RuntimeError(str((r['task_id'],r['status'],r.get('error'))))
        return {episode_key(r):bool((r['prediction'] or {}).get('won')) for r in records}
    def training(self,task):
        row=self.adapter.entries[task['id']]
        assert row['split']=='train'
        return row
    def ground_truth(self,task):
        return {'actions':read_json(D/self.training(task)['gamefile'])['walkthrough']}
    async def open_inspection(self,task): return Inspect(self.training(task))
    async def rescore(self,task,prediction):
        actions=prediction.get('actions') if isinstance(prediction,dict) else None
        if not isinstance(actions,list) or not all(isinstance(a,str) for a in actions):
            return dict(passed=False,message='Need actions as an array of strings')
        ep=Episode(self.training(task))
        try:
            for a in actions[:LIMIT]:
                ep.advance(a)
                if ep.done or ep.st.won: break
            return dict(passed=bool(ep.st.won),invalid=ep.invalid,steps=len(ep.actions),last=obs(ep.st))
        finally: await ep.close()

if __name__=='__main__': prep()
