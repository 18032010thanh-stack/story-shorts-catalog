"""Observe staging during rendering. Warnings are editorial suggestions."""
import json
from pathlib import Path

class Monitor:
    def __init__(self,fps):
        self.fps=fps
        self.shots=[]
        self.last={}
    def frame(self,f,n,lead,camera,tracks,model):
        if not self.shots or self.shots[-1]['line']!=n:
            self.shots.append(dict(line=n,at=f/self.fps,lead=lead,camera=camera,
                                   actors={},model=model,frames=0))
            self.last={}
        shot=self.shots[-1]
        shot['frames']+=1
        if model:shot['model']=model
        if shot['frames']==10:shot['camera']=camera
        for c,pose in tracks.items():
            a=shot['actors'].setdefault(c,dict(visible=0,moved=False,still=0))
            a['visible']+=1
            old,when=self.last.get(c,(pose,f))
            if pose[3]!=old[3] or max(abs(x-y) for x,y in zip(pose[:3],old[:3]))>2:
                a['moved']=True
                old,when=pose,f
            a['still']=max(a['still'],(f-when)/self.fps)
            self.last[c]=(old,when)
        for c in set(self.last)-tracks.keys():del self.last[c]
    def save(self,path):
        path.write_text(json.dumps(self.shots))

def coalesce(shots):
    """A held pose may extend past a chapter cut. Keep a single record per cue."""
    from copy import deepcopy
    merged=[]
    for part in shots:
        if not merged or part['line']!=merged[-1]['line']:
            merged.append(deepcopy(part))
            continue
        main=merged[-1]
        main['frames']+=part['frames']
        main['model']=main['model'] or part['model']
        for role,current in part['actors'].items():
            old=main['actors'].setdefault(role,dict(visible=0,moved=False,still=0))
            old['visible']+=current['visible']
            old['still']=max(old['still'],current['still'])
            old['moved']|=current['moved']
    return merged

def review(shots,fps=30):
    issues=[]
    prev=None
    streak=0
    for row in coalesce(shots):
        def mark(rule,who=''):
            issues.append(dict(line=row['line'],seconds=round(row['at'],3),rule=rule,subject=who))
        same=prev and row['camera']==prev['camera']
        streak=streak+1 if same else 1
        if streak>=3:mark('repeated_camera')
        if prev and row['model'] and row['model']==prev['model']:mark('same_prop',row['model'])
        for role,a in row['actors'].items():
            if a['still']>=2.4:mark('static_pose',role)
            if role!=row['lead'] and a['visible']>=fps*.8 and not a['moved']:mark('missing_reaction',role)
        prev=row
    return issues

if __name__=='__main__':
    shots=[]
    for i in range(len(json.load(open('timed/score.json'))['chapters'])):
        shots.extend(json.loads(Path(f'checks/track{i}.json').read_text()))
    report=review(shots)
    from motion350 import suggestions
    Path('checks/motion.json').write_text(json.dumps(suggestions(shots,report),indent=2))
    Path('checks/director.json').write_text(json.dumps(report,indent=2))
    print(len(report),'direction notes')
