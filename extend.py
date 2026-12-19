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
data['version']='3.2.0'
data['dialogue']=STYLE
lib.write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
note(skill/'public-files.txt','assets/studio/dialogue.py')
note(skill/'SKILL.md',"""
Dialogue extension for 3.2.0. For narrated movies check for the matching .captions.json beside the script. When captions are requested, align short phrases to the recording, verify speaker assignments and use the dialogue library. Use source-clock cinema.py for the new acting tracks. For the portable example see Huong-dan/Doi-thoai.md. Keep preview and publication separate.""")
note(skill/'references/lessons.md','North America | The voice sets caption color while the shot may show a different listener. Hold the two-shot through the denial. Move the glasses first, pan second. Reserve a reaction cut for the last word.')
edit(root/'00-BAT-DAU.md','**Cập nhật từ 3.1.**','**Bản đồ chung 3.2.0** · [Phụ đề theo vai, hướng nhìn và nhịp kể](Huong-dan/Doi-thoai.md). Bản thử trong Huong-dan/Dialogue dùng âm thanh ngoài. Mở [UPDATE-3.2.0.txt](UPDATE-3.2.0.txt) để dùng A2, B3 và C3 với phim dài.\n\n**Cập nhật từ 3.1.**')
edit(skill/'scripts/studio.py',' props={v for group',""" cue=src.with_suffix('.captions.json')
 if cue.is_file():
  import runpy
  track=runpy.run_path(str(studio/'dialogue.py'))['read'](cue)
  if not track['captions'] or track['captions'][-1][1]>sum(l.startswith('#') for l in src.read_text().splitlines())*40:raise ValueError('Check the caption clock')
  if any(r[2] not in lib['characters'] or r[1]-r[0]<1/24 for r in track['captions']):raise ValueError('Check speaker and duration')
  (studio/'captions.json').write_text(json.dumps({'captions':track['captions']},ensure_ascii=False))
  print(len(track['captions']), 'timed phrases')
 props={v for group""")
f=studio/'film.py'
edit(f,'def render(f,q,portrait=False):','from dialogue import load_track\ndef render(f,q,portrait=False):')
edit(f,' z=1+.054*sm(p if k%3!=1 else 1-p)',""" captions=load_track()
 z=1+.054*sm(p if k%3!=1 else 1-p)""")
edit(f,'show(960,904,1.43)','show(960,745 if captions else 904,1.26 if captions else 1.43)')
edit(f,' return surface\ndef frames',' if captions:captions.draw(g,t)\n return surface\ndef frames')
edit(f,"acc='',phase=0):","acc='',phase=0,target=None):")
edit(f,' push(side*17+3*sin(t*2),-7+3*cos(t*3))',""" if target is None:push(side*17+3*sin(t*2),-7+3*cos(t*3))
 else:
  vx,vy=target;dist=max(1,math.hypot(vx,vy))
  push(26*vx/dist,-8+27*vy/dist)""")
edit(f,'  actor(c,x,y,r,side,mood if talk else quiet,t,d,talk,q.get("hand","") if talk else "")',"""  target=None
  if v=='pair' and 'both' in layout:
   tx,ty,_=layout['both'][b if c==a else a]
   target=(tx-x,ty-y)
  actor(c,x,y,r,side,mood if talk else quiet,t,d,talk,q.get("hand","") if talk else "",target=target)""")
edit(f,"   push(-3,-3)\n   for i in range(15):","   push(1,-26,.44)\n   for i in range(15):")
edit(f,"rec(-103,-101,-74,103,0,RED);rec(41,-101,103,103,0,RED);leaf(-16,-1,.85)",
       "rec(-103,-101,-53,103,0,RED);rec(54,-101,103,103,0,RED);leaf(3,9,.49)")
# Backwards-compatible extensions to the pinned 3.1.1 runtime.
def modify(name,changes):
    for a,b in changes: edit(studio/name,a,b)
modify('atlas.py',[('zones={}',"""iso.update(K='PRK',D='KOR',Y='BLR')
caps.update(K=145,D=150,Y=144)
zones={}""")])
modify('film.py',[(" elif c=='J':disk", """ elif c=='K':
  disk(0,0,104,'1044a0');rec(-101,-60,101,60,0,W);rec(-101,-52,101,52,0,'ed183c')
  disk(-47,0,39,W);star(-47,0,36,'ed183c')
 elif c=='D':
  push(0,0,1,33)
  disk(0,0,47,'da183c')
  path(P().moveTo(-47,0).cubicTo(-47,26,0,64,38,28).quadTo(48,15,47,0).cubicTo(47,-32,0,-32,0,0).cubicTo(0,32,-47,32,-47,0),'063c9b')
  end()
  for j,br in enumerate([0,5,7,2]):
   push(0,0,1,[-146,-34,34,146][j])
   for u in range(3):
    xx=59+u*8
    if br&(1<<u):
     for side in [-1,1]:line((xx,side*4),(xx,side*19),K,5)
    else:line((xx,-19),(xx,19),K,5)
   end()
 elif c=='Y':
  disk(0,0,103,'da1839');rec(-105,32,105,105,0,'139664');rec(-87,-100,-57,100,0,W)
  for y in range(-80,90,20):poly([(-82,y),(-72,y-10),(-62,y),(-72,y+10)],RED)
 elif c=='J':disk"""),])

