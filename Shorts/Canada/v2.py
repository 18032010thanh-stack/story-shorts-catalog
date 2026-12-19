"""Two approval mixes. Only executed on a GitHub-hosted runner."""
import pilot as old
from pilot import *
from shapely.geometry import shape as geom,Point
from shapely.affinity import affine_transform
from shapely.ops import polylabel
from scipy import signal
import hashlib
base=here/'picture.mp4'
Y='ffcf36'; AQUA='90fbff'
def canvas(surf):
 global g
 old.canvas(surf);g=old.g
def world():
 global UK
 surf=s.Surface(4160,2620);canvas(surf);g.scale(2,2);g.translate(220,150)
 rec(-220,-150,1860,1160,0,lin((0,0),(0,1000),'4b708d','657e99','415979'))
 for x in range(-180,1820,110):
  for y in range(-60,1150,96):
   for j in range(3):
    u=x+j*10+17*sin(.2*y);path(P().moveTo(u,y).quadTo(u+5,y+4,u+10,y),'13ffffff',1.5)
 lands={};paths=[]
 for f in json.load(open('map.json'))['features']:
  name=f['properties']['ADM0_A3'];d=f['geometry']
  if not d:continue
  p=P();p.setFillType(s.PathFillType.kEvenOdd)
  for part in d['coordinates'] if d['type']=='MultiPolygon' else [d['coordinates']]:
   for ring in part:
    if max(i for i,j in ring)<-152 or min(i for i,j in ring)>48:continue
    p.addPoly([(270+(i+102)*10.6,523-(j-49)*15.3) for i,j in ring],True)
  if not p.isEmpty():paths.append((name,p))
  if name in ['CAN','USA','GBR']:lands[name]=affine_transform(geom(d),[10.6,0,0,-15.3,1351.2,1272.7])
 for name,p in paths:path(p,'49c6ecff',6)
 for name,p in paths:
  hue={'CAN':'f37868','USA':'507ed1','MEX':'ebad4b','GBR':'ba688a','IRL':'66b385','GRL':'afced0','FRA':'b18be0','ESP':'e59342','ISL':'74c9c8'}.get(name,'8bb7a6')
  path(p,hue);path(p,'323c58',1.55)
  if name=='USA':
   push();g.clipPath(p,doAntiAlias=True)
   for i in range(7):rec(-60,523+32*i,590,538+32*i,0,'29fffafa')
   for j in range(3):
    for i in range(5):star(91+29*i+12*(j%2),545+j*25,10,'73ffffff')
   end()
  if name=='CAN':
   push();g.clipPath(p,doAntiAlias=True)
   for x,y in [(80,385),(280,278),(447,388),(291,398),(72,482),(569,496)]:leaf(x,y,.41)
   rec(-140,-100,965,617,0,'1dffac8a');end()
 rec(-220,-150,1860,1160,0,lin((0,0),(0,1060),'4b152344','00152444','00152444','63152444'))
 uk=polylabel(max(lands['GBR'].geoms,key=lambda p:p.area),tolerance=.2)
 UK=(uk.x,uk.y,min(29,uk.distance(lands['GBR'].boundary)-1))
 for name,x,y,r in [('CAN',192,419,73),('USA',201,648,64),('CAN',423,492,0),('GBR',*UK)]:
  q=Point(x,y);assert lands[name].contains(q),(name,x,y)
  print('Home',name,round(x),round(y),'clearance',round(q.distance(lands[name].boundary)),'radius',r)
 return surf.makeImageSnapshot()
def lerp(a,b,x,y):return mix(t,a,b,x,y)
def keys(seq):
 for (a,*u),(b,*v) in zip(seq,seq[1:]):
  if t<b:return tuple(lerp(a,b,x,y) for x,y in zip(u,v))
 return tuple(seq[-1][1:])
