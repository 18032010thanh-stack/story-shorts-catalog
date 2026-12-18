import film as m
from film import *
from shapely.affinity import scale
from shapely.ops import polylabel
from shapely.geometry import Point
sc=scenes[int(sys.argv[1])]
pair=sc['pair']
world=[(i['properties']['ADM0_A3'],shape(i['geometry'])) for i in json.load(open('map.json'))['features']]
lands=dict(world)
iso=dict(zip("UCBFAMSJNRXGITEPVH","USA CAN GBR FRA AUS MEX CHE JPN NZL RUS CHN DEU IND ITA ESP POL VNM NLD".split()))
caps=dict(zip("UCBFAMSJNRXGITEPVH",[220,201,132,170,200,162,88,121,110,209,213,157,187,126,161,149,112,87]))
zones={};homes={};layout={}
for c in pair:
 n=iso[c];geo=lands[n]
 part=max(getattr(geo,'geoms',[geo]),key=lambda p:p.area)
 if c=='C':part=part.intersection(box(-137,46,-80,69))
 if c=='R':part=part.intersection(box(40,46,133,73))
 part=max(getattr(part,'geoms',[part]),key=lambda p:p.area)
 rat=1/cos(part.centroid.y*pi/180)
 sea=scale(part,xfact=1,yfact=rat,origin=(0,0))
 center=polylabel(sea,tolerance=.012)
 x,y=center.x,center.y/rat
 assert geo.contains(Point(x,y))
 homes[c]=(x,y)
 dy=1/cos(y*pi/180)
 clearance=scale(geo,xfact=1,yfact=dy,origin=(0,0)).boundary.distance(Point(x,y*dy))
 k=caps[c]/(.935*clearance)
 zones['land'+c]=(x,y,k,n)
 layout[c]=caps[c]
 print('home',n,round(x,3),round(y,3),caps[c],'inside',round(k*clearance),flush=True)
a,b=pair
x,y=[sum(v)/2 for v in zip(homes[a],homes[b])]
dy=1/cos(y*pi/180)
dx=abs(homes[a][0]-homes[b][0]);delta=abs(homes[a][1]-homes[b][1])*dy
k=min(1120/max(dx,.1),365/max(delta,.1),1.35*max(zones['land'+c][2] for c in pair))
actors={}
for c in pair:
 u,v=homes[c]
 safe=scale(lands[iso[c]],xfact=1,yfact=dy,origin=(0,0)).boundary.distance(Point(u,v*dy))*k
 r=min(caps[c],safe*.92)
 actors[c]=[(u-x)*k,(y-v)*dy*k,r]
if set(pair)==set('UC'):
 for c in pair:actors[c][2]=min(actors[c][2],133 if c=='C' else 157)
 assert min(actors[c][2] for c in pair)>90
 zones['both']=(x,y,k,'');layout['both']=actors
elif all(actors[c][2]>=.56*caps[c] for c in pair) and dx*k>2.03*max(caps[c] for c in pair)+1.32*min(caps[c] for c in pair):
 zones['both']=(x,y,k,'');layout['both']=actors
layout['order']=''.join(sorted(pair,key=lambda c:homes[c][0]))
Path('layout.json').write_text(json.dumps(layout))
def atlas():
 for key,(x,y,k,focus) in zones.items():
  print(key,flush=True)
  surface=s.Surface(3000,1900);m.g=surface.getCanvas();m.g.translate(540,410)
  rec(-541,-411,2460,1491,0,lin((0,-410),(0,1490),'16cdff','029bff','045dec'))
  for i in range(-4,19):
   line((-550,i*115),(2470,i*115),'0effffff',2);line((i*149,-411),(i*149,1491),'0effffff',2)
  dy=k/cos(y*pi/180)
  bounds=box(max(-180,x-1570/k),max(-87,y-1000/dy),min(180,x+1570/k),min(87,y+1000/dy))
  def add(p,geo):
   if geo.geom_type=='Polygon':
    if geo.area*k*k>22:
     for ring in [geo.exterior,*geo.interiors]:
      p.addPoly([(960+(lon-x)*k,540-(lat-y)*dy) for lon,lat in ring.coords],True)
   elif hasattr(geo,'geoms'):
    for h in geo.geoms:add(p,h)
  def geom(h):
   p=P();p.setFillType(s.PathFillType.kEvenOdd);add(p,h.simplify(.72/k));return p
  data=[(n,h.intersection(bounds)) for n,h in world if h.intersects(bounds)]
  coast=geom(unary_union([h for n,h in data]))
  for c,w in [('20005ccc',90),('4600fcff',60),('656ceeff',32)]:path(coast,c,w)
  for j,(n,h) in enumerate(data):
   p=geom(h)
   color=dict(POL='ff6c91',NLD='ff8424',VNM='fac334',RUS='b79aff',IND='ffad32',NZL='6bd7a1',USA='ffdb30',CAN='ff7062',MEX='48e07c',FRA='ff7661',GBR='ffce2b',CHE='ff5349',ITA='75e479',DEU='ffb528',JPN='ff7261',AUS='ffcb38',CHN='ffdc31',ESP='ffb11d',IRL='4dd877',PRK='f14c56',KOR='82e061').get(n,['6cd289','f7a743','c598ff','43e2ca','ff986a','fe74a6'][j%6])
   path(p,color);push();m.g.clipPath(p,doAntiAlias=True)
   rec(-550,-420,2470,1500,0,lin((-100,-270),(1150,1390),'45ffffff','00ffffff','21be1a42'))
   path(p,'20552048',37);path(p,'32ffffff',21);end();path(p,K,6)
  surface.makeImageSnapshot().save(key+'.png',s.kPNG)
atlas()
