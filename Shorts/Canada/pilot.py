"""Canada, a 24 second portrait preview for Countryballs Studio 3.1.1."""
import sys,os,json,subprocess
from pathlib import Path
here=Path(__file__).resolve().parent
out=here/'review'
out.mkdir(exist_ok=True)
sys.path.insert(0,str(here.parents[1]/'Countryballs/.agents/skills/countryballs-github/assets/studio'))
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
def camera():
 if t<1.28:return 262,464,1.32-.33*zoom(t,.17,.81)
 if t<2.9:return 178,646,1.64+.12*zoom(t,1.28,2.9)
 if t<4.45:return 185,388,1.43+.13*zoom(t,2.9,4.45)
 if t<6.65:return 290,471,.97+.08*zoom(t,4.45,6.65)
 if t<8.45:return 387,446,1.55+.20*zoom(t,6.65,8.45)
 if t<11.1:return 183,381,1.62+.62*zoom(t,8.45,11.1)
 if t<12.52:return 245,403,1.38-.38*zoom(t,11.1,11.49)
 if t<13.8:return 274,442,1.02+.12*zoom(t,12.52,13.8)
 if t<14.94:return 386,456,1.42+.13*zoom(t,13.8,14.94)
 if t<16.27:return 167,636,1.55-.13*zoom(t,14.94,16.27)
 if t<17.65:return 359,626,1.50-.13*zoom(t,16.27,17.65)
 if t<20.4:return 267,464,.94+.05*zoom(t,17.65,20.4)
 if t<22.6:return 244,429,1.19+.06*zoom(t,20.4,22.6)
 return 262,464,1+.32*zoom(t,22.6,23.94)