def streak(x,y,v,dx=1):
 for j in range(9):
  a=y+sin(j*7.1)*v;u=x+dx*(24+(j*61+t*751)%90)
  line((u,a),(u+dx*(30+42*cos(j)),a),'92edffff',1+j%3)
def frost(x,y,r,n=8):
 for j in range(n):
  a=j*2*pi/n+.11*sin(j*5);p=P().moveTo(x,y)
  for k in range(1,6):
   b=a+.11*sin(k*3+j);h=r*k*.2;p.lineTo(x+h*cos(b),y+h*sin(b))
  path(p,'4a136999',6);path(p,'bcdbffff',2.5)
def ice(x,y,sz):
 push(x,y,sz)
 for k in [-1,1]:
  push();g.scale(k,1)
  for j in range(4):
   u=50+19*j;h=58+34*sin(j*4+t*4)
   shape([(u-14,92),(u+5,65-h),(u+20,94)],lin((0,-20),(0,90),W,C,'3383db'),1.7)
   line((u+5,78-h),(u+6,76),W,2)
  end()
 end()
def debris(x,y,a,sz=1):
 u=(t-a)/.62
 if 0<=u<1:
  for j in range(17):
   b=j*2.4;h=(115+j*37%130)*u**.72
   push(x+sz*h*cos(b),y+sz*(h*sin(b)+72*u*u),sz*(1-u),j*43+u*510)
   poly([(-6,3),(0,-17),(7,3),(1,7)],C if j%2 else W);end()
def top(x,y,z,a):
 push(x,y,z,a);box(-50,-79,50,10,10,'1d2137',4);rec(-49,-21,49,2,1,'c42940');box(-69,-3,69,9,6,'34334b',4);line((-34,-64),(-34,-31),'67728c',6);end()
def brit(x,y,r,mode,a=0,sq=1):
 # Draw the same Union Jack without the attached top hat after the shock.
 if t<11.1:ball('B',x,y,r,mode,a,sq);return
 push(x,y,r/100,a);g.scale(1/sq,sq);m.body('B')
 for k in [-1,1]:
  push(k*32,-1)
  if mode=='stun':
   line((-17,-15),(17,15),I,7);line((17,-15),(-17,15),I,7)
  elif mode=='happy':path(P().moveTo(-23,4).quadTo(0,-22,23,4),I,6)
  else:
   h=29 if mode=='shock' else 14
   oval(0,0,22,h,W);oval(0,0,22,h,I,4)
  end()
 if mode=='shock':obj(P().moveTo(61,-65).quadTo(37,-26,61,-26).quadTo(85,-26,61,-65).close(),C)
 end()
def canada(x,y,r,mode,a=0,sq=1):
 if mode=='rage':
  push(x,y,r/100)
  for j in range(18):
   u=(j*.237+t*1.4)%1
   xx=146*sin(j*4);yy=116-u*291
   line((xx,yy),(xx,yy+15),alpha(C,sin(u*pi)),3)
  end()
 ball('C',x,y,r,mode,a,sq)
def crossing():
 x,y,r=UK
 a=zoom(t,5.1,6.34)
 return x+(433-x)*a,y+(588-y)*a-97*sin(pi*a),r+(58-r)*a
