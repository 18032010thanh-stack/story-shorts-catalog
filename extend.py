"""Install the dialogue additions into a fresh, verified 3.1.1 extraction on Actions."""
import hashlib, json, shutil
from pathlib import Path
from dialogue import STYLE
root=Path('Countryballs')
skill=root/'.agents/skills/countryballs-github'
studio=skill/'assets/studio'
def edit(f,a,b):
    data=f.read_text()
    assert data.count(a)==1,(f,a)
    f.write_text(data.replace(a,b))
def note(f,line):
    f.write_text(f.read_text().rstrip()+'\n'+line+'\n')

sample=root/'Huong-dan/Dialogue'
sample.mkdir()
for name in ['acting.py','north.json']:
    shutil.copy(name,sample/name)
shutil.copy('Doi-thoai.md',root/'Huong-dan')
shutil.copy('dialogue.py',studio)
lib=studio/'library.json'
data=json.loads(lib.read_text())
data['dialogue']=STYLE
lib.write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
note(skill/'public-files.txt','assets/studio/dialogue.py')
note(skill/'SKILL.md',"""
Dialogue extension for 3.1.1. For narrated movies check for the matching .captions.json beside the script. When captions are requested, align short phrases to the recording, verify speaker assignments and use the dialogue library. Keep the camera still during eye contact. For the portable example see Huong-dan/Doi-thoai.md. Keep preview and publication separate.""")
note(skill/'references/lessons.md','North America | The voice sets caption color while the shot may show a different listener. Hold the two-shot through the denial. Move the glasses first, pan second. Reserve a reaction cut for the last word.')
edit(root/'00-BAT-DAU.md','**Cập nhật từ 3.1.**','**Bổ sung cho 3.1.1** · [Phụ đề theo vai, hướng nhìn và nhịp kể](Huong-dan/Doi-thoai.md). Bản thử trong Huong-dan/Dialogue dùng âm thanh ngoài.\n\n**Cập nhật từ 3.1.**')
edit(skill/'scripts/studio.py',' props={v for group',""" cue=src.with_suffix('.captions.json')
 if cue.is_file():
  import runpy
  track=runpy.run_path(str(studio/'dialogue.py'))['read'](cue)
  if not track['captions'] or track['captions'][-1][1]>480:raise ValueError('Check the caption clock')
  if any(r[2] not in lib['characters'] or r[1]-r[0]<1/24 for r in track['captions']):raise ValueError('Check speaker and duration')
  (studio/'captions.json').write_text(json.dumps({'captions':track['captions']},ensure_ascii=False))
  print(len(track['captions']), 'timed phrases')
 props={v for group""")
f=studio/'film.py'
edit(f,'def render(f,q,portrait=False):','from dialogue import load_track\ndef render(f,q,portrait=False):')
edit(f,' z=1+.054*sm(p if k%3!=1 else 1-p)',""" captions=load_track()
 if captions and captions.style.get('camera')=='hold':p=.5
 z=1. if captions else 1+.054*sm(p if k%3!=1 else 1-p)""")
edit(f," wob=sin(d*72)*exp(-8*d)*10 if mood=='!' else 0"," wob=sin(d*72)*exp(-8*d)*10 if not captions and mood=='!' else 0")
edit(f,'show(960,904,1.43)','show(960,745 if captions else 904,1.26 if captions else 1.43)')
edit(f,' return surface\ndef frames',' if captions:captions.draw(g,t)\n return surface\ndef frames')
edit(f,"acc='',phase=0):","acc='',phase=0,target=None):")
edit(f,' push(side*17+3*sin(t*2),-7+3*cos(t*3))',""" if target is None:push(side*17+3*sin(t*2),-7+3*cos(t*3))
 else:
  vx,vy=target;dist=max(1,math.hypot(vx,vy))
  push(26*vx/dist,-8+27*vy/dist)""")
edit(f,'  actor(c,x,y,r,side,mood if talk else quiet,t,d,talk,q.get("hand","") if talk else "")',"""  target=None
  if captions and v=='pair' and 'both' in layout:
   tx,ty,_=layout['both'][b if c==a else a]
   target=(tx-x,ty-y)
  actor(c,x,y,r,side,mood if talk else quiet,t,d,talk,q.get("hand","") if talk else "",target=target)""")
edit(f,"   push(-3,-3)\n   for i in range(15):","   push(1,-26,.44)\n   for i in range(15):")
edit(f,"rec(-103,-101,-74,103,0,RED);rec(41,-101,103,103,0,RED);leaf(-16,-1,.85)",
       "rec(-103,-101,-53,103,0,RED);rec(54,-101,103,103,0,RED);leaf(3,9,.49)")
manifest=root/'SHA256SUMS.txt'
def sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
manifest.write_text(''.join(sha(p)+'  '+p.relative_to(root).as_posix()+'\n' for p in sorted(root.rglob('*')) if p.is_file() and p!=manifest))
