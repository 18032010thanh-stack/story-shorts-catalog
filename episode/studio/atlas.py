import film as m
from film import *
from timeline import lib
zones={key:val for key,val in lib['maps'].items() if key==scenes[int(sys.argv[1].rstrip('v'))]['loc']}
if not zones:sys.exit(0)
world=[(i['properties']['ADM0_A3'],shape(i['geometry'])) for i in json.load(open('map.json'))['features']]
def atlas():
 for key,(x,y,k,focus) in zones.items():
  print(key,flush=True)
  surface=s.Surface(3000,1900);m.g=surface.getCanvas();m.g.translate(540,410)
  rec(-541,-411,2460,1491,0,lin((0,-410),(0,1490),'35e2ff','109eff','0466d4'))
  for i in range(-4,19):
   line((-550,i*115),(2470,i*115),'21ffffff',2);line((i*149,-411),(i*149,1491),'21ffffff',2)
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
   p=P();p.setFillType(s.PathFillType.kEvenOdd);add(p,h.simplify(2.1/k));return p
  data=[(n,h.intersection(bounds)) for n,h in world if h.intersects(bounds)]
  coast=geom(unary_union([h for n,h in data]))
  for c,w in [('20005ccc',90),('4600fcff',60),('656ceeff',32)]:path(coast,c,w)
  for j,(n,h) in enumerate(data):
   p=geom(h)
   color=dict(RUS='b79aff',IND='ffad32',NZL='6bd7a1',USA='ffdb30',CAN='ff7062',MEX='48e07c',FRA='ff7661',GBR='ffce2b',CHE='ff5349',ITA='75e479',DEU='ffb528',JPN='ff7261',AUS='ffcb38',CHN='ffdc31',ESP='ffb11d',IRL='4dd877',PRK='f14c56',KOR='82e061').get(n,['6cd289','f7a743','c598ff','43e2ca','ff986a','fe74a6'][j%6])
   path(p,color);push();m.g.clipPath(p,doAntiAlias=True)
   rec(-550,-420,2470,1500,0,lin((-100,-270),(1150,1390),'45ffffff','00ffffff','21be1a42'))
   path(p,'20552048',37);path(p,'32ffffff',21);end();path(p,K,7)
  surface.makeImageSnapshot().save(key+'.png',s.kPNG)
atlas()
