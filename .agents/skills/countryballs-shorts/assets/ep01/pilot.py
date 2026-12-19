"""Canada, a 24 second portrait preview for Countryballs Studio 3.1.1."""
import sys,os,json,subprocess
from pathlib import Path
here=Path(__file__).resolve().parent
out=here/'review'
out.mkdir(exist_ok=True)
sys.path.insert(0,str(here.parent/'studio'))
import film as m
from film import s,P,R,W,K,paint,col,lin,rad,clip,sm,zoom,push,end,line,rec,oval,poly,disk,path,shadow,glasses,star,leaf,fx
from math import pi,sin,cos,exp,sqrt
import numpy as np
from PIL import Image,ImageDraw
import soundtrack as snd
G='ffda47';I='131930';C='80f6ff';RED='f4263d'
def canvas(surf):
 global g
 g=m.g=surf.getCanvas()
def box(x,y,X,Y,r,c,w=3):
 rec(x,y,X,Y,r,c);rec(x,y,X,Y,r,I,w)
def obj(p,c,w=3):
 path(p,c);path(p,I,w)
def shape(pts,c,w=3):
 poly(pts,c);poly(pts,I,w)
def mix(t,a,b,x,y):return x+(y-x)*zoom(t,a,b)
def fly(a,b,p,q,h=0):
 u=zoom(t,a,b);return p[0]+(q[0]-p[0])*u,p[1]+(q[1]-p[1])*u-h*sin(pi*u)
def pulse(a,d):return sin(pi*clip((t-a)/d))
def bump(a):return 0 if t<a else sin(33*(t-a))*exp(-8*(t-a))
def alpha(c,v):return '%02x'%round(clip(v)*255)+c[-6:]
face=s.Typeface.MakeFromFile('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')
assert face
def label(msg,x,y,size,c=W,width=432,w=4):
 f=s.Font(face,size);f.setSubpixel(True);l=f.measureText(msg)
 push(x,y);g.scale(min(.83,width/l),1);b=size*.355
 if w:
  g.drawString(msg,-l*.5,b+w,f,paint('750a1024',w*2.25))
  g.drawString(msg,-l*.5,b,f,paint(I,w*2))
 g.drawString(msg,-l*.5,b,f,paint(c));end()
def atlas():
 surf=s.Surface(1800,2400);canvas(surf);g.scale(2,2);g.translate(180,120)
 rec(-180,-120,720,1080,0,lin((0,0),(0,970),'558baa','326688','254975'))
 for i in range(-160,1100,66):
  line((-180,i),(720,i),'19afffff',1);line((i,-120),(i,1080),'19afffff',1)
 paths=[]
 for f in json.load(open('map.json'))['features']:
  c=f['properties']['ADM0_A3'];geo=f['geometry']
  if not geo:continue
  p=P();p.setFillType(s.PathFillType.kEvenOdd)
  for part in geo['coordinates'] if geo['type']=='MultiPolygon' else [geo['coordinates']]:
   for ring in part:
    if max(a for a,b in ring)<-161 or min(a for a,b in ring)>-29:continue
    p.addPoly([(260+(a+98)*7.65,521-(b-49)*10.5) for a,b in ring],True)
  if not p.isEmpty():paths.append((c,p))
 for c,p in paths:path(p,'508cf3ff',10);path(p,'8faff3f5',4)
 for c,p in paths:
  hues={'CAN':('f8a57b','e36163'),'USA':('84a7e9','5576c1'),'MEX':('ffd176','db9d3d'),'GRL':('d8f0e9','89bbbd')}.get(c,('add0a0','71ac93'))
  y=230 if c=='CAN' else 490
  path(p,lin((0,y),(0,y+300),*hues));path(p,'323757',1.6)
 push();g.clipPath(dict(paths)['CAN'],doAntiAlias=True)
 for x,y in [(46,352),(85,412),(304,309),(364,426),(440,353),(129,338),(223,460)]:
  push(x,y,.33,15);leaf(0,0,1);end()
 rec(-180,-120,720,1090,0,'22ffc2a8');end()
 for x,y in [(98,564),(236,625),(317,560),(164,675),(326,648),(64,624)]:star(x,y,14,'44ffffff')
 rec(-180,-120,720,1090,0,lin((0,0),(0,960),'851a2445','00172433','00172433','78162143'))
 return surf.makeImageSnapshot()