def cam():
 if t<1.2:return keys([(0,236,521,1.63),(.09,236,521,1.69),(.77,265,534,1.03)])
 if t<2.57:return keys([(1.2,213,644,1.65),(2.57,213,644,1.84)])
 if t<3.62:return 193,422,1.89+.08*pulse(2.57,1.05)
 if t<4.28:return keys([(3.62,193,422,1.89),(3.86,419,440,.88),(4.1,UK[0]-97,UK[1],1.12),(4.28,UK[0],UK[1],3.65)])
 if t<6.52:
  x,y,r=crossing();return x-42*pulse(5.1,1.27)-107*zoom(t,6.02,6.52),y-76*zoom(t,6.02,6.52),lerp(5,5.8,3.65,1.14)
 if t<8.29:return keys([(6.52,409,533,1.42),(7.83,411,519,1.79),(8.29,395,515,1.98)])
 if t<11.1:return keys([(8.29,194,420,1.83),(8.98,194,420,2.05),(9.65,194,420,2.2),(10.72,194,416,2.92),(11.1,194,415,3.24)])
 if t<12.06:return keys([(11.1,191,422,2.41),(11.47,256,485,1.03),(12.06,261,497,1.09)])
 if t<13.18:return keys([(12.06,310,633,1.10),(13.18,310,618,1.17)])
 if t<14.65:return keys([(13.18,181,425,1.53),(13.68,324,470,1.33),(14.13,394,488,1.63),(14.65,374,515,1.22)])
 if t<16.61:return keys([(14.65,340,516,1.11),(15.21,215,570,1.23),(15.64,135,617,1.63),(16.61,113,635,1.23)])
 if t<18.96:return keys([(16.61,319,590,1.03),(17.13,457,603,1.52),(17.65,457,599,1.51),(18.2,446,578,1.21),(18.96,326,545,1.05)])
 if t<21.03:return 270,495,1.0+.045*pulse(18.96,2.07)
 if t<23.52:return keys([(21.03,263,536,1.10),(22.52,258,531,1.14),(23.52,234,565,1.30)])
 return keys([(23.52,234,565,1.30),(23.96,236,521,1.63)])
def breakfast():
 a=t if t<4.28 else t-24
 u=zoom(a,-.05,.45)
 if t>21:
  brit(429+212*zoom(t,22.45,23.38),631+4*sin(a*6)-79*pulse(22.45,.94),53,'happy' if t<23 else 'calm',-6)
  if t<22.4:top(478,723,.46,69)
 if not 1.2<=a<2.57:
  canada(192,419+3*sin(6*a),73,'shock' if 0<=a<.65 else 'calm' if .65<=a<2.57 else 'happy',-5+8*bump(.16),1+.07*bump(.13))
  cakes(176,511,.81)
  if 2.57<=a<3.63:hand(257,445+14*sin(t*16),13)
 tree(423,492,.84,1.3*sin(4*a))
 # Glasses physically return during the last 14 frames.
 x=201-28*pulse(.01,.76);y=648-34*pulse(.01,.76)+3*sin(6*a)
 mode='cool' if a>=0 else 'happy' if t<22.63 else 'curious'
 ball('U',x,y,64,mode,-4-13*pulse(.14,.61),1-.13*pulse(.1,.32)+.08*bump(.62))
 if a<0:
  v=zoom(t,23.53,23.92)
  if v>0:
   xx,yy=fly(23.53,23.92,(340,785),(x-4,y-2),54)
   push(xx,yy,.64,-4+130*(1-v));glasses();end()
   hand(xx+47,yy+11,11*(1-zoom(t,23.86,23.99)),'224084')
 xx=282-21*u+11*zoom(a,1.2,1.69);yy=520+72*u-47*sin(pi*u)
 bottle(xx,yy,1.06,-9-23*u+8*sin(a*9)*u)
 v=zoom(a,-.21,-.02)
 if a>-.21:hand(xx-23-(1-v)*44,yy+19+(1-v)*63,14,'275092')
 if t<1:
  hit(268,519,.01,.89)
  for j in range(9):
   d=t-.018*j
   if 0<d<.55:
    push(286+cos(j*2.4)*205*d,485-170*d+547*d*d+sin(j)*104*d,1-d*1.74,j*37+d*80);oval(0,0,5,11,'ffa023');end()
