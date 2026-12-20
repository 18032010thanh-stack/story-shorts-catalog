"""Exercise source invalidation and reuse after the first full mix on Actions."""
from pathlib import Path
import json,re,os
from audio350 import Bank,verify
from director340 import Monitor,review
from motion350 import suggestions
assert os.getenv('RUNNER_ENVIRONMENT')=='github-hosted'
verify(Path('timed'))
book=json.load(open('timed/score.json'))
def replay():
    bank=Bank()
    for n,scene,c,a,b,say in book['lines']:
        if n==1 or book['lines'][n-2][1]!=scene:idx=0
        x,*_=bank.get(scene,idx,n,c,say)
        assert len(x)==round((b-a)*bank.rate)
        idx+=1
    return bank
bank=replay()
assert len(bank.hits)==139 and not bank.decoded
# Remove just one disposable cached stem and ensure only that stem is regenerated.
clip=Path('dry350')/(bank.used[94]+'.npz')
clip.rename(clip.with_suffix('.bak'))
again=replay()
assert len(again.hits)==138 and 95 not in again.hits
assert len(again.decoded)==1
print('Voice reuse verified: 139 hits, then 138 hits plus one regenerated cue')
m=Monitor(30)
for f in range(100):m.frame(f,1,'U','wide',{'C':(0,0,0,'dry')},None)
tips=suggestions(m.shots,review(m.shots))
assert tips and all(t['primary']!=t['alternative'] and 0<t['absolute_peak']<100/30 for t in tips)
print('Motion suggestions verified')