def stage():
 a=t-24 if t>=22.6 else t
 if a<4.45:
  u=zoom(a,-.06,.58)
  if not 1.28<=a<2.9:
   ball('C',183,378+3*sin(a*6),93,'happy' if a<0 else 'shock' if a<.64 else 'calm' if a<3.62 else 'happy',-4+7*bump(.2),1+.07*bump(.19))
   cakes(178,491,.84)
  tree(a=1.1*sin(a*4))
  ball('U',141,640+5*sin(6*a)-36*pulse(.03,.8),83,'cool',-12+16*u,1-.09*pulse(0,.58))
  ball('B',396,647+4*cos(6*a),65,'curious' if a<1.35 else 'smug',9)
  x=286-61*u+25*zoom(a,1.28,1.72);y=469+108*u-48*sin(pi*u)-30*zoom(a,1.28,1.72)
  bottle(x,y,1.20,-12-26*u+10*sin(a*9)*u)
  v=zoom(a,-.31,-.04)
  if a>-.31:hand(x-28-(1-v)*70,y+19+(1-v)*74,17*(.5+.5*v),'275092')
  hit(274,470,.02,.8)
  if 2.9<=a<4.45:hand(269,392+sin(a*13)*14)
 elif t<11.1:
  dx=7*sin(52*t)*zoom(t,6.72,7.04)
  tree(404+dx*.3,476,.94,1.1*sin(t*39))
  mode='calm' if t<7.35 else 'curious' if t<9.3 else 'closed' if t<9.85 else 'mad'
  ball('C',183,380,94,mode,3*sin(3*t),1-.07*zoom(t,9.7,10.95))
  cakes(166,496,.84);ball('U',126,648,76,'cool',-7);bottle(206,590,.94,18);hand(185,610,14,'244881')
  bx,by=fly(4.6,6.12,(394,652),(434,581),31)
  ball('B',bx,by,66,'smug',7*sin(t*7))
  u=zoom(t,5.32,6.22);sx=352+69*u+dx*2;sy=649-205*u
  if u>0:
   saw(sx,sy,zoom(t,5.32,5.58),-55+45*u);hand(sx+54*u,sy-7,15,'455797')
  for h in [6.76,7.13,7.5,7.87,8.24]:
   if 0<t-h<.31:
    for k in range(5):
     d=t-h;push(390-(k*46+40)*d,444-(k*37+40)*d+390*d*d,1,73*k+d*580);rec(-4,-2,4,2,1,'ffd27e');end()
  if t>9.87:
   for k in range(6):
    u=(t*1.7+k*.29)%1;push(78+k*40,513-u*125,.15,t*110+k*54);leaf(0,0,1);end()
 elif t<17.65:
  tree()
  if t<14.95:
   u=zoom(t,14,14.9)
   saw(416+169*u,445-335*u,.99,-10+550*u)
   if t<14:hand(475,435,15,'455797')
  a=zoom(t,15.27,15.62);b=zoom(t,16.66,17.1)
  ball('U',132-37*a,646-56*pulse(15.27,.77),77,'stun' if a else 'shock',-17*a,1+.29*bump(15.27))
  ball('B',414+30*b,618-69*pulse(16.66,.74),67,'stun' if b else 'shock',19*b,1+.3*bump(16.66))
  if t<16.27:
   x,y=fly(15.27,16.12,(209,588),(270,295),128);bottle(x,y,1,20+515*zoom(t,15.27,16.12))
  v=zoom(t,12.3,13.21);h=zoom(t,13.21,13.60)
  x=186+40*h-18*v;y=391+15*v-25*h
  ang=8+39*v-93*h
  if t<14.94:
   stick(x+92,y+43,1,ang)
   ball('C',x,y,102+11*bump(11.1),'rage',-8*v+17*h,1+.12*bump(11.1)+.1*v-.12*h)
   hand(x+90,y+42,18)
  hit(185,390,11.1,1.55)
  route=[(11.1,246,538),(13.46,246,538),(14,395,446),(14.23,395,446),(15.27,191,612),(15.46,191,612),(16.66,374,591),(16.85,374,591),(17.66,225,281)]
  for (ta,xa,ya),(tb,xb,yb) in zip(route,route[1:]):
   if ta<=t<tb:
    u=(t-ta)/(tb-ta);px=xa+(xb-xa)*u;py=ya+(yb-ya)*u
    if t>13.46:
     for j in range(7):
      q=max(0,u-.055*(7-j));disk(xa+(xb-xa)*q,ya+(yb-ya)*q,5+j*2,'8895ecff')
    puck(px,py,1+.22*sin(pi*u),0 if t<13.46 else t*580)
  for j,k,l in [(246,538,13.46),(395,446,14),(191,612,15.27),(374,591,16.66)]:hit(j,k,l)
 elif t<20.4:
  tree(461,382,.6);ball('C',224,312,78,'rage' if t<18.68 else 'calm',6*sin(4*t));penalty();hit(260,679,18.14,1.7)
 else:
  tree();ball('C',187,366,91,'calm' if t<21.1 else 'happy',-4+7*bump(21.1))
  cakes(193,481,.91);bottle(293,442+12*sin(7*t),1.09,-16);hand(273,461+12*sin(7*t))
  ball('U',132,670,80,'surprise' if t<21.38 else 'happy',-8);ball('B',383,677,69,'happy',4)
  for j in range(5):fx(185+cos(j*2.5)*108,373+sin(j*2.5)*83,.24+.2*sin(10*t+j),18)
captions=[
 (0,1.22,'YOINK!',G,65,185),(1.28,2.84,'MY SYRUP NOW.',G,48,164),
 (2.90,4.36,'GO AHEAD, BUD.',W,47,195),(4.45,5.49,"I'LL TAKE...",C,46,193),
 (5.49,6.63,'THE TREE.',C,58,185),(6.73,8.30,'*SAWING*',G,39,226),
 (8.47,9.62,'THE SYRUP?',W,50,185),(9.62,10.12,'SURE.',W,60,185),
 (10.12,11.07,'THE TREE?!','ffca39',57,174),(11.12,12.42,'NO CHANCE!',G,55,168),
 (12.55,13.37,'SLAPSHOT!',C,53,180),(14.02,14.87,'DENIED!',G,61,189),
 (15.28,16.15,'BANK SHOT!',C,54,210),(16.66,17.55,'DOUBLE HIT!',G,50,198),
 (18.1,20.28,'TWO MINUTES.',W,44,157),(20.46,21.27,'SORRY, EH.',W,48,174),
 (21.28,22.54,'PANCAKES?',G,54,184)]