def arrival():
 x,y,r=crossing()
 tree(423,492,.84,1.6*sin(47*t) if 6.61<t<8.29 else 0)
 if t<8.29:
  canada(192,419,73,'calm' if t<6.86 else 'curious',-6*pulse(6.73,1.79))
  cakes(176,511,.81)
 ball('U',201,648,64,'cool',-6);bottle(264,591,.97,-19);hand(246,607,14,'234b9c')
 if 4.04<t<11.1:
  if 5.1<t<6.49:
   streak(x,y,r,1)
   for k in range(1,15):
    a=zoom(t-k*.026,5.1,6.34)
    disk(UK[0]+(433-UK[0])*a,UK[1]+(625-UK[1])*a-97*sin(a*pi),2+(16-k)*.31,'adffffff')
  brit(x,y+7*bump(6.34),r,'smug',-21*pulse(5.04,1.32)+8*bump(6.34),1+.22*bump(6.34))
  v=zoom(t,4.54,4.87)
  if v:
   k=r/58
   ss=zoom(t,6.17,6.66)
   xx=x+(-49+51*ss)*k+15*sin(36*t)*ss;yy=y+(37-153*ss)*k
   saw(xx,yy,.88*k*v,13-20*ss)
   if ss>.65:
    push(xx+49*k,yy+5*k,.97,13);rec(-10,0,10,32,7,'1f3457');line((4,6),(4,20),'7793d0',3);end()
   hand(xx+50*k,yy-4*k,12*k,'30488c')
  if 6.68<=t<=8.38:
   for k in range(8):
    u=(t*3.78+k*.172)%1
    push(414-u*(55+31*sin(k*19)),474-126*u+157*u*u+34*u*cos(k*3),1-u*.6,k*20+434*u);rec(-6,-3,6,3,1,'ffd786');end()
 if 8.29<=t<11.1:
  v=zoom(t,9.18,10.78);shake=sin(88*t)*v*2.6
  rec(-190,-100,1800,1100,0,alpha('101332',.16+.57*v))
  if v:frost(192,476,138*v,10)
  u=zoom(t,9.92,10.27)
  if u:disk(192,416,138*u,rad(192,416,138*u,'ff9533','fc1c1c','00ff4200'))
  canada(192+shake,419+5*v,73,'curious' if t<8.66 else 'shock' if t<9.18 else 'closed' if t<10.06 else 'mad',-7+7*v,1-.10*v)
  if t>=10.06:
   for k in [-1,1]:
    push(199+k*26+shake,422,1,k*-18)
    oval(0,0,29,20,rad(0,0,27,'ffffa2','baff5100','00ff2910'));line((-11,0),(11,0),W,2.6);end()
  for j in range(7):
   f=(t*.71+j*.161)%1
   push(107+30*j+11*sin(t*5+j),320+207*f,.07+.05*sin(j),j*67+t*183);leaf(0,0,1);end()
def kick():
 # Gear flies to its own destination. The reaction stays visible during the chant.
 ca=keys([(11.1,192,413,85),(11.37,198,401,108),(11.9,193,406,99),(12.21,191,417,95)])
 x,y,r=ca
 frost(192,491,260*zoom(t,11.1,11.55),12);ice(x,y,.95*zoom(t,11.11,11.49))
 canada(x,y,r,'rage',-6+11*bump(11.11),1+.18*bump(11.1))
 if t>11.3:
  sx,sy=fly(11.31,11.84,(321,68),(286,433))
  stick(sx,sy,.83,lerp(11.31,11.84,135,6));hand(sx,sy,16)
 puck(248,536,1.03)
 xx=201-26*zoom(t,11.17,11.6)+3*sin(t*66);yy=648-38*pulse(11.16,.55)-14*pulse(12.25,.45)
 bx=433+13*zoom(t,11.17,11.6)+3*cos(t*59)
 ball('U',xx,yy,63,'shock',-11+4*sin(t*34),1+.20*bump(11.71))
 brit(bx,588+37*zoom(t,11.24,11.76)-45*pulse(11.22,.54),58,'shock',10+4*sin(t*36),1+.15*bump(11.76))
 dx,dy=fly(11.14,11.94,(199,646),(92,755),140)
 push(dx,dy,.62,-327*zoom(t,11.14,11.94));glasses();end()
 hx,hy=fly(11.15,12.06,(430,574),(476,719),146);top(hx,hy,.53,340*zoom(t,11.15,12.06))
 bottle(*fly(11.15,11.87,(264,591),(243,728),113),.88,lerp(11.15,11.87,-21,89))
 saw(419,lerp(11.1,11.74,472,534),.88,-7+9*bump(11.7))
 hit(192,419,11.1,2.54);debris(192,419,11.1,1.39)
 if 12.05<t<13.17:
  for k in range(3):
   for u,v in [(xx,yy),(bx,623)]:
    push(u-39+k*40,v-92+7*sin(t*53+k),1,18*k-20);line((0,0),(0,-20),I,9);line((0,0),(0,-20),G,5);end()