def tree(x=405,y=478,z=.88,a=0):
 push(x,y,z,a);shadow(0,0,77)
 obj(P().moveTo(-44,0).quadTo(-12,-10,-18,-73).lineTo(-49,-116).lineTo(-34,-124).lineTo(-7,-97).lineTo(12,-159).lineTo(27,-151).lineTo(15,-88).lineTo(46,-110).lineTo(52,-99).lineTo(16,-63).quadTo(10,-9,41,0).close(),lin((-20,0),(19,0),'874027','cf7841','934124'),4)
 line((-9,-61),(-8,-28),'f9ae65',3);line((7,-44),(4,-17),'783935',3)
 for u,v,r in [(0,-183,53),(-44,-151,44),(43,-144,48),(-13,-131,54)]:
  disk(u,v,r+2,I);disk(u,v,r,lin((u,v-r),(u,v+r),'ffbf31','ff6723','ba1a31'))
  for k in range(5):
   push(u+sin(k*3)*r*.48,v+cos(k*2)*r*.43,.33+.075*sin(k*13),k*52);leaf(0,0,1);end()
  oval(u-7,v-r*.63,r*.38,r*.11,'66fff493')
 box(-36,-42,-8,-33,3,'c4d9e5',2);box(-38,-39,-31,-27,2,'a1bed4',2);end()
def bottle(x,y,z=1,a=0):
 push(x,y,z,a)
 oval(22,-9,13,19,I,10);oval(22,-9,13,19,'fdc276',6)
 p=P().moveTo(-11,-39).lineTo(11,-39).lineTo(11,-24).quadTo(28,-16,26,6).lineTo(23,31).quadTo(22,38,12,38).lineTo(-15,38).quadTo(-24,38,-24,29).lineTo(-26,2).quadTo(-27,-14,-11,-24).close()
 obj(p,lin((-25,0),(25,0),'ae4415','ffa923','ca5410','84230c'),3.4)
 box(-15,-48,15,-34,4,'e91a30');line((-9,-44),(7,-44),'ff9180',2)
 oval(0,7,21,22,'ffeecc');leaf(0,9,.29);line((-18,-10),(-21,-4),W,3);end()
def cakes(x,y,z=1):
 push(x,y,z);shadow(0,25,60);oval(0,19,67,19,I);oval(0,17,64,17,'ebfbff')
 for k in range(3):
  b=12-12*k;oval(0,b,50,15,I);oval(0,b,48,13,'ce6926');oval(0,b-4,47,12,'ffcb6e')
 for u,v in [(-24,1),(14,9),(29,-2)]:line((u,-15),(u,v),'aa420b',7)
 oval(0,-17,35,9,'bc5009');box(-13,-28,10,-16,3,'fff172',1.8);end()
def saw(x,y,z=1,a=0):
 push(x,y,z,a)
 shape([(-88,-12),(46,-18),(47,12)]+[(44-j*11,12+9*(j%2)) for j in range(13)]+[(-88,9)],lin((0,-20),(0,20),'819aba','f0f9ff','90a5bf'))
 line((-76,-7),(33,-11),W,2);box(35,-27,83,25,9,'f99825',4);box(50,-14,72,11,5,'622533')
 for j in [0,1]:disk(42,-10+20*j,3,I)
 end()
def stick(x,y,z,a):
 push(x,y,z,a)
 shape([(-13,-119),(1,-119),(5,78),(-18,110),(-95,113),(-99,88),(-27,84),(-11,66)],'223354',4)
 line((-7,-79),(-3,60),C,4)
 for v in [-116,-107,-98,-89]:line((-12,v),(1,v+2),'f43940',6)
 for u in [-84,-72,-60]:line((u,90),(u+4,109),W,7)
 end()
def puck(x,y,z=1,a=0):
 push(x,y,z,a);box(-29,-7,29,10,5,'273954',2)
 oval(0,-6,29,10,'41587b');oval(0,-6,29,10,I,2.5)
 push(0,-5,.21);g.scale(1,.57);leaf(0,0,1);end();line((-20,5),(20,5),C,2.4);end()
def hand(x,y,r=15,c='ed3446'):
 disk(x,y,r+2.3,I);disk(x,y,r,rad(x-r*.3,y-r*.4,r*1.36,c,c,'751530'));oval(x-r*.3,y-r*.52,r*.36,r*.15,'89ffffff')
def helm():
 for side in (-1,1):
  push(side*68,-58);g.scale(side,1)
  shape([(-11,4),(6,-49),(55,-86),(48,-53),(72,-67),(58,-27),(23,3)],lin((0,-86),(0,0),W,'75edff','046fb5'),4)
  line((12,-12),(44,-59),W,4);end()
 obj(P().moveTo(-99,-23).quadTo(-101,-116,0,-118).quadTo(100,-116,99,-23).quadTo(44,-49,0,-26).quadTo(-44,-49,-99,-23).close(),lin((0,-120),(0,-30),'ff7364','ec102c','940627'),5)
 poly([(-20,-114),(20,-114),(32,-40),(-32,-40)],'fffae5');leaf(0,-74,.49)
 for side in [-1,1]:
  for h in range(2):line((side*48,-79+15*h),(side*70,-71+15*h),'611427',6)
  box(side*85-12,-35,side*85+12,8,7,'c61733',4)