def frame(i):
 global t
 t=i/30
 surf=s.Surface(720,1280);canvas(surf);g.scale(4/3,4/3)
 x,y,z=camera()
 kick=sum(bump(a) for a in [.04,6.76,7.13,7.5,7.87,10.01,11.1,13.46,14,15.27,16.66,18.14])
 push(270+9*kick,480+7*kick,z,1.45*kick);g.translate(-x,-y)
 push(-180,-120,.5);g.drawImage(bg,0,0,s.SamplingOptions(s.FilterMode.kLinear));end()
 if 9.84<t<17.65:rec(-200,-150,830,1100,0,alpha('201132',.26*zoom(t,9.84,11.1)))
 stage();end()
 intensity=max(pulse(10.97,.94),pulse(13.27,.71),pulse(14.6,.95),pulse(16.1,.73))
 if intensity>.01:
  for j in range(54):
   a=j*2.4;l=186+((j*.145-t*1.86)%1)*310
   poly([(270+l*cos(a),467+l*sin(a)),(270+615*cos(a-.012),467+615*sin(a-.012)),(270+615*cos(a+.012),467+615*sin(a+.012))],alpha(W,.43*intensity))
 for a,b,msg,hue,size,cy in captions:
  if a<=t<b:
   push(263,cy,.86+.14*zoom(t,a,a+.07)+.07*pulse(a+.04,.15),-3 if t<17.65 else -1)
   label(msg,0,0,size,hue,430,4.6);end()
 if 11.1<=t<11.21:rec(0,0,540,960,0,alpha(W,.84*(1-zoom(t,11.1,11.21))))
 return surf.makeImageSnapshot().toarray(colorType=s.ColorType.kRGBA_8888_ColorType)
def audio():
 snd.foley=np.zeros((24*48000,2),np.float32);snd.rng=np.random.default_rng(11)
 for a in [.01,1.19,2.75,4.29,5.29,6.5,8.28,10.85,12.33,13.25,13.82,14.89,16.15,17.52,20.21,22.42,23.74]:snd.swoosh(a,.28,.17)
 for a in [.04,11.1,13.46,14,15.27,16.66,18.14]:snd.whack(a,.38)
 for a in [1.32,3.54,5.44,19.14,21.32]:snd.pop(a,490,.19)
 for a in np.arange(6.72,8.45,.18):
  x=snd.tm(.145);snd.put(a,.23*snd.fizz(x,1300,6000)*np.sin(pi*x/.145)**.65,.28)
 snd.pitch(.06,870,220,.27,.13);snd.pitch(9.86,96,470,1.2,.09)
 snd.sparkle(11.14);snd.sparkle(21.32);snd.pitch(14.01,1450,455,.44,.14)
 for a in (17.72,17.88):snd.pitch(a,1620,1850,.14,.08)
 music=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(here/'mix.mp3'),'-ss','0.42','-t','24','-ar','48000','-ac','2','-f','f32le','-']),dtype='<f4').reshape(-1,2)
 assert music.shape==snd.foley.shape
 y=np.tanh(.83*music+1.06*snd.foley)*.72
 y[:600]*=np.linspace(0,1,600)[:,None];y[-3100:]*=np.linspace(1,0,3100)[:,None]
 snd.sf.write(str(here/'bed.wav'),y,48000)
if __name__=='__main__':
 audio();bg=atlas()
 proc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','720x1280','-r','30','-i','-','-i',str(here/'bed.wav'),'-map','0:v','-map','1:a','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',str(out/'Canada-Preview.mp4')],stdin=subprocess.PIPE)
 ids=[0,15,54,106,150,184,221,263,310,343,389,406,424,464,506,556,598,642,693,719]
 sheet=Image.new('RGB',(5*216,4*408),'#0d1320')
 for i in range(720):
  pic=frame(i);proc.stdin.write(pic.tobytes())
  if i in ids:
   k=ids.index(i);x=k%5*216;y=k//5*408
   sheet.paste(Image.fromarray(pic).convert('RGB').resize((216,384),Image.Resampling.LANCZOS),(x,y))
   ImageDraw.Draw(sheet).text((x+8,y+388),'%05.2f s'%(i/30),fill='white')
 proc.stdin.close();assert proc.wait()==0
 sheet.save(out/'Canada-Review.jpg',quality=92)