def combat():
 # Short holds at each contact then clean arcs out of frame.
 cx,cy,r,a=keys([(13.18,191,412,92,-6),(13.38,149,434,83,-21),(13.67,309,466,78,17),(13.76,309,466,78,17),(14.04,339,464,76,4),(14.47,274,432,73,-9),(14.83,315,468,66,14),(15.21,252,514,65,-22),(15.65,210,570,62,-10),(16.24,165,569,73,-9),(16.62,192,583,70,10),(17.04,286,540,68,20),(17.55,277,545,63,-16),(17.97,388,574,71,16),(18.09,388,574,71,16),(18.7,241,434,79,-7),(18.96,228,350,73,-5)])
 x,y=keys([(13.18,173,640),(14.41,170,641),(14.66,200,645),(15.46,95,629),(15.56,95,629),(16.09,20,523),(16.44,38,664),(16.91,77,641),(18.57,77,641),(18.96,177,589)])
 bx,by=keys([(13.18,441,625),(13.76,442,625),(14.24,503,664),(15.42,498,611),(16.55,504,637),(17.03,485,622),(17.97,494,623),(18.06,494,623),(18.39,608,468),(18.96,351,589)])
 if 14.61<t<15.46:streak(x,y,47,1)
 ball('U',x,y,60,'shock' if t<15.46 else 'stun',-12+11*sin(17*t) if t<15.46 else -12-360*zoom(t,15.53,16.44),1+.20*bump(15.48))
 brit(bx,by,58,'shock' if t<17.98 else 'stun',9+5*sin(30*t)+355*zoom(t,18.05,18.59),1+.22*bump(18.03))
 if t>16.7:
  for k in [-1,1]:hand(bx+49*k,by-35-24*pulse(16.73,1.16),11,'32478d')
 if t<14.64:
  u=zoom(t,13.76,14.61)
  saw(424+319*u,531-237*u-128*sin(pi*u),.87,-6+531*u)
  hit(406,523,13.67);debris(406,523,13.67,.78)
 if any(lo<t<hi for lo,hi in [(13.38,13.69),(14.85,15.3),(16.56,17.06),(17.7,18.0)]):streak(cx,cy,64,-1 if t<14 or t>16 else 1)
 frost(cx,cy+r,80,5)
 left=14.47<t<16.54
 ang=keys([(13.18,4),(13.38,22),(13.67,-68),(13.77,-68),(14.2,3),(14.65,22),(15.02,-43),(15.41,-54),(16.45,17),(17.03,0),(17.55,24),(17.98,-53),(18.43,12)])[0]
 sx=cx+(-1 if left else 1)*r*1.03;sy=cy+33
 def weapon():
  push(sx,sy);g.scale(-1 if left else 1,1);stick(0,0,.79,ang);end()
 if ang<0:weapon()
 canada(cx,cy,r,'rage',a,1+.14*bump(13.67)+.11*bump(17.98)-.13*pulse(13.18,.36)-.12*pulse(17.26,.42))
 if ang>=0:weapon()
 hand(sx,sy,14)
 if 14.36<t<16.48:
  xx,yy=keys([(14.36,260,521),(14.96,253,575),(15.46,142,621),(15.56,142,621),(16.29,228,357)])
  for j in range(6):disk(xx+6*j,yy-j*2,12-1.6*j,'8676eeff')
  puck(xx,yy,.95,610*t)
 for xx,yy,a in [(142,621,15.46),(454,604,17.97)]:
  hit(xx,yy,a,1.29);debris(xx,yy,a,1.07)
