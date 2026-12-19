"""EP01 artwork only. The caller owns the camera, pose, motion and timing."""
from pathlib import Path
import io,sys,json
from functools import lru_cache
import cairosvg,skia as s,numpy as np
from PIL import Image
import film
from film import push,end,rec,poly,line,W
ART=Path(__file__).resolve().parents[1]/'assets'/'art'
CATALOG=json.loads((ART/'props.json').read_text(encoding='utf8'))
@lru_cache(None)
def raster(name):
 data=cairosvg.svg2png(bytestring=(ART/(name+'.svg')).read_bytes(),scale=4)
 img=Image.open(io.BytesIO(data)).convert('RGBA')
 return s.Image.fromarray(np.ascontiguousarray(img,dtype=np.uint8),colorType=s.ColorType.kRGBA_8888_ColorType,copy=True)
def draw(name,x,y,scale=1,angle=0,flip=False,clock='2:00'):
 spec=CATALOG[name]
 push(x,y,scale,angle)
 try:
  if flip:film.g.scale(-1,1)
  if spec.get('svg'):
   a,b=spec['origin'];im=raster(name)
   film.g.scale(.25,.25)
   film.g.drawImage(im,-4*a,-4*b,s.SamplingOptions(s.FilterMode.kLinear))
  elif name=='glasses':film.glasses()
  elif name=='top':top(0,0,1,0)
  elif name=='cakes':cakes(0,0)
  elif name=='penalty':penalty(clock)
 finally:end()
def box(x,y,X,Y,r,c,w=3):
 rec(x,y,X,Y,r,c);rec(x,y,X,Y,r,I,w)
I='131930'
RED='f4263d'
G='ffda47'
oval=film.oval
shadow=film.shadow
def label(msg,x,y,size,c,width,w):
 f=s.Font(s.Typeface.MakeFromFile('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'),size)
 l=f.measureText(msg);push(x,y);film.g.scale(min(.83,width/l),1)
 if w:film.g.drawString(msg,-l*.5,size*.355,f,film.paint(I,w*2))
 film.g.drawString(msg,-l*.5,size*.355,f,film.paint(c));end()
def penalty(clock):
 box(-211,-159,211,145,15,'283e5b',6);box(-221,-163,221,-107,8,RED,5)
 label('PENALTY BOX',0,-135,37,W,390,2)
 for x in [-203,0,203]:box(x-6,-107,x+6,123,5,'91e9fa',3)
 rec(-201,-106,201,114,0,'238ae9ff')
 for x in [-189,12]:poly([(x,-80),(x+24,-105),(x+55,-105),(x,-43)],'57ffffff')
 box(-218,98,218,153,9,'b9f3ff',5);box(-82,90,82,161,9,I,3)
 label(clock,0,125,46,G,147,0)

def cakes(x,y,z=1):
 push(x,y,z);shadow(0,25,60);oval(0,19,67,19,I);oval(0,17,64,17,'ebfbff')
 for k in range(3):
  b=12-12*k;oval(0,b,50,15,I);oval(0,b,48,13,'ce6926');oval(0,b-4,47,12,'ffcb6e')
 for u,v in [(-24,1),(14,9),(29,-2)]:line((u,-15),(u,v),'aa420b',7)
 oval(0,-17,35,9,'bc5009');box(-13,-28,10,-16,3,'fff172',1.8);end()

def top(x,y,z,a):
 push(x,y,z,a);box(-50,-79,50,10,10,'1d2137',4);rec(-49,-21,49,2,1,'c42940');box(-69,-3,69,9,6,'34334b',4);line((-34,-64),(-34,-31),'67728c',6);end()