data['characters'].update(K='North Korea',D='South Korea',Y='Belarus')
data['vacation']='hour0 hour1 hour2 hour8 hour16 hour23 hour24 eightleft remaining dayoff year trip nap airplane crown danger takeover empire france missing neighbors wipe korea alaska theft crooked restoretx wind glasses baguette five'
data['responses']='safe sos lens papers vote patience peace'
lib.write_text(json.dumps(data,ensure_ascii=False,indent=2))
edit(f,'def obj(n,t,p):',Path('props.py').read_text()+'\ndef obj(n,t,p):')
edit(f,' if n in lib["war"]',' if n in lib["vacation"].split():return holiday(n,t,p)\n if n in lib["responses"].split():return response(n,t,p)\n if n in lib["war"]')
edit(f,'@lru_cache(None)\ndef load(key):','@lru_cache(6)\ndef load(key):')
src=f.read_text()
hats=src[src.index(" if c=='R':",src.index('def actor(')):src.index(' if target is None:',src.index('def actor('))]
note(f,'def headwear(c,acc=""):\n'+hats)
# Optional named map views, with the very same projection and clipped outlines as Studio.
a=studio/'atlas.py'
edit(a,'world=[(i[\'properties\'][\'ADM0_A3\'],shape(i[\'geometry\'])) for i in json.load(open(\'map.json\'))[\'features\']]','world=countries()')
edit(a,'pair=sc[\'pair\']',"pair=globals().get('requested_pair',sc['pair'])")
edit(a,'def atlas():',"""if 'cinema_zone' in globals():
 dest,area=cinema_zone
 zones={dest:zones[area] if isinstance(area,str) else area}
def atlas():""")
edit(a,'   path(p,color);push();m.g.clipPath(p,doAntiAlias=True)',"""   phase=globals().get('story_phase',0)
   annexed=(phase>=1 and n in ('RUS','BLR')) or (phase>=3 and n=='FRA')
   if phase>=2 and n=='PRK':color='ffdc31'
   path(p,'ff6c91' if annexed else color);push();m.g.clipPath(p,doAntiAlias=True)
   if annexed:
    for sy in range(-420,1500,96):rec(-550,sy,2470,sy+24,0,'55ffffff')""")
for name in 'world.py cinema.py stage.py score.py presets.json direction.json'.split():
    shutil.copy(name,studio)
    note(skill/'public-files.txt','assets/studio/'+name)
sample2=root/'Huong-dan'/'Cinematic'
sample2.mkdir()
for name in 'project.json north.json shots.txt times.json lines.json words.json'.split():
    shutil.copy(name,sample2)
for name in 'UPDATE-3.2.0.txt DIRECTOR-GUIDE.md CHANGELOG.md MIGRATION.md'.split():
    shutil.copy(name,root)
for name in 'ACTING-GUIDE.md CAMERA-GUIDE.md COMEDY-GUIDE.md QUALITY-CHECKLIST.md'.split():
    shutil.copy(name,sample2)
shutil.copy('assemble.py',sample2)
shutil.copy('portable.yml',sample2/'preview.yml')
for title,key in [('CHARACTER-PROFILES','profiles'),('CAMERA-PRESETS','camera'),('MOTION-PRESETS','motion')]:
    (sample2/(title+'.json')).write_text(json.dumps(json.loads((studio/'presets.json').read_text())[key],indent=2))
note(skill/'SKILL.md','For A2, B3 and C3 use UPDATE-3.2.0.txt first. The current kit is preview-only. Use the supplied read-only workflow and do not call submit or a release command.')
# A portable kit cannot inadvertently publish a video via submit.
edit(skill/'scripts/studio.py',"if __name__=='__main__':","if __name__=='__main__' and 'submit' in sys.argv:raise SystemExit('Preview only. Read UPDATE-3.2.0.txt')\nif __name__=='__main__':")
wf=skill/'assets/studio.yml'
wf.write_text(wf.read_text().split('      - name: Release verified files')[0].replace('contents: write','contents: read'))
(root/'VERSION').write_text('3.2.0\n')
for doc in (root/'00-BAT-DAU.md',skill/'SKILL.md'):
    doc.write_text(doc.read_text().replace('3.1.1','3.2.0').replace('Use a shared atlas when both neighbors fit, otherwise use a separate map per side ordered west to east.', 'Use world.HOME on a shared atlas and cut directly between distant speakers.'))
edit(a,'  dy=k/cos(y*pi/180)',"  dy=k*1.45 if 'cinema_zone' in globals() else k/cos(y*pi/180)")
edit(a,'[j%6]', '[sum(map(ord,n))%6]')
edit(a,'  coast=geom(unary_union',"""  if 'cinema_zone' in globals():
   phase=globals().get('story_phase',0)
   if phase:
    ownership={'RUS':'POL','BLR':'POL'}
    if phase>=2:ownership['PRK']='CHN'
    if phase>=3:ownership['FRA']='POL'
    groups={}
    for code,h in data:groups.setdefault(ownership.get(code,code),[]).append(h)
    data=[(code,unary_union(parts) if len(parts)>1 else parts[0]) for code,parts in groups.items()]
  coast=geom(unary_union""")
edit(a,"annexed=(phase>=1 and n in ('RUS','BLR')) or (phase>=3 and n=='FRA')","annexed=phase>=1 and n=='POL'")
manifest=root/'SHA256SUMS.txt'
def sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
manifest.write_text(''.join(sha(p)+'  '+p.relative_to(root).as_posix()+'\n' for p in sorted(root.rglob('*')) if p.is_file() and p!=manifest))