def ending():
 if t<21.03:
  canada(230,351+5*sin(t*7),72,'rage' if t<19.69 else 'calm',5*bump(19.21))
  # Glass panel slides into place; no hat or glasses until the reset.
  push(269,589+245*(1-zoom(t,18.96,19.29))+19*bump(19.29),.94)
  box(-211,-159,211,145,15,'283e5b',6);box(-221,-163,221,-107,8,RED,5)
  label('PENALTY BOX',0,-135,37,W,387,2)
  ball('U',-93,12,67,'stun' if t<19.75 else 'calm',-6);brit(92,12,65,'stun' if t<19.91 else 'calm',6)
  for x in [-203,0,203]:box(x-6,-107,x+6,123,5,'91e9fa',3)
  rec(-201,-106,201,114,0,'238ae9ff')
  for x in [-189,12]:poly([(x,-80),(x+24,-105),(x+55,-105),(x,-43)],'57ffffff')
  box(-218,98,218,153,9,'b9f3ff',5);box(-82,90,82,161,9,I,3);label('2:00' if t<20.29 else '1:59',0,125,46,G,147,0);end()
  hit(256,688,19.29,1.4)
 else:breakfast()
caps=[
 (0,1.12,'YOINK!',Y,63,172),(1.21,2.52,'MY SYRUP NOW.',Y,47,169),
 (2.58,3.59,'GO AHEAD, BUD.',W,46,203),(4.24,5.12,"THEN I'LL TAKE...",C,43,185),
 (5.23,6.53,'THE TREE!',C,57,179),(6.91,8.14,'*SAWING*',Y,37,169),
 (8.34,9.18,'THE SYRUP?',W,49,192),(9.22,9.94,'SURE.',W,51,190),
 (10.06,11.01,'THE TREE?!',Y,55,166),(11.36,12.02,'NOT A CHANCE!',G,45,154),
 (12.06,12.36,'NO!',W,52,258),(12.36,12.65,'NO, NO!',G,56,258),(12.65,13.17,'NO, NO, NO!',Y,60,258),
 (13.77,14.45,'DENIED!',G,60,171),(14.72,15.43,'WAIT!',C,55,187),
 (15.51,16.35,'SLAPSHOT!',Y,53,181),(16.72,17.85,'KEEP THE TREE!',C,48,189),
 (18.09,18.81,'ICE COLD!',G,54,165),(19.34,20.79,'TWO MINUTES.',W,46,171),
 (21.1,22.13,'SORRY, EH.',W,50,177),(22.18,23.35,'PANCAKES?',Y,55,188)]
