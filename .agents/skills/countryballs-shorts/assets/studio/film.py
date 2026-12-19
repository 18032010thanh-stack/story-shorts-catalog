import os
if os.getenv('GITHUB_ACTIONS')!='true' or os.getenv('RUNNER_ENVIRONMENT')!='github-hosted':
 raise SystemExit('GitHub-hosted Actions runner required')
import skia as s, numpy as np,json, math,sys,random
from math import sin,cos,pi,exp,sqrt
from shapely.geometry import shape,box
from shapely.ops import unary_union
from PIL import Image
R=s.Rect.MakeLTRB; P=s.Path
K='#120f1d';W='#fffefe';RED='#fa263d'
def col(c):
 if type(c)==int:return c
 if c[0]=='#':c=c[1:]
 return int(('ff' if len(c)==6 else '')+c,16)
def paint(c,w=0):
 z=s.Paint(AntiAlias=True)
 if type(c)==s.Shader or isinstance(c,s.Shader):z.setShader(c)
 else:z.setColor(col(c))
 if w:z.setStyle(s.Paint.kStroke_Style);z.setStrokeWidth(w);z.setStrokeJoin(s.Paint.kRound_Join);z.setStrokeCap(s.Paint.kRound_Cap)
 return z
def lin(a,b,*c):return s.GradientShader.MakeLinear([a,b],list(map(col,c)))
def rad(x,y,r,*c):return s.GradientShader.MakeRadial((x,y),r,list(map(col,c)))
def oval(x,y,a,b,c,w=0):
 if a>0 and b>0:g.drawOval(R(x-a,y-b,x+a,y+b),paint(c,w))
def disk(x,y,r,c,w=0):oval(x,y,r,r,c,w)
def line(a,b,c,w):g.drawLine(*a,*b,paint(c,w))
def path(p,c,w=0):g.drawPath(p,paint(c,w))
def poly(pts,c,w=0):path(P().addPoly(pts,True),c,w)
def rec(x,y,X,Y,r,c,w=0):g.drawRoundRect(R(x,y,X,Y),r,r,paint(c,w))
def push(x=0,y=0,z=1,ang=0):
 g.save();g.translate(x,y);g.rotate(ang);g.scale(z,z)
def end():g.restore()
def clip(a):return min(1,max(0,a))
def sm(x):x=clip(x);return x*x*(3-2*x)
def zoom(t,a,b):return sm((t-a)/(b-a))
def star(x,y,r,c):
 poly([(x+sin(i*pi/5)*r*(.42 if i%2 else 1),y-cos(i*pi/5)*r*(.42 if i%2 else 1)) for i in range(10)],c)
def leaf(x,y,z):
 push(x,y,z)
 left=[(0,-71),(-13,-46),(-25,-52),(-20,-14),(-38,-34),(-42,-22),(-61,-27),(-56,-6),(-65,-3),(-33,22),(-38,34),(-3,30),(-3,54)]
 poly(left+[(-a,b) for a,b in left[::-1]],'#f6172e');end()
def hat():
 push(-4,-69,1,9)
 disk(11,-59,15,W);disk(11,-59,15,K,3.8)
 path(P().moveTo(-76,0).cubicTo(-74,-85,73,-78,78,0).close(),lin((-40,-45),(0,6),'ff3d46','bd0732'))
 path(P().moveTo(-76,0).cubicTo(-74,-85,73,-78,78,0),K,4)
 for i in range(-3,4):
  path(P().moveTo(i*9,-48+1.2*i*i).quadTo(20*i,-30,20*i,0),'5d8c002b',2)
 rec(-83,-15,83,11,8,'bcd3ee');rec(-83,-15,83,6,8,W);rec(-83,-15,83,11,8,K,4);leaf(2,-1,.17);end()
def glasses():
 line((-14,0),(14,0),K,7)
 for k in (-1,1):
  push(k*39);g.scale(k,1)
  p=P().moveTo(-32,-14).lineTo(32,-20).lineTo(28,9).quadTo(26,22,13,22).lineTo(-12,22).quadTo(-28,22,-30,6).close()
  path(p,lin((0,-20),(0,21),'303d5a','121728','414358'))
  push();g.clipPath(p,doAntiAlias=True)
  for a,b in [(0,11),(16,4)]:
   a=a*k;poly([(a-14,-28),(a+b-14,-28),(a+b+12,28),(a+12,28)],'70defaff')
  end();path(p,K,4.6);line((-28,-11),(26,-16),'a7ffffff',1.4);end()
def mouth(l,mode):
 push(0,0,1)
 if mode=='shock':
  if l<.16:
   path(P().moveTo(-12,5).quadTo(0,-6,12,5),K,4)
  else:
   a=9+l*12;h=3+l*16
   oval(0,1,a,h,'330d22');push();g.clipPath(P().addOval(R(-a,1-h,a,1+h)),doAntiAlias=True)
   oval(0,h+1,14,7,'fe5868');rec(-25,-24,25,4-h,2,W);end();oval(0,1,a,h,K,3.5)
 elif mode=='o':oval(0,0,6+l*4,5+l*8,K)
 else:
  a=16+7*l
  p=P().moveTo(-a,-5).quadTo(0,0,a,-6).cubicTo(a-2,9+19*l,3-a,11+17*l,-a,-5).close()
  path(p,'300f23')
  push();g.clipPath(p,doAntiAlias=True);oval(0,15+l*14,15,9,'ff6876')
  path(P().moveTo(-25,-15).lineTo(25,-15).lineTo(23,0).quadTo(0,9,-22,0).close(),W)
  if l<.15:path(p,W)
  end();path(p,K,3.4)
 end()
def fx(x,y,z,ang=0):
 push(x,y,z,ang)
 path(P().moveTo(0,-34).quadTo(1,-1,26,0).quadTo(1,2,0,34).quadTo(-1,2,-26,0).quadTo(-1,-1,0,-34).close(),W);end()
from timeline import F, scenes, shorts, Path, config
from functools import lru_cache
from PIL import Image
import subprocess
@lru_cache(None)
def load(key):
 surf=s.Surface(3000,1900)
 surf.getCanvas().drawImage(s.Image.open(key+'.png'),0,0)
 return surf.makeImageSnapshot()
bg=[load('bg0'),load('bg1')]
bl='133879';gold='ffca35';ink='19182a'
def boxy(x,y,X,Y,r,c,w=4):
 rec(x,y,X,Y,r,c);rec(x,y,X,Y,r,K,w)
def dot(x,y,r,c,w=4):
 disk(x,y,r,c);disk(x,y,r,K,w)
def shape2(p,c,w=4):
 poly(p,c);poly(p,K,w)
def union():
 rec(-103,-103,103,103,0,'163d8b')
 for w,c in [(34,W),(15,'ee2544')]:
  line((-110,-110),(110,110),c,w);line((-110,110),(110,-110),c,w)
 for w,c in [(51,W),(30,'ef203f')]:
  line((-104,0),(104,0),c,w);line((0,-105),(0,105),c,w)
def sombrero():
 push(0,-64,1,-5)
 path1=P().moveTo(-67,0).lineTo(-36,-58).quadTo(-22,-82,0,-68).quadTo(29,-80,38,-49).lineTo(69,0).close()
 path(path1,'ffce42');path(path1,K,4)
 boxy(-58,-29,58,-7,4,'f64039')
 oval(0,-2,118,20,'efa126');oval(0,-7,118,18,gold);oval(0,-5,118,20,K,4)
 path(P().moveTo(-115,-7).quadTo(0,27,115,-7),'c76517',3)
 for i in range(-4,5):
  push(22*i,1-0.055*i*i*8,1,-i*2)
  poly([(-8,-4),(8,-4),(0,4)],'e83337' if i%2 else '118452');end()
 end()
def topper():
 push(-4,-79,1,8)
 boxy(-51,-66,51,76-66,5,lin((-50,0),(50,0),'14132b','434464','16152b'))
 boxy(-51,-20,51,0,0,'963055');boxy(-77,-4,77,8,6,'313244')
 line((-38,-54),(-38,-27),'646984',5);end()
@lru_cache(None)
def sprite(c):
 global g
 old=g
 surface=s.Surface(836,836);g=surface.getCanvas();g.clear(0)
 g.translate(418,418);g.scale(4,4);paintbody(c)
 g=old
 return surface.makeImageSnapshot()
def body(c):
 push(0,0,.25)
 g.drawImage(sprite(c),-418,-418,s.SamplingOptions(s.FilterMode.kLinear));end()
def paintbody(c):
 push();g.clipPath(P().addCircle(0,0,100),doAntiAlias=True)
 disk(0,0,102,W)
 if c=='U':
  for n in range(0,13,2):
   h=-100+n*200/13
   path(P().moveTo(-105,h).quadTo(-7,h+9,105,h-2).rLineTo(0,15.5).quadTo(-7,h+24.5,-105,h+15.5).close(),'ee1940')
  rec(-102,-102,-9,9,0,'0646a4')
  for a in range(9):
   for b in range(5):star(-17-b*18-(a%2)*9,1-a*11.6,5,W)
 elif c=='C':
  rec(-103,-101,-74,103,0,RED);rec(41,-101,103,103,0,RED);leaf(-16,-1,.85)
 elif c in 'MF':
  rec(-103,-101,-35,104,0,'00865c' if c=='M' else '163f99');rec(35,-101,104,104,0,RED)
  if c=='M':
   push(-3,-3)
   for i in range(15):
    a=(i-7)*.17;oval(28*sin(a),28*cos(a),4,4,'278240')
   path(P().moveTo(-12,-18).quadTo(22,-38,23,12).lineTo(5,4).lineTo(6,19).lineTo(-13,13).close(),'955421')
   poly([(-19,-8),(-6,-20),(-3,-9)],gold);end()
 elif c in 'RGHPI':
  stripes={'R':(W,'0a4abf','ec3136'),'G':('141522','eb2535',gold),'H':('ee2540',W,'1253af'),'P':(W,'ef2141'),'I':('ff8a26',W,'079144')}[c]
  for j,hue in enumerate(stripes):rec(-104,-100+j*200/len(stripes),104,-99+(j+1)*200/len(stripes),0,hue)
  if c=='I':
   disk(0,0,27,bl,3)
   for j in range(24):line((0,0),(27*cos(j*pi/12),27*sin(j*pi/12)),bl,1.5)
 elif c=='T':rec(-104,-104,-34,104,0,'159952');rec(34,-104,104,104,0,RED)
 elif c=='E':
  disk(0,0,104,RED);rec(-103,-50,103,50,0,gold)
  boxy(-57,-19,-35,13,4,RED,1.5);line((-57,-25),(-35,-25),'af6122',6)
 elif c in 'XV':
  disk(0,0,102,'ec1f32')
  if c=='V':star(0,0,61,gold)
  else:
   star(-46,-44,24,gold)
   for a,b in [(-18,-75),(-4,-59),(-4,-37),(-18,-21)]:star(a,b,8,gold)
 elif c=='N':
  disk(0,0,101,'103079');push(-53,-56);g.scale(.54,.43);union();end()
  for x,y in [(39,-49),(65,-9),(15,-4),(39,43)]:star(x,y,16,W);star(x,y,11,RED)
 elif c=='B':union()
 elif c=='J':disk(0,0,49,'ec1640')
 elif c=='S':
  disk(0,0,101,'ed2433')
  rec(-63,-19,63,19,0,W);rec(-19,-63,19,63,0,W)
 elif c=='A':
  disk(0,0,101,'132b75');push(-53,-56);g.scale(.54,.43);union();end()
  for x,y,z in [(-48,42,21),(42,59,12),(38,-61,11),(68,-22,11),(17,-5,8),(52,8,6)]:star(x,y,z,W)
 disk(0,0,102,rad(-20,-33,137,'00ffffff','00ffffff','05a685b1','11002562','8a150f36'))
 disk(0,0,101,rad(0,-4,105,'00000000','00000000','00000000','00000000','00000000','00000000','45151536'))
 oval(-28,-74,44,11,'28ffffff')
 end();disk(0,0,100,K,3.85)
