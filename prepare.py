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