def frame(i):
 global t
 t=old.t=i/30
 surf=s.Surface(720,1280);canvas(surf);g.scale(4/3,4/3)
 x,y,z=cam()
 k=sum(bump(a) for a in [.05,6.38,6.78,7.16,7.52,7.88,10.04,11.1,13.67,15.46,17.97,19.29])
 v=max(pulse(3.64,.63),pulse(5.16,1.09),pulse(11.08,.72),pulse(13.32,.43),pulse(14.68,.78),pulse(16.51,.61),pulse(17.68,.43))
 push(270+11*k,480+7*k,z,2*k-4*pulse(3.63,.66)+3*pulse(5.11,1.2)+4*pulse(15.46,.81));g.translate(-x,-y)
 push(-220,-150,.5);opt=s.SamplingOptions(s.FilterMode.kLinear);g.drawImage(bg,0,0,opt)
 if v>.08:
  for j in range(1,6):g.drawImage(bg,(-1 if t<4.3 else 1)*j*13*v,0,opt,paint(alpha(W,.13*v)))
 end()
 if t<4.05:breakfast()
 elif t<11.1:arrival()
 else:
  if t<21.03:
   rec(-195,-125,1820,1130,0,alpha('071b45',.29*(1-zoom(t,18.72,20.75))))
   tree(423,492,.84,6*bump(11.1))
  if t<13.18:kick()
  elif t<18.96:combat()
  else:ending()
 end()
 if v>.01:
  for j in range(53):
   a=j*2.4;l=190+((j*.145-t*1.86)%1)*314
   poly([(270+l*cos(a),465+l*sin(a)),(270+615*cos(a-.012),465+615*sin(a-.012)),(270+615*cos(a+.012),465+615*sin(a+.012))],alpha(W,.46*v))
 rec(0,0,540,960,0,lin((0,0),(0,960),'48213950','00172958','00172958','42102346'))
 for a,b,msg,hue,size,cy in caps:
  if a<=t<b:
   push(263,cy,.82+.18*zoom(t,a,a+.063)+.086*pulse(a+.03,.16),-3 if t<17.65 else -1)
   label(msg,0,0,size,hue,426,4.5);end()
 for a in [11.1,13.67,15.46,17.97]:
  if a<=t<a+.10:rec(0,0,540,960,0,alpha(W,(.95 if a==11.1 else .46)*(1-zoom(t,a,a+.10))))
 return surf.makeImageSnapshot().toarray(colorType=s.ColorType.kRGBA_8888_ColorType)
def pcm(path):
 return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(path),'-ar','48000','-ac','2','-f','f32le','-']),dtype='<f4').reshape(-1,2)
R0=48000
def voices():
 # Original synthesized meme delivery, three escalating calls. Trim padding first.
 v=pcm(here/'no.wav').mean(axis=1)
 live=np.where(abs(v)>abs(v).max()*.022)[0];assert len(live)>800
 v=v[max(0,live[0]-400):live[-1]+850]
 for j,(start,d,pitch) in enumerate([(12.06,.278,.96),(12.36,.253,1.13),(12.65,.43,1.29)]):
  f=R0*pitch
  q=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(int(f)),'-ac','1','-i','-','-af','atempo=%.4f'%(len(v)/f/d),'-ar','48000','-ac','1','-f','f32le','-'],input=v.astype('<f4').tobytes(),stdout=subprocess.PIPE,check=True)
  w=np.frombuffer(q.stdout,np.float32).copy()[:int(d*R0)]
  assert len(w)>6500
  w/=np.max(np.abs(w));w[-420:]*=np.linspace(1,0,420)
  snd.put(start,w*.81,[-.24,.24,0][j]);snd.put(start+.083,w*.095)
  print('NO',j+1,'start',start,'sec',len(w)/R0)
