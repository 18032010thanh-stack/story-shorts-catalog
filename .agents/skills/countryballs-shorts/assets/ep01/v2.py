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
