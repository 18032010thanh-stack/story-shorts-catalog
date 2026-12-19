"""Read GH job timestamps, verify chapter hashes, compute elapsed and cumulative job time."""
import json,sys,subprocess
from pathlib import Path
from datetime import datetime
def stamp(s):return datetime.fromisoformat(s.replace('Z','+00:00'))
def duration(job):
    return int((stamp(job['completedAt'])-stamp(job['startedAt'])).total_seconds())
def collect(run,folder):
    info=json.loads(subprocess.check_output(['gh','run','view',run,'--json','createdAt,headSha,jobs,conclusion,url']))
    jobs=info['jobs']
    assert info['conclusion']=='success' and len(jobs)==13
    report=json.loads((Path(folder)/'report.json').read_text())
    render=[j for j in jobs if j['name'].startswith('film (')]
    executed=sorted(int(j['name'].split('(')[1][:-1]) for j in render if any(
        s['name']=='Render chapter' and s['conclusion']=='success' for s in j['steps']))
    assert executed==[p['index'] for p in report['parts'] if p['status']=='render']
    end=max(stamp(j['completedAt']) for j in jobs)
    return dict(url=info['url'],commit=info['headSha'],elapsed=int((end-stamp(info['createdAt'])).total_seconds()),
          job_seconds=sum(map(duration,jobs)),chapter_jobs=sum(map(duration,render)),rendered=executed,
          per_job={j['name']:duration(j) for j in jobs},report=report)
a,b=collect(*sys.argv[1:3]),collect(*sys.argv[3:5])
for k in ['frames','video','audio','resolution','captions','lines','chapters','audioHash','srt','score']:
    assert a['report'][k]==b['report'][k],k
assert len(a['report']['parts'])==len(b['report']['parts'])==11
diff=[x['index'] for x,y in zip(a['report']['parts'],b['report']['parts']) if x['sha']!=y['sha']]
assert diff==[7],diff
print(json.dumps(dict(first=a,second=b,changed=diff,savings_pct={k:round((1-b[k]/a[k])*100,1)
       for k in ['elapsed','job_seconds','chapter_jobs']}),indent=2))