def mixes():
 snd.foley=np.zeros((24*R0,2),np.float32);snd.rng=np.random.default_rng(19)
 for a in [.01,1.12,2.46,3.61,4.95,5.9,6.41,8.2,10.24,11.4,11.97,13.33,14.65,15.12,16.41,17.64,18.5,20.88,23.52]:snd.swoosh(a,.32 if a!=3.61 else .62,.19)
 for a,v in [(.04,.34),(6.34,.29),(11.1,.64),(13.67,.59),(15.46,.59),(17.97,.65),(19.29,.45)]:snd.whack(a,v)
 for a in [1.23,2.63,4.56,5.24,8.4,20.29,21.26,22.2,23.94]:snd.pop(a,543,.19)
 for a in np.arange(6.67,8.3,.18):
  x=snd.tm(.16);snd.put(a,.31*snd.fizz(x,1000,5380)*np.sin(pi*x/.16)**.65,.24)
 for a in [11.13,13.69,15.48,17.99]:
  x=snd.tm(.47);snd.put(a,.33*snd.fizz(x,2200,12400)*np.exp(-10*x));snd.pitch(a,215,44,.35,.21)
 snd.pitch(.03,1230,320,.29,.15);snd.pitch(3.66,370,970,.53,.067);snd.pitch(8.49,380,77,.36,.13)
 snd.pitch(9.11,42,113,1.61,.11);snd.swoosh(9.94,.91,.29);snd.sparkle(11.19);snd.sparkle(22.22)
 snd.pitch(11.69,865,134,.22,.11);snd.pitch(13.7,1390,415,.47,.13)
 for a in [19.03,19.17]:snd.pitch(a,1630,1810,.12,.11)
 voices()
 time=np.arange(24*R0)/R0
 for tag,title in [('A','Fearless-Funk'),('B','Royalty-Funk')]:
  music=pcm(here/('v2'+tag+'.mp3'))
  low=signal.sosfilt(signal.butter(3,115,fs=R0,output='sos'),music.mean(axis=1))
  rms=np.sqrt(np.mean(low[:len(low)//480*480].reshape(-1,480)**2,axis=1))
  onset=next(i for i in range(782,842) if rms[i]>np.percentile(rms[802:980],90)*.29)
  print('Drop',tag,onset/100,'on timeline 11.10')
  i=round((11.10-onset/100)*R0);track=np.zeros_like(snd.foley)
  track[i:]=music[:len(track)-i]
  # Keep the opening light, leave a breath before the drop, duck the track for dialogue.
  gain=np.interp(time,[0,3.85,5.65,8.7,10.43,10.76,11.085,11.1,11.91,12.04,13.08,13.23,18.66,19.22,20.78,21.3,23.9,24],[0,0,.105,.19,.41,0,0,.81,.74,.16,.16,.81,.8,.32,.22,.065,0,0])
  v=np.sqrt(np.mean(track[12*R0:18*R0]**2));track*=min(1.3,.244/max(v,.001))
  mix=np.tanh(track*gain[:,None]+1.19*snd.foley)*.72
  mix[:450]*=np.linspace(0,1,450)[:,None];mix[-1100:]*=np.linspace(1,0,1100)[:,None]
  wav=here/(tag+'.wav');snd.sf.write(str(wav),mix,R0)
  subprocess.run(['ffmpeg','-v','error','-y','-i',str(base),'-i',str(wav),'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',str(out/('Canada-V2-'+tag+'-'+title+'.mp4'))],check=True)
if __name__=='__main__':
 bg=world()
 proc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','720x1280','-r','30','-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p',str(base)],stdin=subprocess.PIPE)
 ids=[0,15,50,92,135,165,184,216,258,285,311,339,352,367,385,402,414,437,467,515,541,590,665,704,713,719,225,240,411,466]
 sheet=Image.new('RGB',(6*207,5*386),'#142034')
 for i in range(720):
  pix=frame(i);proc.stdin.write(pix.tobytes())
  if i in ids:
   k=ids.index(i);x=k%6*207;y=k//6*386
   sheet.paste(Image.fromarray(pix).convert('RGB').resize((207,368),Image.Resampling.LANCZOS),(x,y))
   ImageDraw.Draw(sheet).text((x+6,y+370),'%05.2f s'%(i/30),fill='white')
 proc.stdin.close();assert proc.wait()==0
 sheet.save(out/'Canada-V2.jpg',quality=91)
 mixes()
 hashes=[]
 for file in sorted(out.glob('*.mp4')):
  meta=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(file)]))['streams']
  v,a=meta;assert int(v['nb_frames'])==720 and abs(float(a['duration'])-24)<.05 and v['width']==720 and v['height']==1280
  hashes.append(subprocess.check_output(['ffmpeg','-v','error','-i',str(file),'-map','0:v','-c','copy','-f','hash','-']))
  print(file.name,v['nb_frames'],a['duration'],hashes[-1])
  subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(file),'-f','null','-'],check=True)
 assert len(hashes)==2 and hashes[0]==hashes[1]