def shadow(x,y,r):
 push(x,y,r/100);g.scale(1,.18);disk(0,0,124,rad(0,0,124,'b1200922','75270725','00270725'));end()
def alarm(x,y,side,z=1):
 for i in range(3):
  push(x,y,z,side*(i*30-47)+(180 if side<0 else 0))
  shape2([(0,0),(30,-7),(32,6)],'fff8c5',2);end()
def rifle():
 # Chunky cartoon silhouette. Local origin is the glove socket.
 shape2([(-83,-14),(-47,-12),(-31,-7),(-30,7),(-56,13),(-79,24)],'bc5d2b',5)
 boxy(-88,-17,-78,26,4,'41415a')
 line((-70,-6),(-53,-5),'ffb962',4)
 shape2([(-30,5),(-11,6),(-22,38),(-41,34)],'8b452d')
 shape2([(7,7),(30,7),(41,39),(18,43)],'3e4763')
 boxy(31,-12,102,1,4,'535e75')
 boxy(89,-17,105,6,4,'33374c')
 boxy(-43,-20,35,12,5,'39415b')
 boxy(25,-17,64,7,4,'c0682a')
 line((31,-10),(56,-10),'ffc175',4)
 line((-36,-12),(14,-12),'9aafd0',4)
 for x in [-26,10]:boxy(x,-30,x+7,-19,2,'525d71',3)
 boxy(-34,-40,23,-27,5,'414a62')
 boxy(14,-44,30,-23,4,'303449')
 line((26,-39),(26,-29),'5cdaee',3)
def actor(c,x,y,r,side,mood,t,d,talk=False,acc='',phase=0):
 # A single ballistic arc, then a smaller recoil. The map never follows the airborne body.
 beat=clip((d-.045)/.52)
 bounce=clip((d-.565)/.243)
 h=(4*beat*(1-beat)+.235*4*bounce*(1-bounce)) if talk else 0
 strength={'!':1.,'?':.75,'+':.84,'-':.43}[mood]
 if talk and length>2.6:
  u=clip((d-length*.58)/.36)
  h+=1.22*u*(1-u)
 e=(.15+.85*abs(sin(12.9*d+sin(19*d)))*(.76+.24*cos(5*d)))*zoom(d,.10,.18)*(1-zoom(d,length-.32,length-.17)) if talk else 0
 squash=(exp(-((d-.566)/.063)**2)+.32*exp(-((d-.81)/.04)**2)+.6*exp(-((d-.04)/.037)**2)) if talk else 0
 lift=h*strength
 jump=r*.93*lift
 drift=side*r*.64*lift*(1.35-.7*beat)
 shadow(x+drift*.26,y+r-1,r*(1-.31*lift))
 sw=.019*sin(t*5+ord(c))+.063*e+.092*lift-.18*squash
 tilt=2*sin(t*4+ord(c))+side*(4*e-16*lift+9*squash+(6 if mood=='?' else 0))
 if mood=='!':tilt+=2*sin(t*45)
 if lift>.6:
  for j in (0,1):
   xx=x+drift-side*r*(.84+.24*j);yy=y-jump+r*(.65-.34*j)
   line((xx,yy),(xx-side*r*.23,yy+r*.32),'dfffffff',r*.036)
 push(x+drift,y-jump-r*sw,r/100,tilt);g.scale(1-.7*sw,1+sw)
 body(c)
 if c=='R':
  push(0,-79,1,6);boxy(-76,-36,76,24,17,'594053')
  for h in [-1,1]:boxy(h*75-14,-3,h*75+14,61,12,'805d56')
  boxy(-57,-20,57,21,8,'896763');star(0,1,18,gold);end()
 if c=='G':
  push(-9,-83,1,-7);boxy(-62,-31,62,14,12,'205c47');boxy(-81,3,81,13,4,'103c35');line((41,-9),(77,-55),K,4);oval(72,-54,10,19,'faf9ec');end()
 if c=='C':hat()
 if c=='M' and acc!='nohat':sombrero()
 if c=='B':topper()
 if c=='F':
  push(-17,-79,1,-16);boxy(-48,-2,56,10,5,ink)
  line((0,-19),(3,-39),K,6);oval(-3,-9,69,24,'232036');oval(-3,-9,69,24,K,4);oval(-16,-20,31,4,'49465e');end()
 if c=='J':
  push(0,-82,1,5);boxy(-67,-23,67,12,13,bl);boxy(-71,4,71,17,5,K);line((-62,2),(63,2),gold,4);dot(0,-8,9,gold,2);end()
 if c=='A':
  push(0,-80,1,6);boxy(-60,-37,60,13,17,'bc7333');boxy(-60,-13,60,0,3,'6b3824');boxy(-94,0,94,12,6,'e7a045')
  for b in [-1,1]:
   for i in [78,91]:line((b*i,12),(b*i,34),K,2);boxy(b*i-4,31,b*i+4,45,3,'e8ba75',2)
  end()
 push(side*17+3*sin(t*2),-7+3*cos(t*3))
 blink=exp(-(((t+ord(c)*.18)%2.93-1.4)/.059)**2)
 style=reaction if talk else (reaction+1)%5
 accent=zoom(d,.02,.24)*(1-zoom(d,length-.40,length-.13))
 for k in [-1,1]:
  push(k*34,0)
  if mood=='+' and style==1 and accent>.57:
   star(0,0,22,K);star(0,0,16,gold)
  elif mood=='+' and ((style==2 and k==1 and accent>.4) or d>length*.69 or (not talk and sin(t*3)>.15)):
   path(P().moveTo(-15,5).quadTo(-1,-17,15,4),K,5)
  elif mood=='-' and style==2 and accent>.56:
   line((-15,-4),(15,-4),K,4)
  elif mood=='!' and style==2 and d<.42:
   path(P().moveTo(14*k,-15).lineTo(-9*k,0).lineTo(14*k,15),K,5)
  else:
   hh=({'!':25,'?':20,'-':16,'+':19}[mood]+(4*k if mood=='?' else 0))*(1-.96*blink)
   if mood=='-' and style==3:hh*=1-.55*accent
   if mood=='!' and style==1:hh*=1+.17*accent
   if mood=='?' and style==3:hh*=1+.28*k*accent
   oval(0,0,16,hh,W);oval(0,0,16,hh,K,3.5)
   if mood=='-':line((-17,-hh-3*k),(17,-hh+3*k),K,4.5)
   if mood=='?' and style==1:line((-12,-28+4*k),(13,-28-5*k),K,4)
   if mood=='?' and style==4 and k==-1:line((-15,-28-4*accent),(12,-29),K,4)
   if mood=='!' and style==4:line((-17,-24-10*k),(17,-24+10*k),K,5)
   if mood=='+' and style==4:oval(2,24,10,4,'85ff5367')
   if mood=='!' and style==3:oval(0,29+6*sin(6*t),6,10,'79eaff');oval(0,29+6*sin(6*t),6,10,K,2)
  end()
 if c=='U' and mood!='!':
  push(0,-23*accent if mood=='?' and style in (2,3) else 0);glasses();end()
 if mood=='-' and style==4 or mood=='?' and style==2:
  push(-56*side,-27+5*accent);path(P().moveTo(0,-14).cubicTo(17,7,0,18,-6,6).close(),'5edfff');end()
 if c=='C':
  for k in [-1,1]:oval(40*k,22,9,4,'66ff4764')
 push(2,36 if c!='M' else 46,.91,side*-3)
 if mood=='-' and e<.17:line((-12,0),(12,0),K,4.5)
 else:mouth(e,'grin' if mood=='+' else 'o' if mood=='?' and e<.44 else 'shock')
 end()
 if c=='M' and acc=='whiskers':
  for b in [-1,1]:
   push(0,25,1,sin(t*10)*5);g.scale(b,1);path(P().moveTo(0,0).cubicTo(23,-24,44,19,64,-10).cubicTo(56,26,3,15,0,4),K);end()
  for a in [-9,9]:dot(a,0,6,W,2)
 end()
 if mood=='!' and talk and d<1.26:alarm(90*side,-63,side,.92)
 if mood=='?' and talk:
  push(-94*side,-83+sin(t*6)*4,.8,9)
  for cc,w in [(K,13),(W,7)]:
   path(P().moveTo(-12,-12).cubicTo(-10,-35,26,-23,10,-6).quadTo(0,0,0,6),cc,w)
  dot(0,20,5,W,3);end()
 # Two round, separately articulated mitts.
 for hand in (-1,1):
  lead=hand==side
  wave=(6+9*e)*sin(6*t+hand)
  up=(32*e+27*lift if lead else 15*lift+7*e) if talk else 0
  if lead and acc in ('rifle','lowergun'):
   down=zoom(d/length,.31,.78) if acc=='lowergun' else 0
   push(hand*92,42+3*sin(6*t)-8*lift+12*down)
   push();g.scale(hand,1);g.rotate(-39-9*lift+72*down);g.scale(.89,.89);rifle();end()
  else:push(hand*(96+4*lift+3*e),27+wave-up,1,hand*(10-25*e))
  oval(0,4,24,22,'431d1528')
  oval(0,0,23,22,rad(-7,-9,32,W,'f2f7ff','abc2e5'))
  oval(0,0,23,22,K,4.2);oval(-7,-9,8,5,W)
  end()
 end()
def suitcase():
 boxy(-17,-40,17,-18,7,'653631');boxy(-45,-29,45,33,7,'a84720')
 boxy(-44,-29,44,22,6,'f39a36');boxy(-30,-30,-20,30,2,'863b25',2);boxy(20,-30,30,30,2,'863b25',2)
 boxy(-9,-10,9,2,2,gold,2);push(25,-20,1,25);boxy(0,0,16,22,2,'fff2c1',2);disk(7,5,2,K);end()
def er():
 boxy(-92,-46,92,46,15,'f44069');rec(-89,-43,89,31,12,'ff8d9e')
 boxy(-34,-50,56,50,4,'3061d2');rec(-31,-47,53,34,4,'46afff')
 for i in [-22,35]:rec(i,-47,i+8,34,0,W)
 line((-79,-30),(-52,-30),W,5)
def pencil():
 push(0,0,1,-38)
 boxy(-78,-16,101,16,3,gold);rec(-72,-13,80,-6,0,'fff39e')
 boxy(75,-16,107,16,4,'ff6280');boxy(65,-17,80,17,2,'c1ccdb')
 shape2([(-78,-16),(-115,0),(-78,16)],'ffdfb5');poly([(-115,0),(-101,-7),(-101,7)],K);end()
def boat():
 shape2([(-105,5),(104,5),(70,53),(-71,53)],'f5eada')
 shape2([(-89,5),(0,-72),(0,20)],W);shape2([(0,-72),(86,5),(0,20)],'b9daff')
 shape2([(-105,5),(70,53),(-71,53)],W);shape2([(104,5),(-71,53),(70,53)],'cee9fd')
def wave(t,y=600):
 for i in range(3):
  pts=[(-40+j*35,y+i*63+sin(j*.66+t*4+i)*17) for j in range(59)]
  p=P().addPoly(pts,False)
  path(p,[W,'8cffff','18c6fa'][i],18)
  poly(pts+[(1999,1500),(-40,1500)],['28d7ee','1298fa','1771df'][i])
def train():
 p=P().moveTo(-144,-46).lineTo(58,-46).quadTo(100,-45,147,22).quadTo(161,43,124,43).lineTo(-144,43).close()
 path(p,'eff8ff');path(p,K,5)
 for x in [-125,-83,-41,1]:boxy(x,-25,x+31,2,5,'34476c',3)
 shape2([(54,-31),(88,-31),(120,2),(61,2)],bl)
 line((-141,21),(132,21),'1475e8',10);line((-141,34),(135,34),'91aed3',7)
 dot(134,16,6,gold,2)
 for i in [-99,90]:boxy(i-23,44,i+23,51,2,ink)
