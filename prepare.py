from pathlib import Path
import json,shutil
def modify(name,subs):
 f=Path('studio',name)
 txt=f.read_text()
 for a,b in subs:
  assert a in txt,a
  txt=txt.replace(a,b,1)
 f.write_text(txt)
lib=json.load(open('studio/library.json'))
lib['characters'].update(K="North Korea",D="South Korea",Y="Belarus")
Path('studio/library.json').write_text(json.dumps(lib))
Path('studio/episode.json').write_text(json.dumps(dict(slug="usa-day-off-preview",cuts=[])))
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
 elif c=='J':disk"""),('surface=s.Surface(1920,1080);g=surface.getCanvas()', 'surface=s.Surface(960,540);g=surface.getCanvas();g.scale(.5,.5)')])
lib['vacation']='hour0 hour1 hour2 hour8 hour16 hour23 hour24 eightleft remaining dayoff year trip nap airplane crown danger takeover empire france missing neighbors wipe korea alaska theft crooked restoretx wind glasses baguette five'
Path('studio/library.json').write_text(json.dumps(lib))
modify('film.py',[('def obj(n,t,p):',Path('props.py').read_text()+'\ndef obj(n,t,p):'),(' if n in lib["war"]',' if n in lib["vacation"].split():return holiday(n,t,p)\n if n in lib["war"]'),(' return surface\ndef frames',' hour_mark(t)\n return surface\ndef frames'),('reaction=(k+3*i)%5','reaction=(k+3*i)%5; k=i')])
modify('timeline.py',[(' start=F*(40*i); dur=F*40*(i+1)-start',""" start=0 if i==0 else scenes[i-1]['shots'][-1]['stop']
 dur=int(sum(v['weight'] for v in sc['shots']))""")])
# Cache a country's rendered land chart within a job.
modify('atlas.py',[("world=[(i['properties']['ADM0_A3'],shape(i['geometry'])) for i in json.load(open('map.json'))['features']]", "world=countries()"),("  print(key,flush=True)", "  if not key.startswith('both') and Path(key+'.png').exists():continue\n  print(key,flush=True)")])
modify('film.py',[('def load(key):','def load(key):'),('@lru_cache(None)\ndef load(key):','@lru_cache(7)\ndef load(key):'),("  g.drawImage(load(key),","  g.drawImage(load(key+sc['pair'] if key=='both' else key),")])
# Show the fictional changes on each subsequent land chart too.
modify('atlas.py',[('for key,(x,y,k,focus) in zones.items():',"""for key,(x,y,k,focus) in zones.items():
  key=key+os.environ.get('MAP_PHASE','')"""),('   path(p,color);push();m.g.clipPath(p,doAntiAlias=True)',"""   phase=int(os.environ.get('MAP_PHASE','0'))
   annexed=(phase>=1 and n in ('RUS','BLR')) or (phase>=3 and n=='FRA')
   if phase>=2 and n=='PRK':color='ffdc31'
   path(p,'ff6c91' if annexed else color);push();m.g.clipPath(p,doAntiAlias=True)
   if annexed:
    for sy in range(-420,1500,96):rec(-550,sy,2470,sy+22,0,'55ffffff')""")])
modify('film.py',[("load(key+sc['pair'] if key=='both' else key)", "load(key+os.environ['MAP_PHASE']+(sc['pair'] if key=='both' else ''))")])
lib['responses']='safe sos lens papers vote patience peace'
Path('studio/library.json').write_text(json.dumps(lib))
modify('film.py',[(' if n in lib["vacation"]', ' if n in lib["responses"].split():return response(n,t,p)\n if n in lib["vacation"]'),('show(960,904,1.43)','show(960,866,1.37)')])

from plan import plan
plan()
# Make room for the new vertical facial poses in this North American test.
modify('film.py',[
 ("   push(-3,-3)\n   for i in range(15):","   push(1,-26,.44)\n   for i in range(15):"),
 ("rec(-103,-101,-74,103,0,RED);rec(41,-101,103,103,0,RED);leaf(-16,-1,.85)",
  "rec(-103,-101,-53,103,0,RED);rec(54,-101,103,103,0,RED);leaf(3,9,.49)")
])
