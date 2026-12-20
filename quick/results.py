"""Read completed Actions metadata and the small QA reports downloaded from GitHub."""
from pathlib import Path
from datetime import datetime
import subprocess,json,re,sys
def gh(*args):
    return subprocess.check_output(['gh',*args],text=True)
def seconds(a,b):
    return round((datetime.fromisoformat(b)-datetime.fromisoformat(a)).total_seconds(),1)
def report(run):
    v=json.loads(gh('run','view',run,'--json','createdAt,headSha,conclusion,jobs,url'))
    assert v['conclusion']=='success'
    job,=v['jobs']
    logs=gh('run','view',run,'--log')
    stamp=next(re.search(r'\d{4}-\d\d-\d\dT[\d:.]+Z',line).group() for line in logs.splitlines() if 'successfully finalized' in line)
    qa=json.loads((Path('../p'+run)/'checks/report.json').read_text())
    assert len(qa['edgeFrames'])==4
    return dict(run=v['url'],commit=v['headSha'],start=v['createdAt'],artifactFinalized=stamp,
           readySeconds=seconds(v['createdAt'],stamp),completedSeconds=seconds(v['createdAt'],job['completedAt']),
           runnerSeconds=seconds(job['startedAt'],job['completedAt']),report=qa)
rows=[report(x) for x in sys.argv[1:]]
assert len(set(x['report']['mix'] for x in rows))==1
Path('quick/timing.json').write_text(json.dumps(rows,indent=2))
for x in rows:
    r=x['report']
    print(r['chapter'],x['readySeconds'],x['completedSeconds'],x['runnerSeconds'],r['frames'],r['captions'],r['audio'],len(r['suggestions']))