def tea():
 oval(0,48,94,15,'d7e1ff');oval(0,48,94,15,K,4)
 dot(65,-1,32,W);dot(67,-1,18,'fca251')
 p=P().moveTo(-65,-36).quadTo(-61,58,0,46).quadTo(61,58,65,-36).close()
 path(p,W);path(p,K,5);oval(0,-36,65,13,'6e361b');oval(0,-36,65,13,K,4)
 path(P().moveTo(-59,-13).quadTo(0,7,59,-13),bl,6)
def umbrella():
 line((0,70),(0,-93),K,10);line((0,70),(0,-93),'f8bf6f',5)
 for i in range(-3,3):
  p=P().moveTo(0,-87).quadTo(34*(i+.5),-78,34*i,-15).quadTo(34*i+17,-28,34*i+34,-15).quadTo(34*(i+1),-80,0,-87)
  path(p,RED if i%2 else W);path(p,K,3)
def clock(t,rot=False):
 dot(0,0,100,gold,5);dot(0,0,88,W,4)
 for i in range(12):
  push(0,0,1,i*30);line((0,-78),(0,-68),K,4);end()
 push(0,0,1,90+sin(t)*30 if not rot else 380*t)
 line((0,0),(0,-65),K,7);end();line((0,0),(-39,20),RED,7);dot(0,0,8,RED,3)
def beach():
 boxy(-105,-77,105,77,4,W)
 rec(-96,-68,96,65,1,'43d3ff');disk(50,-37,20,'ffef58')
 rec(-96,0,96,65,0,'098cfe');poly([(-96,62),(-96,7),(96,62)],'ffde74')
 push(-42,12,.55,16);umbrella();end()
def noodle(t,style='case',p=.5):
 pts=[]
 loop=style in ['loop','knot','queue','hug']
 sleep=style in ['doze','tired']
 for j in range(101):
  f=j/100;w=t*5
  x=(f-.5)*222;y=sin(f*10-w)*16+5
  if style in ['case','wake','run','tired','doze','nod','surf','boat','sail','train','wave','curve','snag']:
   x-=36*zoom(f,.71,1)
   y-= (26 if sleep else 92)*zoom(f,.6,.97)
   if style=='nod':y+=22*sin(w*2)*f
  if loop:
   a=pi*2*f+w*.33
   x=110*cos(a);y=68*sin(a)
   if style=='knot':x=109*sin(2*a);y=64*sin(3*a)
   if style=='queue':x=-110+220*f;y=42*sin(f*pi*5+w*.4)
  if style=='rail':y=6*sin(f*6-w)*p
  if style=='whiskers':y=-29*(2*f-1)**6+13*sin(f*9+w);x*=.94
  pts.append((x,y))
 a,b=pts[-1]
 for c,z in [('f8f2e6',15),(K,11)]:path(P().addPoly(pts,False),c,z)
 if style in ['case','run','boat','sail','wake','surf','nod','wave','tired','snag','train','doze']:
  push(-28,4+7*sin(w),.72,11*sin(w));suitcase();end()
 push(a,b,1,7*sin(w))
 disk(0,0,25,K)
 for i in [-1,1]:
  if sleep or (t*2)%5<.19:
   path(P().moveTo(i*10-6,-6).quadTo(i*10,-1,i*10+6,-6),W,2.8)
  else:
   oval(i*10,-6,8,12,W);disk(i*10+3*sin(w*.52),-5,3,K)
 if style=='doze':push(0,-5,.34);glasses();end()
 if style=='tired':path(P().moveTo(-7,15).quadTo(0,7,7,15),W,2.4)
 else:path(P().moveTo(-7,10).quadTo(0,18,7,10),W,2.5)
 end()
def mirror(t,r=1):
 push(0,0,r)
 disk(0,0,83,rad(-27,-36,124,'f3ffff','54dbff','7854e4','2b175f'))
 push();g.clipPath(P().addCircle(0,0,81),doAntiAlias=True)
 for j in range(-5,5):
  y=16*j;w=sqrt(max(0,81**2-(y+8)**2))
  for k in range(17):
   a=((k+t*2.4)%17)*pi/17
   x=-cos(a)*w
   light=sin(3*j+k*14+t*5)
   if light>.24:rec(x,y,x+max(2,13*sin(a)),y+14,1,'adffffff' if light>.85 else '56ffceff')
 for q in range(-8,9):
  a=((q+t*2.4)%17)*pi/17;path(P().moveTo(0,-83).cubicTo(108*cos(a),-80,108*cos(a),80,0,83),'89432e87',1.6)
  line((-85,q*16),(85,q*16),'8938287a',1.7)
 end();disk(0,0,83,K,4)
 for i in range(5):
  fx(72*cos(i*2.3),74*sin(i*2.3),.66*max(0,sin(t*6+i*1.7)),10*t)
 end()
def city(t,port):
 rec(-60,-240,1980,1340,0,lin((0,-220),(0,1130),'18104d','353495','d25398'))
 rng=random.Random(222)
 for j in range(58):
  x=rng.randrange(1920);y=rng.randrange(-240,770)
  disk(x,y,1.9+1.4*sin(2*t+j),'d5ffff')
 for j in range(16):
  x=j*130-55;y=rng.randrange(422,829)
  rec(x,y,x+128,1300,0,'171641')
  for u in range(4):
   for b in range(13):
    if rng.random()>.37:rec(x+11+u*29,y+19+39*b,x+24+u*29,y+43+39*b,1,'afbdf7' if u%2 else 'ffd682')
 for j in range(3):
  x=960+(j-1)*345
  poly([(x,1120),(x+450*sin(t*.7+j)-90,-270),(x+450*sin(t*.7+j)+90,-270)],'17ffffff')
def fireworks(t):
 for j in range(5):
  v=(t*.69+j*.2)%1
  x=974+([0,-1,1,-.6,.6][j])*(290 if tall else 696)
  y=[190,418,255,64,573][j]
  c=[gold,'62ffef','ff6b91','dfb1ff',W][j]
  for k in range(19):
   a=k*2*pi/19+j;rr=(1-(1-v)**3)*(212+42*sin(7*k))
   dx=rr*cos(a);dy=rr*sin(a)
   line((x+.82*dx,y+.82*dy+v*v*150),(x+dx,y+dy+v*v*150),c,7*(1-v)+.1)
   disk(x+dx,y+dy+v*v*150,5*(1-v),W)
def digit(v,x,y,z):
 push(x,y,z)
 seg=[(-13,-25,13,-25),(13,-25,13,0),(13,0,13,25),(-13,25,13,25),(-13,0,-13,25),(-13,-25,-13,0),(-13,0,13,0)]
 for b in ['012345','12','01643','01623','5612','05623','056234','012','0123456','012356'][v]:
  a=seg[int(b)];line(a[:2],a[2:],'75fff0',6)
 end()