def ball(c,x,y,r,mode='calm',a=0,sq=1):
 if r<1:return
 shadow(x,y+r*.92,r*.91)
 push(x,y,r/100,a);g.scale(1/sq,sq)
 if mode=='rage':
  disk(0,0,195,rad(0,0,195,W,'ffe076','f53816','00ff2a0d'))
  for j in range(24):
   push(0,0,1,15*j+12*t);poly([(-24,-87),(0,-137-23*cos(j*9+t*19)),(23,-89)],'dafff7a5');end()
  for j in range(14):
   u=(j*.337+t*.85)%1
   push((j%5-2)*56+sin(t*7+j)*20,90-u*260,.1+.15*(1-u),t*240+j);leaf(0,0,1);end()
 m.body(c)
 if c=='B':
  push(-6,-79,.92,-8);box(-50,-79,50,10,10,'1d2137',4);rec(-49,-21,49,2,1,'c42940');box(-69,-3,69,9,6,'34334b',4);line((-34,-64),(-34,-31),'67728c',6);end()
 if mode=='rage':helm()
 push(9 if c=='C' else -6,6 if mode=='rage' else -3)
 if mode=='cool':glasses()
 else:
  for side in (-1,1):
   push(side*32,0);g.scale(side,1)
   if mode in ['rage','mad','smug']:
    h={'rage':-31,'mad':-21,'smug':-6}[mode]
    p=P().moveTo(-29,9).lineTo(27,h).cubicTo(33,14,6,43,-29,9).close()
    if mode=='rage':disk(0,0,47,rad(0,0,47,'ffec6b','ff4c0a','00ff4a0c'))
    obj(p,'fffbd0' if mode=='rage' else W,4)
    if mode=='rage':line((-21,9),(23,-21),W,4)
   elif mode=='happy':path(P().moveTo(-21,5).quadTo(0,-21,21,5),I,6)
   elif mode=='closed':path(P().moveTo(-22,0).quadTo(0,16,22,0),I,5)
   elif mode=='stun':
    line((-14,-14),(14,14),I,6);line((-14,14),(14,-14),I,6)
   elif mode=='calm':obj(P().moveTo(-24,-3).lineTo(24,-3).cubicTo(21,21,-21,21,-24,-3).close(),W,3.7)
   else:
    b=27 if mode=='shock' else (13 if side<0 else 26)
    oval(0,0,22,b,W);oval(0,0,22,b,I,3.8)
   end()
 end()
 if mode=='mad':
  for j in range(4):
   push(49,-51,1,90*j);path(P().moveTo(3,14).quadTo(3,3,14,3),'b51932',4);end()
 if mode=='shock':obj(P().moveTo(67,-57).quadTo(41,-23,68,-22).quadTo(90,-23,67,-57).close(),'8cecff',3)
 if mode=='stun':
  for j in range(3):star(77*sin(j*2.094+t*6),-108+12*cos(j*2.094+t*6),18,G)
 end()
def hit(x,y,at,z=1):
 u=(t-at)/.46
 if not 0<=u<1:return
 push(x,y,z,-10);disk(0,0,15+128*sqrt(u),alpha(W,.98-u),5*(1-u))
 for j in range(11):
  a=pi*2*j/11;h=(65+j*19%58)*u**.6
  line((h*cos(a),h*sin(a)),((h+32*(1-u))*cos(a),(h+32*(1-u))*sin(a)),alpha(G,1-u),6*(1-u))
 if u<.38:fx(0,0,2.1*(1-u/.38),17)
 end()
def penalty():
 u=zoom(t,17.65,18.14)
 push(266,553+260*(1-u)+20*bump(18.14),.94)
 box(-213,-160,213,145,15,lin((0,-150),(0,154),'f0193c61','fa295480'),6)
 box(-221,-163,221,-107,8,RED,5);label('PENALTY BOX',0,-135,37,W,387,2)
 ball('U',-93,22,73,'shock' if t<19.7 else 'calm',-6)
 ball('B',92,22,68,'shock' if t<19.9 else 'closed',5)
 for x in [-203,0,203]:box(x-6,-107,x+6,123,5,'91e9fa',3)
 rec(-202,-106,202,115,0,'248ae9ff')
 for x in [-189,12]:poly([(x,-80),(x+24,-105),(x+55,-105),(x,-43)],'57ffffff')
 box(-218,98,218,153,9,'b9f3ff',5);box(-82,90,82,161,9,I,3);label('2:00' if t<19.14 else '1:59',0,125,46,G,147,0);end()