def special(n,t,p):
 if n in ['globe','lights','launch','drop','twin','relay','fireworks','party']:
  if n in ('drop','party'):line((0,-250),(0,210),'a4aade',8)
  dy=0
  if n=='launch':dy=-370*zoom(p,.38,.86)+sin(p*pi)*32
  if n=='drop':dy=-248+284*zoom(p,.04,.77)+sin(p*22)*9
  if n=='party':dy=-87+157*zoom(p,.01,.42)
  if n in ('lights','relay','party'):
   for k in range(16):
    a=k*pi/8+t*.32;poly([(0,dy),(360*cos(a),dy+360*sin(a)),(360*cos(a+.065),dy+360*sin(a+.065))],['72ffda42','6258faff','7eff90cf'][k%3])
  push(0,dy);mirror(t,.8 if n=='fireworks' else 1);end()
  if n=='relay':
   for k in range(6):
    a=k*pi/3+t*.7;push(125*cos(a),92*sin(a));mirror(t+k,.26);end()
 elif n in ('timer','stuck'):
  boxy(-94,-54,94,54,13,'50458c');boxy(-84,-44,84,44,7,'131333')
  num=3 if n=='stuck' else max(3,9-int(p*8))
  digit(0,-54,0,.94);digit(0,-23,0,.94);digit(0,23,0,.94);digit(num,54,0,.94)
  for b in [-10,10]:disk(0,b,4,'75fff0')
  if n=='stuck':alarm(94,-53,1,.88)
 elif n in ('remote','press','undo'):
  push(0,0,1,9*sin(t*3))
  boxy(-66,-103,66,105,19,'282544');boxy(-66,-103,66,94,19,'494979')
  dot(0,-38,43,'231f44')
  push(0,-42+(12*zoom(p,.23,.35) if n=='press' else 0))
  dot(0,0,36,'f32140');oval(-8,-19,14,5,'ffadb7')
  for x in [-1,1]:
   push(0,0,1,90*x);path(P().moveTo(-17,2).quadTo(0,-27,17,2),W,4);poly([(7,-2),(21,5),(20,-10)],W);end()
  end()
  for x in [-25,25]:
   dot(x,48,17,ink);line((x-7,48),(x+7,48),W,3)
  line((25,41),(25,55),W,3)
  if n in ('press','undo'):
   push(25 if n=='undo' else 0,(48 if n=='undo' else -39)-140*(1-zoom(p,.07,.35))+160*zoom(p,.6,.95))
   boxy(-14,-102,14,11,14,W);oval(0,-86,39,38,W);oval(0,-86,39,38,K,4);end()
  end()
 elif n in ('battery','overload'):
  boxy(91,-18,107,18,4,'bbc9e6');boxy(-95,-45,95,45,9,'232b49')
  for i in range(5):
   rec(-86+35*i,-36,-55+35*i,36,3,('41fa98' if n=='battery' else RED) if i<=p*6 or n=='overload' else '525b79')
  if n=='overload':
   for b in [-1,1]:alarm(91*b,-51,b,1+.2*sin(34*t))
 elif n=='signal':
  for j in range(4):
   boxy(-77+43*j,49-28*j,-48+43*j,80,3,'5ae8bc' if (j+int(t*6))%5 else RED)
  for j in range(3):path(P().moveTo(-36-14*j,-50-9*j).quadTo(0,-84-18*j,36+14*j,-50-9*j),W,6)
 elif n in ('cable','plug'):
  a=6+(65*zoom(p,.29,.68) if n=='cable' else 40*(1-sm(p)))
  for k in [-1,1]:
   push(a*k,0);g.scale(k,1)
   path(P().moveTo(17,0).cubicTo(104,-8,135,82,184,40),K,13)
   if k==-1:
    for y in [-11,11]:boxy(-34,y-5,0,y+5,1,'ffd481')
   boxy(0,-31,53,31,9,RED if k==1 else '4cb8f9');end()
  if n=='cable' and .37<p<.66:star(0,0,40,gold)
 elif n in ('plan','gears'):
  if n=='plan':
   boxy(-118,-84,118,84,4,'2f61cb')
   for j in range(-4,5):line((j*25,-77),(j*25,76),'60ffffff',1)
  for x in [-45,45]:
   push(x,0,.83,t*70*(1 if x>0 else -1))
   for j in range(8):
    push(0,0,1,j*45);boxy(-11,-59,11,-26,2,'d4eaff');end()
   dot(0,0,44,'b4cbf5');dot(0,0,19,bl);end()
 elif n in ('half','watch','echo'):
  if n=='echo':
   for k in range(11):
    a=k*pi*2/11;push(100*cos(a),100*sin(a),.225);clock(t+k);end()
  if n=='half':
   dot(0,0,94,W)
   path(P().moveTo(0,-90).cubicTo(120,-90,120,90,0,90).close(),gold)
   line((0,-89),(0,89),K,6);line((0,0),(42,0),K,7);dot(0,0,8,RED)
  else:
   push(0,0,.62 if n=='echo' else 1);clock(t,False);end()
 elif n in ('sun','dawn'):
  push(0,40-63*p,1,15*t)
  for i in range(12):
   push(0,0,1,i*30);line((0,-79),(0,-99),gold,11);end()
  dot(0,0,63,gold);end()
  if n=='dawn':
   for j in range(3):line((-100+j*20,58+j*19),(100-j*20,58+j*19),'2accfa',9)
 elif n=='sleepy':
  push(0,10,.87);mirror(t);end()
  for j in range(3):
   push(57+16*j,-41-31*j+6*sin(t*3),.75);path(P().moveTo(-11,-12).lineTo(11,-12).lineTo(-11,12).lineTo(11,12),K,11);path(P().moveTo(-11,-12).lineTo(11,-12).lineTo(-11,12).lineTo(11,12),W,6);end()
 elif n=='rocket':
  push(0,40-165*sm(p),1,20)
  for x in [-1,1]:shape2([(x*20,18),(x*49,53),(x*24,41)],RED)
  boxy(-24,-64,24,49,5,W);shape2([(-34,-52),(0,-104),(34,-52)],RED)
  shape2([(-16,50),(16,50),(0,96+18*sin(60*t))],gold);end()
 elif n in ('pizza','slice'):
  dot(0,0,100,'df7627');disk(0,0,87,'ffdc63')
  for k in range(8):
   push(0,0,1,k*45);dot(23,-55,13,'e94132',2);line((0,0),(0,-98),K,2);end()
  if n=='slice':
   line((0,-113),(0,113),K,6)
   for j in range(3):disk(-47,30*j-30,6,'24953d')
 elif n=='grapes':
  oval(0,32,113,53,W);oval(0,32,113,53,K,4)
  for j in range(12):
   xx=(j%4-1.5)*42;yy=22*j//4-30
   if p<(12-j)/12 or j==0:
    dot(xx,yy,24,'94da3e',3);disk(xx-7,yy-10,6,'edffa1')
 elif n=='noodles':
  for i in range(3):
   path(P().moveTo(32*i-34,-44).cubicTo(32*i-6,-69,32*i-42,-76,32*i-28,-103+10*sin(t*5+i)),'dfffffff',6)
  for j in range(2):line((j*14,3),(81+j*23,-90),K,7)
  path(P().moveTo(-100,-16).quadTo(-92,84,0,81).quadTo(92,84,100,-16).close(),RED)
  path(P().moveTo(-100,-16).quadTo(-92,84,0,81).quadTo(92,84,100,-16).close(),K,5)
  oval(0,-16,100,24,gold);oval(0,-16,100,24,K,5)
  for i in range(6):
   path(P().moveTo(8*i,-12).quadTo(8*i-4,-55,40+i*6,-58+8*sin(t*4)), 'ffed8e',5)
  line((-62,30),(62,30),W,10)
 elif n in ('dumpling','dumplings'):
  for k in range(1 if n=='dumpling' else 1+int(8*p)):
   push(0 if n=='dumpling' else (k%3-1)*77,0 if n=='dumpling' else (k//3-1)*62-11*abs(sin(6*t+k)),1.3 if n=='dumpling' else .51)
   pa=P().moveTo(-72,23).quadTo(0,-103,72,23).quadTo(0,68,-72,23).close()
   path(pa,'ffe8b2');path(pa,K,5)
   for j in [-2,-1,0,1,2]:line((15*j,-35+6*abs(j)),(12*j,-15+6*abs(j)),'d2935f',4)
   end()
 elif n in ('stamp','stamps'):
  boxy(-90,26,90,78,6,'fff4c6')
  push(0,-55+46*abs(sin(t*6)));boxy(-19,-27,19,49,4,'8d4528');dot(0,-38,28,RED);boxy(-62,28,62,52,6,K);end()
  line((-36,65),(36,65),RED,8)
 elif n=='mugs':tea()
 elif n=='gong':
  dot(0,0,96,'be6524');dot(0,0,82,gold);dot(0,0,34,'df9133')
  push(61,70,1,51+26*sin(t*7));line((0,0),(0,-92),K,12);dot(0,-96,23,RED);end()

@lru_cache(None)
def face(size):
 return s.Font(s.Typeface.MakeFromName('DejaVu Sans',s.FontStyle.Bold()),size)
def label(msg,x,y,size,c=W):
 font=face(size);g.drawString(msg,x-font.measureText(msg)/2,y,font,paint(c))
def bread(x,y,z=1,burn=False):
 push(x,y,z)
 for a,c in [(1,'99421b'),(.87,'ffbc55'),(.75,'76422d' if burn else 'ffe59c')]:
  push(0,0,a)
  h=P().moveTo(-41,38).lineTo(-41,-12).cubicTo(-84,-65,84,-65,41,-12).lineTo(41,38).close()
  path(h,c)
  if a==1:path(h,K,4)
  end()
 for j in range(7):disk(23*sin(j*9),20*cos(j*4)-4,2.7,'d7954b')
 end()
def dollar(x,y,z):
 push(x,y,z);dot(0,0,19,'fc9c27',2);disk(0,-2,15,gold);label('$',0,7,23,'99501f');end()
def economy(n,t,p):
 a=zoom(p,.13,.59);u=sin(pi*a);mint='58ffe4';navy='112350'
 if n in ('toast','burnt','bill','printer','double'):
  if n=='double':
   for x in [-62,62]:
    push(x,0,.54,5*sin(t*6));economy('bill',t,p);end()
   return
  for x in (-56,56):boxy(x-15,56,x+15,73,6,ink)
  boxy(-86,-32,86,62,20,'bd192c');boxy(-85,-35,85,48,16,'ff4541')
  rec(-67,-28,67,-15,5,ink)
  if n in ('toast','burnt'):bread(0,-11-41*a-26*u,.86,n=='burnt')
  else:
   y=-42-56*a
   boxy(-37,y,37,1,1,'fffbe4',2)
   for i in range(4):line((-25,y+10+i*6),(22-i*3,y+10+i*6),'8394a6',2)
   label('$12' if n=='printer' else '$10',0,y+51,21,RED)
  boxy(-84,-19,84,51,12,'ff4541')
  line((-70,-10),(23,-10),'ffad75',4);dot(47,17,19,ink,3);dot(47,17,13,mint if a>.5 else gold,2)
  line((47,17),(47+10*sin(5*a),17-10*cos(5*a)),ink,3)
  for j in range(3):line((-55+12*j,10),(-60+12*j,28),ink,5)
  line((88,-6),(100,-6),K,8);boxy(95,-16,109,4,4,navy,2)
 elif n in ['usgdp','cngdp','g20gdp','rub','rate','bots']:
  title,left,right,unit={'usgdp':('US GDP','0.6','1.1','Q2 / Q3   2026   QoQ'),'cngdp':('CHINA GDP','0.9','1.2','Q2 / Q3   2026   QoQ'),'g20gdp':('G20 GDP','0.8','1.0','Q2 / Q3   2026   QoQ'),'rub':('RU INFLATION','6.87','7.29','OCT / NOV   2026   YoY'),'rate':('RU KEY RATE','','14','NOV 2026   p.a.'),'bots':('CN ROBOTS','','17.2','NOV 2026   YoY')}[n]
  boxy(-123,-84,123,84,13,navy);label(title,0,-55,23,gold)
  label(unit,0,72,16,W)
  if left:
   for i,(x,value) in enumerate([(-55,left),(55,right)]):
    h=float(value)/float(right)*49*(.1+.9*zoom(p,.0+i*.16,.48+i*.16))
    rec(x-42,47-h,x+42,47,4,('6092ff',mint)[i])
    label(value+'%',x,39-h,24,W)
  else:label(right+'%',0,28,54,mint)
 elif n in ['apec','g20','doral','shenzhen']:
  iscn=n in ('apec','shenzhen')
  boxy(-120,-73,120,67,9,'0b4560' if iscn else navy)
  for j in range(13):
   x=-108+j*17;h=9+22*abs(cos(j*17.4));rec(x,-67,x+10,-67+h,2,'32668a')
  label(('APEC' if iscn else 'G20') if n in ('g20','apec') else ('OUTLOOK' if iscn else 'DORAL'),0,4,37,gold)
  label('SHENZHEN' if iscn else 'MIAMI',0,29,19)
  label('NOV 2026' if iscn else 'DEC 2026',0,52,16,mint)
  for j in range(5):disk(-94+47*j,-52,3+2*cos(5*t+j),mint)
 elif n in ('forms','scan','error','paid'):
  if n=='forms':
   for j in range(12):boxy(-76+6*sin(j),26-j*8*a,76+6*sin(j),54-j*8*a,3,W,2)
  boxy(-51,-72,51,72,5,'fffdeb',3)
  for j in range(6):line((-34,-53+14*j),(32,-53+14*j),'83a0bd',4)
  if n=='scan':line((-78,68-133*a),(78,68-133*a),mint,7)
  if n in ['paid','error','scan']:
   push(24,31,.6+.5*a+u*.3,-15);dot(0,0,38,RED if n=='error' else '009e72')
   if n=='error':
    for y in [-16,16]:line((-16,y),(16,-y),W,10)
   else:
    line((-20,1),(-6,15),W,9);line((-6,15),(20,-14),W,9)
   end()
 elif n in ('factory','crate','stock'):
  if n=='factory':
   boxy(-107,-74,-82,47,4,'94b7ca')
   line((-94,-61),(-50,-61+44*a),gold,15);line((-51,-61+44*a),(5,-66+44*a),ink,9);dot(-50,-61+44*a,12,RED)
   boxy(-121,25,121,59,14,navy)
   for i in range(8):dot(-100+i*28,42,7,mint,2)
  for j in range(6 if n=='stock' else 1):
   x=(j%3-1)*73 if n=='stock' else 87*zoom(p,.56,.92) if n=='factory' else 0
   y=(33-63*(j//3)-38*(1-zoom(p,j*.1,j*.1+.28))) if n=='stock' else -38+36*a if n=='factory' else 0
   push(x,y,.42 if n in ('stock','factory') else 1)
   boxy(-81,-65,81,65,6,'db8436');boxy(-79,-64,59,63,4,'ffbb65')
   rec(-25,-64,4,64,0,'fce299');boxy(-61,-25,23,42,3,W,2);bread(-19,11,.6);end()
 elif n in ('fee','split','cost','save','coins'):
  if n=='coins':
   for j in range(8):dollar((j%2-.5)*61,47-(j//2)*22-91*(1-zoom(p,j*.08,j*.08+.28)),1.35)
   return
  txt={'fee':'$2','split':'$1 + $1','cost':'$12','save':'$10'}[n]
  shape2([(-101,-54),(62,-54),(108,0),(62,54),(-101,54)],gold)
  dot(77,0,9,W,3);label(txt,-17,13,36 if n=='split' else 47,navy)
 elif n in ('fuel','tanker'):
  if n=='tanker':
   push(-49+98*sm(p),7*sin(5*t),.88,4*cos(5*t))
   boxy(-82,-50,-25,9,4,W);rec(-72,-42,-34,-29,3,bl)
   for j in range(3):boxy(-23+37*j,-29,12+37*j,8,5,RED)
   shape2([(-102,0),(114,0),(84,50),(-84,50)],navy)
   line((-78,33),(82,33),RED,9);end()
   for j in range(12):disk(-132+24*j,65+8*sin(4*t+j),16,'43d9f5')
  else:
   boxy(-58,-74,58,73,8,navy)
   for y in [-64,-31,31,64]:boxy(-64,y-4,64,y+4,3,'6f8db1',2)
   dot(0,0,30,gold);label('OIL',0,7,21,navy)
 elif n in ('loaf','bites'):
  bread(0,4,1.64)
  if n=='bites':
   for j in range(4):disk(63-32*j,-46,23*a,navy)

def winter(n,t,p):
 a=zoom(p,.18,.68);b=sin(5*t);blue='268dff';pine='026258';tan='cf8041'
 def badge(x,y,r):
  star(x,y,r+5,ink);star(x,y,r,blue);star(x-1,y-1,r*.55,'85edff')
 if n in ['sleigh','flying']:
  push(75*(a-.5),15*b-25*sin(pi*p),.9,-9+4*b)
  for x in [-56,45]:line((x,33),(x,64),K,12);line((x,33),(x,64),gold,5)
  h=P().moveTo(-112,64).lineTo(83,64).quadTo(127,61,114,36).quadTo(101,23,97,39)
  path(h,K,13);path(h,gold,6)
  push(-24,-20,.81,-12);winter('sack',t,p);end()
  shape2([(-112,-49),(-78,-49),(-53,-5),(62,-5),(95,-32),(76,40),(-81,40)],RED)
  line((-67,21),(66,21),gold,6);badge(-2,14,20)
  for j in range(8):star(-115-92*((t+j*.23)%1),7+32*sin(t*4+j*7),7,gold)
  end()
 elif n in ('offline','snowphone'):
  boxy(-52,-88,52,88,14,ink);rec(-44,-77,44,65,9,bl);dot(0,76,5,W,1)
  for j in range(3):path(P().moveTo(-15-j*10,-8-j*10).quadTo(0,-24-j*16,15+j*10,-8-j*10),'65fff5',5)
  disk(0,8,5,W)
  if n=='offline':line((-33,-53),(33,32),K,13);line((-33,-53),(33,32),RED,8)
  rec(-33,44,33,51,2,'647993');rec(-33,44,-33+(9 if n=='offline' else 66*a),51,2,RED if n=='offline' else gold)
 elif n=='sack':
  shape2([(-48,-84),(47,-84),(20,-43),(-19,-43)],RED)
  h=P().moveTo(-24,-49).cubicTo(-149,89,-72,73,0,73).cubicTo(141,90,71,0,24,-49).close()
  path(h,'dd1639');path(h,K,4);line((-27,-46),(29,-46),gold,10);star(0,24,34,gold)
 elif n in ('gift','shaking','torn'):
  push(0,0,1,18*sin(t*21) if n=='shaking' else 0)
  boxy(-60,-24,60,67,7,pine);rec(-10,-21,10,66,0,gold)
  push(31*a if n=='torn' else 0,-70*a if n=='torn' else 0,1,42*a if n=='torn' else 0)
  for d in [-1,1]:
   oval(d*22,-60,23,15,RED);oval(d*22,-60,23,15,K,4);oval(d*22,-60,12,7,gold)
  boxy(-69,-49,69,-20,5,'04b57e');rec(-10,-48,10,-21,0,gold);dot(0,-56,14,RED);end()
  if n=='torn':
   for j in range(10):star(a*115*sin(j),a*(64*cos(j)-33),11,gold if j%2 else RED)
  end()
 elif n in ('envelope','reverse'):
  boxy(-112,-74,112,74,3,'fff5cd')
  if n=='envelope' and config['slug']!='santa-offline':
   for x in [-109,109]:
    line((x,70),(0,-12),ink,3)
   shape2([(-110,-72),(110,-72),(0,16)],W,3)
   dot(0,16,22,RED,3);star(0,16,14,gold)
  elif n=='envelope':
   push(-37,-1,.68);winter('kennel',t,p);end()
   push(54,0,.79);winter('fir',t,p);end()
  else:
   push(0,4,.78);winter('tracks',t,p);end()
 elif n in ('house','kennel','tinyhouse'):
  if n=='tinyhouse':
   push(50,-7,1.13);winter('fir',t,p);end()
  push(-58 if n=='tinyhouse' else 0,42 if n=='tinyhouse' else 0,.5 if n=='tinyhouse' else 1)
  boxy(-75,-26,75,71,5,'db2846')
  for j in range(4):line((-70,2+16*j),(70,2+16*j),'a4132b',3)
  shape2([(-97,-16),(0,-91),(97,-16)],RED)
  for d in [-1,1]:line((d*98,-16),(0,-87),K,18);line((d*98,-16),(0,-87),W,11)
  dot(0,32,31,ink);rec(-31,33,31,71,0,ink)
  if n=='kennel':badge(0,-34,24)
  end()
 elif n=='fir':
  boxy(-12,39,12,81,3,tan)
  for j in range(3):
   x=78-14*j;y=55-37*j
   shape2([(-x,y),(0,y-75),(x,y)],pine)
   for i in (-1,1):dot(i*x*.46,y-17,7,RED if i==1 else gold,2)
  star(0,-80,23,gold)
 elif n=='starblue':badge(0,0,87+5*b)
 elif n=='chimney':
  boxy(-73,-43,73,81,3,'be4525')
  for j in range(4):
   y=-24+28*j;line((-72,y),(72,y),ink,3)
   for x in range(-59+28*(j%2),72,56):line((x,y),(x,y+26),ink,3)
  boxy(-86,-58,86,-23,3,RED);boxy(-89,-64,89,-48,6,W)
  push(-4,-62+18*a,.44,16);winter('sleigh',t,p);end()
 elif n=='teastar':
  line((-46,-80),(0,-17),K,5);line((46,-80),(0,-17),K,5);tea();badge(0,16,18)
 elif n=='tracks':
  for j in range(5):
   push(-83+42*j,22*(-1)**j+25-12*j,.04+.96*zoom(p,.1*j,.1*j+.19),63)
   for x in [-9,9]:oval(x,0,7,16,'442637')
   end()
 elif n in ('antlers','pup','happy'):
  deer=n=='antlers';push(0,8+4*b,1,4*b)
  for d in [-1,1]:
   if deer:
    for l in [((-31,-24),(-52,-87)),((-46,-61),(-79,-72)),((-40,-45),(-74,-48))]:
     for c,w in [(K,14),('884519',8)]:line((d*l[0][0],l[0][1]),(d*l[1][0],l[1][1]),c,w)
   push(52*d,-9,1,d*(42 if deer else 18));boxy(-21,-47,21,39,19,'763714');end()
  if n=='happy':boxy(-45,44,45,70,10,blue)
  dot(0,2,59,tan);oval(0,26,38,26,'ffdeb2')
  for d in [-1,1]:dot(22*d,-7,10,K,2);disk(22*d-3,-10,4,W)
  if not deer:boxy(-10,27,10,54+5*b,10,'ff7e92',2)
  dot(0,20,16,RED if deer else ink);disk(-5,14,5,W)
  if n=='happy':badge(0,69,18)
  end()
 elif n=='compass':
  dot(0,0,83,gold);dot(0,0,73,'fff6da')
  for j in range(16):line((60*sin(j*pi/8),60*cos(j*pi/8)),(70*sin(j*pi/8),70*cos(j*pi/8)),ink,3)
  push(0,0,1,355*(1-a)+4*b);shape2([(-12,0),(0,-58),(12,0)],RED,2);shape2([(-12,0),(0,58),(12,0)],bl,2);dot(0,0,8,gold,2);end()
 elif n=='horseshoe':
  h=P().moveTo(-58,-58).cubicTo(-122,119,122,119,58,-58);path(h,ink,37);path(h,'a1bde3',27)
  for d in [-1,1]:
   for x,y in [(61,-49),(66,-15),(61,21),(43,51)]:disk(x*d,y,5,ink)
 elif n in ('cookie','nibbled'):
  dot(0,0,77,'f5b451')
  for j in range(13):dot(55*sin(17*j)*cos(j),55*cos(j*11),8,'712c1d',2)
  if n=='nibbled':
   for j in range(3):disk(34+j*26,-68+j*23,24,'faf3cb')
 elif n in ('bell','collar'):
  if n=='collar':boxy(-108,-41,108,23,11,blue);badge(0,29,53)
  else:
   push(0,0,1,22*sin(10*t));dot(0,-65,15,gold);dot(0,55,20,'db7021')
   h=P().moveTo(-64,46).cubicTo(-40,6,-57,-57,0,-57).cubicTo(57,-57,40,6,64,46).close()
   path(h,gold);path(h,K,4);boxy(-73,39,73,54,7,'ff9922');label('7',0,22,48,ink);end()

def ocean(n,t,p):
 a=zoom(p,.12,.78);b=sin(t*6);cyan='52f9ff';sea='1966ba';steel='7cabc8'
 def shark():
  push(1,0,1+(.13 if n=='jaw' else 0),3*b)
  shape2([(-55,3),(-115,-35-12*b),(-102,1),(-121,37+9*b)],steel)
  shape2([(-36,-28),(-36,-77),(29,-28)],steel)
  oval(9,0,88,53,steel);oval(9,0,88,53,ink,4)
  h=P().moveTo(-65,13).quadTo(-40,47,28,47).quadTo(79,43,94,3).quadTo(27,-4,-65,13).close()
  path(h,'e9f9fe')
  dot(48,-20,13,W,3);disk(52,-20,7,ink);disk(55,-23,2,W)
  for j in range(3):line((-31+8*j,-17),(-34+8*j,-5),ink,3)
  shape2([(-33,12),(-58,58),(6,29)],steel,3)
  push(47,9,1,-6);g.scale(1,1 if n=='buffer' else .64+.52*abs(b))
  mouthpath=P().moveTo(-34,-2).lineTo(34,-2).quadTo(10,52,-34,-2).close()
  path(mouthpath,'571830');path(mouthpath,K,3)
  for i in range(5):
   x=-23+12*i;shape2([(x-6,-1),(x+6,-1),(x,9 if i in [0,4] else 15)],W,1.2)
  end();end()
 if n in ('shark','jaw','buffer'):
  push(17*sin(2*t) if n!='buffer' else 0,4*b if n!='buffer' else 0,1.05);shark();end()
  if n=='buffer':
   disk(0,0,42,'d3142345')
   for j in range(12):disk(29*cos(j*pi/6+6*t),29*sin(j*pi/6+6*t),2+j*.46,W)
 elif n in ('cloud','raining'):
  for x,y,r in [(-56,3,41),(-10,-21,52),(38,-14,36),(68,6,39)]:
   dot(x,y,r,W)
  rec(-61,-17,69,39,18,W)
  if n=='raining':
   for j in range(8):
    x=j*23-80;y=48+((t*74+j*13)%40);line((x,y),(x-5,y+9),cyan,6)
 elif n in ('wetwire','sandline','fiber','beam','armor'):
  if n in ('wetwire','sandline'):
   for j in range(12):
    x=-111+21*j;disk(x,63+6*sin(j),24,'e8ac5b')
   wire=P().moveTo(-137,-8).cubicTo(-85,82,65,-20,132,42)
   path(wire,ink,16);path(wire,'ff8035',8)
   if n=='sandline':
    for j in range(13):disk(-130+21*j,59-24*a+6*cos(j),23,'ffcf7b')
   else:
    push(-74+126*a,-39+6*b,.43);shark();end()
  else:
   boxy(-126,-52,-41,52,9,'193766');boxy(-66,-42,-4,42,7,steel)
   for j in range(4):line((-60+13*j,-39),(-48+13*j,37),'dcfbff',3)
   boxy(-15,-32,42,32,4,'f78628')
   for j in range(4):
    y=-18+12*j;line((32,y),(124,y+(j-2)*12),K,8);line((32,y),(124,y+(j-2)*12),cyan,4)
    f=(t*1.8+.23*j)%1;star(32+92*f,y+f*(j-2)*12,9,W)
 elif n=='anchor':
  push(0,22*a-22,1,9*b)
  for c,w in [(K,20),(steel,12)]:
   line((0,-48),(0,62),c,w);line((-38,-23),(38,-23),c,w)
   path(P().moveTo(-68,11).quadTo(-56,54,0,67).quadTo(58,54,68,11),c,w)
  dot(0,-65,20,steel);dot(0,-65,8,sea,3)
  for d in [-1,1]:shape2([(d*92,28),(d*73,-6),(d*45,18)],steel,3)
  end()
 elif n in ('routes','detour'):
  boxy(-138,-86,138,86,12,bl)
  for j in [-1,1]:
   pts=[(-102,0),(-55,49*j),(52,49*j),(102,0)]
   for x,y in zip(pts,pts[1:]):line(x,y,cyan if j==1 or n=='routes' else RED,6)
   if j==-1 and n=='detour':
    for d in (-1,1):line((-13,-49-14*d),(13,-49+14*d),W,7)
   else:
    for k in range(3 if n=='routes' else 7):
     f=(.77*t+k*(.34 if n=='routes' else .11))%1
     dot(-102+204*f,j*49*min(1,f*4.34,(1-f)*4.08),7,gold,2)
  for x in [-102,102]:dot(x,0,17,W)
 elif n=='satellite':
  push(0,3*b,1,-24+8*b)
  for x in [-76,76]:
   boxy(x-39,-26,x+39,26,3,bl)
   for j in range(4):line((x-30+j*20,-24),(x-30+j*20,24),cyan,2)
   line((x-37,0),(x+37,0),cyan,2)
  boxy(-33,-41,33,42,3,gold);dot(0,0,19,ink)
  h=P().moveTo(-39,-67).quadTo(0,-10,39,-67).close();path(h,W);path(h,ink,4);line((0,-50),(0,-82),ink,6);dot(0,-83,8,RED);end()

def pizza_shop(n,t,p):
 a=zoom(p,.12,.7);hot='ff592a';mint='19cd91';navy='102648'
 if n=='slice':
  push(0,0,1,6*sin(3*t));shape2([(-87,-55),(0,86),(87,-55)],'ffdf57')
  arc=P().moveTo(-85,-55).quadTo(0,-95,85,-55)
  path(arc,ink,29);path(arc,'ef8b2a',21)
  for x,y in [(-38,-30),(22,-32),(1,14)]:dot(x,y,15,'dc272a',2)
  end()
 elif n in ('million','coupon','oldbill','bid'):
  if n=='bid':
   line((0,18),(0,87),K,21);line((0,18),(0,87),'bb732c',13)
   boxy(-85,-77,85,32,18,RED)
   label(('1','5','10','1M')[min(3,int(p*4))],0,-3,55)
  else:
   boxy(-119,-55,119,55,8,mint if n!='oldbill' else 'c5b17e')
   rec(-109,-45,109,45,5,navy)
   if n!='oldbill':
    label('1,000,000' if n=='million' else '1',0,4,34,gold)
    label('PIZZA POINTS' if n=='million' else 'SLICE',0,31,19,W)
   else:
    label('$',0,22,64,gold)
    shape2([(38,-58),(5,-10),(27,-16),(12,42),(63,-22),(37,-15),(59,-57)],'fff4ca',2)
 elif n=='print':
  boxy(-72,-83,72,-19,6,W);boxy(-109,-38,109,50,12,'439cef')
  rec(-86,-19,86,2,5,ink);dot(86,23,10,gold,3)
  push(-5,16+46*a,.61,7*a);pizza_shop('million',t,p);end()
 elif n=='bank':
  boxy(-67,-64,67,85,21,'d8ffff');boxy(-71,-77,71,-50,5,navy)
  for j in range(8):dollar(31*(-1)**j,62-23*(j//2)-121*(1-zoom(p,j*.07,.25+j*.07)),1.1)
  rec(-58,-42,-49,58,4,'adffffff')
 elif n in ('oven','oven2'):
  if n=='oven2':
   for d in [-1,1]:push(62*d,0,.59);pizza_shop('oven',t,p);end()
  else:
   boxy(-91,-80,91,79,12,'dadcec');boxy(-79,-31,79,65,7,navy)
   for x in [-56,0,56]:dot(x,-54,12,ink);line((x,-55),(x+7*a,-62),W,3)
   for j in range(8):dot(-60+j*17,48,9+3*sin(17*t+j),hot,1)
   line((-71,24),(71,24),'adc7d6',5)
   push(0,2,.62);g.scale(1,.3);special('pizza',t,p);end()
 elif n=='flour':
  shape2([(-71,76),(-67,-30),(-45,-68),(49,-68),(68,-29),(73,76)],'fff0d1')
  boxy(-58,-83,58,-62,3,RED);boxy(-63,-24,62,31,4,bl,2);label('FLOUR',0,13,29)
 elif n=='basket':
  push(-41,-38,.7,-22);bread(0,0);end()
  push(25,-47,.51,24);pizza_shop('flour',t,p);end()
  shape2([(-111,-20),(111,-20),(84,70),(-84,70)],hot)
  for x in range(-64,70,32):line((x,2),(x,50),gold,10)
  for x in [-83,83]:line((x,-16),(0,-78),K,12);line((x,-16),(0,-78),'bcddee',6)
 elif n=='scales':
  boxy(-15,-45,15,72,6,navy);boxy(-72,62,72,78,7,navy)
  push(0,-38,1,17-34*a);line((-98,0),(98,0),ink,11);dot(0,0,11,gold)
  for d in (-1,1):
   push(d*78,0,1,34*a-17);line((0,0),(0,54),ink,5)
   shape2([(-41,45),(41,45),(22,67),(-22,67)],gold);end()
  end()
 elif n in ('twenty','flat'):
  boxy(-128,-68,128,68,10,navy)
  label('$10  /  $12' if n=='twenty' else '$12  /  $12',0,-15,31)
  label('+20%' if n=='twenty' else '0%',0,43,48,gold)

def customs(n,t,p):
 a=zoom(p,.12,.7);navy='192851';green='00bf8e';blue='2a92fa'
 if n in ('mug','nohandle'):
  if n=='mug':
   dot(63,-6,39,RED);dot(63,-6,25,'ffe6b4')
  boxy(-78,-61,62,74,17,W)
  rec(-75,-29,59,37,0,RED);rec(-75,-29,-10,37,0,bl)
  for j in range(3):
   for i in range(3):star(-63+20*i,-17+20*j,7,W)
   line((-8,-16+j*22),(57,-16+j*22),W,7)
  oval(-8,-61,70,16,ink);oval(-8,-61,65,12,'9ac5ed')
  line((-62,54),(14,54),'c4defd',6)
 elif n=='base':
  dot(0,0,90,W);dot(0,0,70,'d2eafc',3);label('MADE IN',0,-5,22,navy);label('CHINA',0,26,27,RED)
 elif n in ('duty','report'):
  boxy(-86,-85,86,85,5,'fffbe8')
  for j in range(4):line((-69,1+j*17),(67,1+j*17),'afc4d9',4)
  label('EXAMPLE' if n=='duty' else 'USITC',0,-51,23,navy)
  label('DUTY' if n=='duty' else '2018–2021',0,-19,23,blue)
  push(10,34,.33+.67*a+.12*sin(pi*a),-13);boxy(-61,-26,61,26,3,RED)
  label('20%' if n=='duty' else 'IMPORTS',0,10,30 if n=='duty' else 19);end()
 elif n=='shop':
  boxy(-91,-63,91,75,4,'ffcf54');boxy(20,-14,64,75,3,navy);dot(52,33,4,gold,2)
  boxy(-74,-14,7,58,3,blue);push(-33,20,.32);customs('mug',t,p);end()
  for j in range(9):
   x=-108+j*24;boxy(x,-65,x+24,-22+4*sin(6*t+j),6,RED if j%2 else W,2)
 elif n in ('nine','eleven','landed','math9'):
  boxy(-126,-65,126,65,9,navy)
  label({'nine':'VALUE','eleven':'PRICE','landed':'VALUE + DUTY','math9':'20%  ×  $9'}[n],0,-12,24,W)
  label({'nine':'$9','eleven':'$11','landed':'$10.80','math9':'$1.80'}[n],0,40,44,gold)

def gps_props(n,t,p):
 a=zoom(p,.16,.74)
 if n in ('misplaced','rightpin','savedpin'):
  boxy(-136,-93,136,93,9,'102249')
  rec(-126,-82,126,82,4,'32c5fc')
  shape2([(-126,-82),(6,-82),(1,-12),(-27,29),(-11,82),(-126,82)],'7dd74a',2)
  line((-121,-19),(-25,-19),W,9);line((-55,-67),(-55,71),W,9)
  push(-83,-40,.29);winter('house',t,p);end()
  disk(-65,9,16+7*sin(6*t),'559576ff');dot(-65,9,9,'134bec',2)
  if n=='misplaced':
   push(73,50,.32);ocean('shark',t,p);end()
  x=71 if n=='misplaced' else 71-151*a if n=='rightpin' else -80
  push(x,-26+6*sin(t*5)-21*sin(a*pi))
  shape2([(-20,-2),(0,37),(20,-2)],RED,2);dot(0,-12,23,RED,2);disk(0,-12,10,W);end()
 elif n in ('four','bounce'):
  if n=='four':
   for i in range(4):
    x=i*73-108;y=-54+9*sin(t+i)
    push(x,y,.28);ocean('satellite',t,p);end()
    line((x,y+17),(0,42),'ceffffff',3)
    k=(t*1.6+i*.22)%1;star(x*(1-k),(y+17)*(1-k)+42*k,8,gold)
   push(0,48,.4);winter('snowphone',t,p);end()
  else:
   for i in [-1,1]:
    x=i*94;boxy(x-27,-54,x+27,81,3,'273766')
    for j in range(4):
     for k in [-1,1]:rec(x+k*11-5,23*j-39,x+k*11+5,23*j-27,1,gold)
   push(-33,-68,.3);ocean('satellite',t,p);end()
   line((-33,-68),(69,-25),RED,5);line((69,-25),(0,55),RED,5);line((-33,-68),(0,55),W,3)
   push(0,53,.36);winter('snowphone',t,p);end()

def silicon(n,t,p):
 a=zoom(p,.16,.76);cyan='32f6de';navy='102346';silver='c4e4f5'
 if n=='chip':
  for j in range(8):
   for d in [-1,1]:
    x=-50+j*14
    for i in [0,90]:push(0,0,1,i);boxy(x-4,54*d-22,x+4,54*d+22,1,gold,2);end()
  boxy(-63,-63,63,63,8,'284578');boxy(-51,-51,51,51,5,navy)
  for d in [-1,1]:
   for j in range(5):
    y=-32+j*16;line((d*44,y),(d*(21+5*sin(j)),y),cyan,3);disk(d*21,y,4,cyan)
  rec(-12,-42,12,42,5,'00aa99');star(0,0,10,W)
 elif n in ('wafer','diegrid','badsquare'):
  dot(0,0,91,navy);disk(0,0,85,lin((-70,-66),(65,70),'7a75ff',cyan,'fee1fe','6397ff','ab80ff'))
  if n!='wafer':
   for i in range(-3,4):
    for j in range(-3,4):
     if i*i+j*j>12:continue
     x=i*22;y=j*22;bad=n=='badsquare' and (i,j)==(2,0)
     rec(x-10,y-10,x+10,y+10,1,RED if bad else navy)
     rec(x-6,y-6,x+6,y+6,1,W if bad else '499abc')
   if n=='badsquare' and p>.72:disk(44,0,16+2*sin(13*t),gold,4)
 elif n=='maskplate':
  boxy(-89,-83,89,83,5,navy)
  for i in [0,90,180,270]:
   push(0,0,1,i)
   for j in range(4):line((-70,-70+j*16),(-22,-70+j*16),gold,6);line((-22,-70+j*16),(-22,-59+j*16),cyan,5)
   end()
  boxy(-14,-14,14,14,2,RED)
 elif n=='lens':
  poly([(-77,-72),(78,-72),(10,63),(-14,63)],'9967ffff')
  oval(0,59,84,20,navy);oval(0,55,78,14,cyan)
  boxy(-86,-77,86,-57,3,navy)
  for x in range(-61,65,25):rec(x-6,-76,x+6,-58,0,gold)
  oval(0,-3,75,17,'42bcff');oval(0,-3,75,17,ink,4);oval(-10,-8,38,5,W)
  star(0,53,15+6*sin(t*8),W)
 elif n in ('layers','shifted'):
  for j in range(4):
   y=47-30*j-18*(1-a);x=(49*a if n=='shifted' and j==3 else 0)
   push(x,y)
   shape2([(-96,0),(0,-31),(96,0),(0,32)],['174b81','17b598','1275ef',navy][j])
   for k in (-27,0,27):line((-31+k,-9+k*.32),(32+k,11+k*.32),gold,4)
   end()
 elif n=='crumb':
  push(0,36,.59);silicon('wafer',t,p);end()
  for j in range(7):dot(36*sin(7*j),-88+121*zoom(p,.08*j,.08*j+.43),5+j%4,'ad703a',2)
 elif n=='cleanhood':
  dot(0,0,84,W);boxy(-67,-33,67,21,19,navy);rec(-53,-23,53,8,13,'20caff')
  for j in range(3):line((-28,37+8*j),(28,37+8*j),'3978ab',3)

def ferry(t,light=False):
 push(0,3*sin(t*4),1,4*sin(t*3))
 boxy(-48,-42,53,0,6,'fff9d7')
 line((-29,-40),(-29,-71),K,5)
 shape2([(-29,-71),(1,-62),(-29,-54)],'ffdf34',3)
 for x in range(-37,47,19):boxy(x-6,-32,x+6,-16,2,gold if light else bl,2)
 shape2([(-83,-6),(90,-6),(66,34),(-57,34)],'ffb524')
 rec(-54,1,54,26,3,ink);label('FERRY  7',0,21,21)
 end()
 for j in range(2):
  for l in range(-3,4):
   x=30*l+8*sin(4*t+j);y=36+16*j+4*cos(l+t*4)
   path(P().moveTo(x-15,y).quadTo(x,y+12,x+15,y),'07387d',10)
   path(P().moveTo(x-15,y).quadTo(x,y+12,x+15,y),'6deeff',5)
def war(n,t,p):
 mint='55ffbc';hot='ff5035'
 if n=='standdown':
  shadow(0,64,99)
  push(-5,36*sm(p),1,-31+31*sm(p));rifle();end()
  push(29,-8-72*sm(p),.16+.48*sm(p),-14);war('dove',t,p);end()
 elif n in ('war','attack','darkcity','sunrise'):
  push();g.clipRRect(s.RRect.MakeRectXY(R(-120,-85,120,85),12,12),doAntiAlias=True)
  dawn=n=='sunrise'
  rec(-121,-86,121,86,0,lin((0,-85),(0,85),'0857aa' if dawn else '191536','ffb45b' if dawn else 'a6314c','ff8038'))
  if dawn:disk(33,40-53*sm(p),37,'fff098')
  if n in ('war','attack'):
   for j in range(3):
    u=clip((p-.17*j)/.48);x=-71+69*j
    disk(x,37,54*sin(pi*u),'ff9014');disk(x,37,44*sin(pi*u),'fff69c')
    for l in range(8):
     disk(x+9*sin(j+4*l+t*3),32-u*l*13,17*u+5,'d5413551')
    for l in range(8):disk(x+53*u*sin(7*l),30-78*u*abs(cos(7*l))+u*u*24,2,gold)
  for j in range(15):
   x=-123+17*j;top=6+int(23*sin(j*42))
   rec(x,top,x+17,90,1,'18162d')
   for l in range(4):
    if dawn or p<.31 or (n!='darkcity' and (j+l)%3):rec(x+4,top+6+11*l,x+10,top+11+11*l,0,gold)
  if n=='war':
   push(0,-25,1+.09*sm(p),-5)
   boxy(-110,-42,110,19,3,'bd1231')
   label('WWIII',0,7,59);boxy(-75,14,75,42,3,ink,2);label('FICTION',0,35,21,gold);end()
  end();rec(-120,-85,120,85,12,K,5)
 elif n in ('sos','ferry','safe'):
  if n=='sos':
   for j in range(3):disk(0,0,(30+(t*42+j*25)%75),'94ffffde',3)
  ferry(t,n=='safe')
  if n!='ferry':
   push(44,-64,1,-5);boxy(-41,-17,41,17,7,RED if n=='sos' else '00866a');label('SOS' if n=='sos' else 'SAFE',0,9,24);end()
 elif n in ('radar','ghost','clear'):
  dot(0,0,90,ink);dot(0,0,79,'003f46',3)
  for r in (22,47,70):disk(0,0,r,'369c8e',1)
  for j in range(12):push(0,0,1,j*30);line((0,-78),(0,-68),mint,1);end()
  for j in range(20):
   push(0,0,1,t*142-j*2);line((0,0),(0,-73),'265affaa',3);end()
  for x,y in [(-32,-28),(28,38),(42,-13)][:0 if n=='clear' else 3]:
   for delta in ([0,11] if n=='ghost' else [0]):
    disk(x+delta,y,5,gold if delta else hot)
    disk(x+delta,y,8+5*abs(sin(5*t)),gold if delta else hot,2)
 elif n in ('hotline','dead','agreed'):
  for j in range(3):
   disk(0,0,54+(22*j+40*t)%59,'98fffcd6',3)
  push(0,0,1,-25+7*sin(33*t) if n=='hotline' else -33)
  boxy(-82,-18,82,14,15,RED if n!='agreed' else '29cd82')
  for h in (-1,1):boxy(h*61-24,-16,h*61+24,40,13,RED if n!='agreed' else '29cd82')
  line((-55,-10),(55,-10),'ffffd2',4);end()
  if n=='dead':
   for j in [-1,1]:
    line((-32,j*32),(32,-j*32),K,16);line((-32,j*32),(32,-j*32),gold,9)
 elif n in ('first','second','replay','live'):
  boxy(-112,-70,112,70,11,ink)
  rec(-102,-60,102,60,5,'152c46')
  if n in ('replay','live'):
   push(0,6,.71);ferry(t);end()
   for y in range(-57,60,6):line((-101,y),(101,y),'32ffffff',1)
   boxy(-94,-56,-5,-29,4,RED if n=='live' else bl,2)
   label(n.upper(),-50,-36,17)
  else:
   label('04:12' if n=='first' else '04:23',0,5,58,hot if n=='second' else mint)
   label('UTC',0,38,22)
  line((-94,51),(92,51),'7491a6',4);disk(-94+186*(1-p if n=='replay' else p),51,5,RED)
 elif n in ('paperbird','dove'):
  push(0,-11*sin(6*t),1,7*sin(4*t))
  shape2([(-99,-8),(96,-34),(-39,46),(-30,10)],'f6fafb')
  shape2([(-39,46),(-10,15),(96,-34),(-30,10)],'acc7dc')
  shape2([(-6,7),(-65,-36-33*sin(7*t)),(48,-21)],W)
  if n=='dove':
   line((69,-21),(102,5),'0d613d',4)
   for j in range(3):oval(76+j*9,-20+9*j,6,10,'47d649')
  end()
 elif n in ('siren','greenlight'):
  c=hot if n=='siren' else mint
  for j in [-1,1]:
   for h in [-1,0,1]:
    push(0,0,1,h*24);line((j*67,0),(j*(89+15*sin(t*12)),0),c,8);end()
  boxy(-54,-66,54,50,43,'8c1c3c' if n=='siren' else '00866a')
  disk(28*sin(t*10),-12,24,c);oval(27*sin(t*10),-19,12,14,W)
  boxy(-71,32,71,62,8,ink);line((-50,46),(50,46),c,5)
 elif n=='flagzoom':
  line((-64,79),(-64,-29),K,10);line((-64,-29),(-79,-75),K,10)
  dot(-79,-76,9,gold)
  u=sm(abs(cos(pi*p)))
  push(-73,-64,.28+.72*u)
  shape2([(0,0),(76,11),(156,-7+9*sin(2*pi*p)),(139,44),(157,93),(78,106),(0,90)],gold)
  shape2([(0,0),(75,11),(79,106),(14,93)],'ff9a16',2)
  label('7',111,68,60,ink);end()
 elif n=='lamps':
  for j in (-1,0,1):
   push(j*73,6*abs(j),.83 if j else 1)
   disk(0,0,100,rad(0,0,100,'dffff758','00fff45b'))
   oval(0,-32,26,42,K,5)
   boxy(-27,-34,27,44,15,'fff4a6' if sin(6*t+j)>-.5 else 'ed8127')
   for h in (-1,1):
    boxy(-35,40*h-9,35,40*h+9,5,bl);line((h*20,-34),(h*20,34),K,3)
   disk(0,7,11,W);end()
 elif n=='world':
  dot(0,0,91,bl)
  for j in [-2,-1,0,1,2]:line((-69,27*j),(69,27*j),'589edd',2)
  for j in [-1,1]:oval(0,0,44 if j==1 else 75,90,'589edd',3)
  shape2([(-71,-38),(-28,-61),(-9,-12),(-31,7),(-27,66),(-54,36),(-47,3)],'61d887',2)
  shape2([(7,-27),(40,-51),(72,-35),(50,-6),(23,49),(2,15),(22,-7)],'66de88',2)
  for j in range(3):star(45*cos(j*2),46*sin(j*2),12+7*sin(t*6+j),hot)
 elif n in ('signed','papers'):
  for j in (range(5) if n=='papers' else [0]):
   push(2*j,-3*j,1,6*j-9)
   boxy(-65,-75,65,84,4,'fff6d7')
   label('TRUCE',0,-42,24,ink)
   for y in range(-24,54 if n=='papers' else -10,14):line((-47,y),(47,y),bl,4)
   if n=='signed':
    label('11 MIN',0,17,23,ink)
    path(P().moveTo(-46,54).quadTo(-8,0,-30,56).quadTo(15,22,46,51),bl,3)
    if p>.44:
     dot(35,53,21,RED);star(35,53,14,gold)
   end()
 elif n=='pauseclock':
  boxy(-109,-52,109,52,13,'3c425b')
  boxy(-96,-38,96,38,6,ink)
  label('11:00',0,19,53,mint)
  boxy(-24,-65,24,-51,5,RED)
 elif n=='cello':
  push(0,0,1,23+6*sin(4*t))
  line((0,65),(0,104),K,4)
  dot(0,33,43,'bf5720');dot(0,-12,33,'d16224')
  rec(-17,-8,17,30,2,'cf6425');boxy(-6,-94,6,40,4,'5b271c')
  for j in (-1,1):
   line((j*3,46),(j*3,-86),'ffe899',1)
   dot(j*11,-77+j*7,6,'693828',2)
   path(P().moveTo(j*16,38).cubicTo(j*34,30,j*10,19,j*21,12),ink,4)
  line((-52+16*sin(6*t),2),(65+16*sin(6*t),34),K,5)
  end()
 elif n=='chime':
  for j in (-1,1):
   push(j*54,4,.55);winter('bell',t+j*.33,p);end()
 elif n in ('homeward','nighttrain','rescue'):
  push();g.clipRRect(s.RRect.MakeRectXY(R(-154,-96,154,96),12,12),doAntiAlias=True)
  day=n=='homeward'
  rec(-155,-96,155,96,0,lin((0,-96),(0,64),'71cffa' if day else '0e153b','ffae50' if day else '8e4671'))
  disk(73,-18-35*p,29,'fff6b7')
  for j in range(16):
   x=(j*31-p*83)%435-189;y=5-15*cos(j)
   rec(x,y,x+25,80,0,'504266')
   for k in range(3):rec(x+4,y+6+k*9,x+9,y+10+k*9,0,gold)
  rec(-154,35,155,97,0,'135896')
  for j in range(16):
   x=(j*33-t*31)%321-164;line((x,42+3*j),(x+22,42+3*j),'699fe8',2)
  if n=='rescue':
   push(-129+210*sm(p),36,.76);ferry(t,True);end()
   for j in range(3):boxy(110+14*j,30,119+14*j,86,1,'643316',2)
  else:
   for x in [-125,-28,69]:rec(x,52,x+8,100,0,ink)
   rec(-155,45,155,55,0,ink)
   push(-176+335*sm(p),14,.61);train();push(-278,0);train();end();end()
   if day:
    push(-94+128*p,-39-9*sin(pi*p),.35);war('dove',t,p);end()
  end();rec(-154,-96,154,96,12,K,5)
def obj(n,t,p):
 from timeline import lib
 if n in lib["war"].split():return war(n,t,p)
 if n in lib["silicon"].split():return silicon(n,t,p)
 if n in lib["gps"].split():return gps_props(n,t,p)
 if n in lib["customs"].split():return customs(n,t,p)
 if n in lib["food"].split() or n=="slice":return pizza_shop(n,t,p)
 if n in lib["ocean"].split():return ocean(n,t,p)
 if n in lib["winter"].split():return winter(n,t,p)
 if n in lib["extra"].split():return economy(n,t,p)
 if n in lib["props"].split():return special(n,t,p)
 w=t*5
 if n=='bucket':
  shape2([(-69,-58),(69,-58),(57,71),(-57,71)],'e9faff')
  oval(0,-58,69,15,RED);oval(0,-58,69,15,K,4)
  for x in [-48,-25,32,47]:line((x,-52),(x,-12+30*sin(x)),RED,14)
  leaf(0,20,.56)
 elif n=='eraser':er()
 elif n=='hat':push(0,70);sombrero();end()
 elif n in ['case','curve','loop','queue','knot','tired','nod','wake','hug','rail','whiskers']:noodle(t,n,p)
 elif n=='dust':
  for i in range(10):
   push(i*17-77,sin(i*8)*24,1,i*49+sin(w)*7);boxy(-9,-4,10,4,3,K if i%3 else RED,1);end()
  for x in [-10,10]:oval(x,-9,10,2+11*zoom(p,.45,.6),W);oval(x,-9,10,2+11*zoom(p,.45,.6),K,3)
 elif n in ['boat','flip','spray','ship','sail']:
  push(0,0,1,(180-180*zoom(p,.17,.70) if n=='flip' else 0)+sin(w)*6)
  if n in ['ship','sail']:push(0,-21,.62);noodle(t,'boat');end()
  boat();end()
 elif n in ['tea','spoon']:
  if n=='tea':
   tea()
   for b in [-1,1]:
    path(P().moveTo(b*16,-60).cubicTo(20*b+10*sin(w),-70,16*b-9*sin(w),-77,16*b,-92),'aeffffff',4)
  else:
   push(0,0,1,35+sin(w)*13);line((0,71),(0,-48),K,19);line((0,71),(0,-48),'d4efff',11);oval(0,-54,31,42,'e8f6ff');oval(0,-54,31,42,K,4);oval(4,-55,20,29,'93c3e1');end()
 elif n in ['picture','blank','escape']:
  boxy(-128,-92,128,92,4,'b36726');boxy(-124,-88,124,83,4,gold)
  boxy(-101,-69,101,65,1,'fff3df')
  for x in (-114,114):
   for y in (-79,77):dot(x,y,7,'f58333',2)
  if n!='blank':
   q=zoom(p,.25,.74) if n=='escape' else 0
   push(q*420,4-70*sin(q*pi),.68+q*.3);noodle(t,'curve' if not q else 'run');end()
 elif n=='rope':
  for x in [-109,109]:
   line((x,53),(x,-20),K,16);line((x,50),(x,-25),gold,9);dot(x,-29,13,gold);boxy(x-22,47,x+22,58,5,gold)
  path(P().moveTo(-101,-20).quadTo(0,76,101,-20),K,20)
  path(P().moveTo(-101,-20).quadTo(0,76,101,-20),RED,13)
  for i in [-10,10]:dot(i,18,8,W,3)
 elif n in ['clock','spin','alarm','clockline']:
  clock(t,n=='spin')
  if n in ['clockline','spin']:
   push(0,0,.53,w*57 if n=='spin' else 4*sin(w));noodle(t,'case');end()
  if n=='alarm':
   for i in [-1,1]:alarm(i*106,-40,i,1.1)
 elif n=='ticket':
  boxy(-108,-50,108,50,7,'fff0bb')
  for i in range(6):line((57,-42+15*i),(57,-35+15*i),K,3)
  push(-19,-4,.46);train();end()
  for i in range(6):line((69+i*5,-27),(69+i*5,27),K,2+i%2)
 elif n in ['rush','train']:train()
 elif n in ['surf','wave','doze']:
  push(0,14,1,9*sin(w))
  oval(0,24,122,21,RED);oval(0,24,122,21,K,4);line((-94,28),(87,28),W,6)
  push(-2,1,.83);noodle(t,n);end();end()
 elif n=='shade':umbrella();push(10,32,.84);glasses();end()
 elif n=='open':
  push(0,0,.1+1.13*zoom(p,.16,.44)+.13*sin(14*p),30*(1-p));umbrella();end()
 elif n=='net':
  push(0,0,1,-24+sin(w)*16);line((-93,81),(0,-8),K,18);line((-93,81),(0,-8),'c47738',10)
  shape2([(-25,-55),(86,25),(98,-78),(42,-92)],'b6efffff')
  for j in range(4):line((-16+j*27,-56+j*21),(51+j*14,-88+j*7),'3e6683',3)
  push(29,-16,1,35);oval(0,0,70,23,'77ffffff');oval(0,0,70,23,K,6);end();end()
 elif n in ['postcard','tag']:
  beach()
  if n=='postcard':push(35,15,.46);noodle(t,'doze');end()
  else:dot(-89,-57,6,W,2);path(P().moveTo(-89,-57).quadTo(-141,-100,-130,-14),K,4)
 elif n=='calendar':
  boxy(-91,-71,91,78,7,'fffdf1');boxy(-91,-71,91,-38,5,RED)
  for x in [-54,54]:boxy(x-6,-81,x+6,-55,5,'d9e7f7')
  for i in range(15):
   x=-62+i%5*31;y=-16+i//5*33
   boxy(x-12,y-12,x+12,y+12,2,'e0ebea',1)
   if i<=p*27 or p>.58:
    for j in [-1,1]:line((x+10*j,y-10),(x-10*j,y+10),RED,4)
 elif n=='phone':
  boxy(-48,-86,48,86,12,'3b3152',6);boxy(-40,-73,40,71,6,'429bea',2)
  push(0,-13,.32);body(caller);end()
  for i in [-1,1]:dot(i*19,47,11,RED if i<0 else '41ec72',2);alarm(i*63,-8,i,.66+.2*sin(28*t))
 elif n in ['pencil','tip']:pencil()
 elif n=='tape':
  boxy(-117,-28,108,28,3,gold)
  for j in range(21):line((-109+10*j,-27),(-109+j*10,-6+12*(j%2)),K,3)
  boxy(31,-49,119,40,14,'fe5832');dot(75,-5,24,ink)
 elif n in ['dots','shift']:
  for i in range(9):
   h=(i%2*2-1)*sin(w) if n=='shift' else 0
   dot((i-4)*30,10*sin(i)-23*h,12,K if h<.05 else W,3)
   if h<0:
    for b in (-4,4):oval((i-4)*30+b,10*sin(i)-23*h,2.6,4,W)
def bursts(x,y,t,sz=1):
 for i in range(12):
  a=i*2.4;v=(t*1.27+i*.127)%1
  push(x+cos(a)*sz*(183+175*v),y+sin(a)*sz*(167+94*v),sin(pi*v)*sz,i*78+32*t)
  if i%2:star(0,0,29,gold);star(0,0,20,W)
  else:fx(0,0,.83)
  end()
def rays(x,y,t):
 rng=random.Random(7)
 for i in range(50):
  push(x,y,1,rng.random()*360)
  poly([(rng.randrange(425,860)+85*sin(30*t+i),0),(1420,11),(1420,-11)],'80ffffff');end()
@lru_cache(None)
def geo_layout():
 return json.load(open('layout.json'))
def render(f,q,portrait=False):
 global g,length,tall,reaction,caller
 t=f/F;d=(f-q['start'])/F;length=(q['stop']-q['start'])/F;p=d/length
 tall=False;i=q['scene'];k=q['k'];sc=scenes[i];who=q['actor'];mood=q['mood'];v=q['view'];n=q['prop']
 reaction=(k+3*i)%5
 a,b=sc['pair']
 caller=a if who==b else b
 surface=s.Surface(1920,1080);g=surface.getCanvas()
 layout=geo_layout()
 if v!='item':a,b=layout['order']
 z=1+.054*sm(p if k%3!=1 else 1-p)
 wob=sin(d*72)*exp(-8*d)*10 if mood=='!' else 0
 def stage(key,x,y,z):
  push(x+wob,y,z)
  g.drawImage(load(key),-1500,-950,s.SamplingOptions(s.FilterMode.kLinear))
 def play(c,x,y,r,side):
  talk=c==who
  quiet=['?','-','+','?','-'][reaction] if mood=='+' else ['?','-','?','!','-'][reaction]
  actor(c,x,y,r,side,mood if talk else quiet,t,d,talk,q.get("hand","") if talk else "")
 def show(x,y,mag):
  push(x,y+10*sin(3*t),mag*(.915+.085*sm(p)+.13*sin(pi*clip(d/.31))),3*sin(t*2))
  obj(n,t,p);end()
 if v=='pair':
  if 'both' in layout:
   north=set(sc['pair'])==set('UC')
   stage('both',(731 if north else 960)+(p-.5)*48,581 if north else 549,z)
   for c in (a,b):
    x,y,r=layout['both'][c]
    play(c,x,y,r,1 if x<0 else -1)
   end()
   show(1440,505,2.05) if north else show(960,904,1.43)
  else:
   split=960+(1 if who==a else -1)*(50+37*sm(p))
   for c,l,r,sign in [(a,0,split,1),(b,split,1920,-1)]:
    push();g.clipRect(R(l,0,r,1080))
    stage('land'+c,(l+r)/2-sign*20,616 if c==who else 569,z if c==who else .97)
    play(c,0,0,layout[c],sign);end();end()
   line((split,0),(split,1080),K,16);line((split,0),(split,1080),W,6)
   show(split,777,1.78)
 elif v=='item':
  stage('land'+a,966+98*(p-.5),558,z*.86);end()
  rec(0,0,1920,1080,0,rad(960,540,1120,'71222b55','cf0b1035'))
  for j in range(22):
   push(960,540,1,j*360/22+5*t)
   poly([(480,0),(1220,67),(1220,-67)],'20ffffff');end()
  show(960,538,3.8)
 else:
  sign=1 if who==a else -1
  close=v=='solo' and not q.get('hand')
  mag=1.21 if layout[who]<140 else ((1.09 if layout[who]<185 else 1.0) if close else .968)
  x=960-sign*((232 if close else 383)+45*sm(p))
  stage('land'+who,x,628 if layout[who]>180 else 562,z*mag)
  play(who,0,0,layout[who],sign);end()
  if q.get('hand'):show(960+sign*501,467+60*sin(k*3.2),1.88)
  else:show(960+sign*(399 if close else 388),514+71*sin(k*3.2),1.53 if close else (3.38 if n=="war" else 2.84))
 return surface
def frames(i,port):
 for q in scenes[i]['shots']:
  for f in range(q['start'],q['stop']):yield render(f,q,port)
def draw(i,port=False):
 import time
 start=time.time();Path('build').mkdir(exist_ok=True)
 name=f'build/{i:02d}'+('v' if port else '')+'.mp4'
 cmd=['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1080x1920' if port else '1920x1080','-r',str(F),'-i','-','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-threads','2','-preset','veryfast','-crf','17','-g','96',name]
 with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
  for j,surf in enumerate(frames(i,port)):
   proc.stdin.write(surf.makeImageSnapshot().tobytes())
  proc.stdin.close();assert proc.wait()==0
 print(name,j+1,round(time.time()-start,1),flush=True)
def grid(port):
 for i,sc in enumerate(scenes):
  if port and i not in dict(shorts):continue
  w,h=(135,240) if port else (304,171)
  grid=Image.new('RGB',(w*5,h*3))
  for k,q in enumerate(sc['shots']):
   f=int(q['start']*.51+q['stop']*.49)
   img=render(f,q,port).makeImageSnapshot()
   grid.paste(Image.fromarray(img.toarray(colorType=s.ColorType.kRGBA_8888_ColorType)).resize((w,h)),(k%5*w,k//5*h))
  grid.save(f'build/g{i}{"v" if port else ""}.jpg',quality=89)
if __name__=='__main__':
 Path('build').mkdir(exist_ok=True)
 for arg in sys.argv[1:]:
  if arg=='grid':grid(False);grid(True)
  else:draw(int(arg.rstrip('v')),arg.endswith('v'))
