# Episode-specific Skia objects, inserted into Studio's film module.
def holiday(n,t,p):
 u=zoom(p,.17,.77)
 if n.startswith('hour') or n in ('eightleft','remaining','dayoff','year'):
  big={'dayoff':'24 HRS','year':'1 YEAR','remaining':'23:00','eightleft':'08:00'}.get(n,n[4:].zfill(2)+':00')
  small={'dayoff':'OFF DUTY','year':'OFF DUTY','remaining':'TIME LEFT','eightleft':'TIME LEFT'}.get(n,'HOUR')
  boxy(-113,-71,113,74,19,ink,6);rec(-105,-64,105,63,13,'24375a')
  rec(-95,-54,95,50,9,'101828')
  label(small,0,-23,21,gold);label(big,0,28,44 if len(big)>5 else 51,'77ffe0')
  rec(-82,39,82,43,2,'39415c');rec(-82,39,-80+162*u,43,2,'fc4d57')
  if n in ('dayoff','year'):
   push(77,52,.83,-12);suitcase();end()
 elif n in ('trip','nap'):
  beach()
  if n=='trip':
   push(61,52,1.2,-14-9*sin(t*3));suitcase();end()
  else:
   push(4,18,.41,18);body('U');glasses();end()
   for j in range(3):label('Z',31+19*j,-7-22*j+sin(t*4+j)*4,21+3*j,ink)
 elif n=='airplane':
  boxy(-58,-103,58,103,15,ink);rec(-48,-84,48,81,9,'1766c5')
  dot(0,0,38,'feaa26');push(0,0,.56,45)
  shape2([(-7,-15),(-6,-47),(0,-54),(6,-47),(7,-15),(46,8),(46,18),(7,6),(5,34),(18,43),(18,50),(0,46),(-18,50),(-18,43),(-5,34),(-7,6),(-46,18),(-46,8)],W,2)
  end();rec(-29,49,29,71,11,'00be88' if u>.45 else '52657a');disk(-18+36*u,60,9,W)
 elif n=='crown':
  push(0,8-15*sin(p*pi),1,6*sin(t*3))
  shape2([(-78,49),(-99,-50),(-43,-9),(0,-81),(43,-9),(99,-50),(78,49)],gold,6)
  for x,y in [(-99,-52),(0,-82),(99,-52)]:dot(x,y,10,'fff398')
  boxy(-81,33,81,57,7,'ef8a1a')
  for x in (-50,0,50):dot(x,12,12,RED if not x else '15d5f4')
  fx(-48,-4,1+sin(t*5));end()
 elif n=='danger':
  push(0,26)
  boxy(-93,0,93,50,10,ink);rec(-84,12,84,39,4,gold)
  for x in range(-75,70,35):poly([(x,39),(x+13,12),(x+31,12),(x+18,39)],K)
  push(0,-15+sin(t*7)*6);boxy(-63,-27,63,21,19,'a2092c');oval(0,-23,63,23,RED);oval(0,-23,63,23,K,4);oval(-14,-30,27,6,'ffa483');end()
  for a in [-40,0,40]:
   push(0,-31,1,a);line((0,-40),(0,-66+8*sin(t*9)),gold,8);end()
  end()
 elif n in ('takeover','empire','france','missing','neighbors','wipe','korea','alaska'):
  panel(n,t,p)
 elif n in ('theft','crooked','restoretx','wind'):
  pts=[(-43,-72),(1,-72),(1,-38),(47,-27),(61,-31),(68,15),(51,31),(28,44),(34,73),(13,64),(-16,20),(-38,18),(-50,30),(-87,-8),(-43,-8)]
  boxy(-115,-94,115,94,12,'30b8fc')
  shape2([(-114,-82),(111,-82),(111,1),(74,14),(-91,11),(-114,3)],'ffe16b',3)
  shape2([(-114,3),(-65,5),(1,35),(34,87),(-53,87),(-105,45)],'4bdf84',3)
  push(0,-6,.9);shape2(pts,'283558',3);end()
  a=u if n=='theft' else (1-.83*u if n=='restoretx' else .22)
  push(-8*a,-6+43*a-28*sin(u*pi),.9,38*a+7*sin(7*t))
  shape2(pts,'ffc52b');star(-18,-9,17,W);label('TX',15,12,24,ink);end()
  if n=='wind':
   for j in range(3):
    x=(t*92+j*32)%156-106;line((x,-63+j*14),(x+46,-63+j*14),W,5)
 elif n=='glasses':
  push(0,0,1.37,14-26*u);glasses();fx(35,-9,1);end()
 elif n=='baguette':
  push(0,0,1,-34+9*sin(t*4))
  boxy(-112,-27,112,27,26,'ca711f');rec(-105,-23,105,16,20,'ffbf47')
  for i in range(-78,89,37):line((i,-18),(i-13,2),'fff5ba',10)
  end()
 elif n=='five':
  shape2([(-78,-76),(78,-76),(72,24),(46,68),(0,94),(-46,68),(-72,24)],'154790')
  label('ARTICLE',0,-26,25);label('5',0,49,83,gold)

@lru_cache(None)
def inset(kind):
 if kind=='asia':x,y,k,ky=127.7,38.2,11,13.8
 elif kind=='alaska':x,y,k,ky=-143,61,3.2,6.1
 elif kind=='france':x,y,k,ky=6,47,6.5,9
 else:x,y,k,ky=75,52,1.27,1.96
 bounds=box(max(-180,x-114/k),max(-85,y-78/ky),min(180,x+114/k),min(85,y+78/ky))
 layers=[]
 for iso,geo in countries():
  if not geo.intersects(bounds):continue
  geo=geo.intersection(bounds).simplify(.72/k)
  polyline=P()
  def add(b):
   if b.geom_type=='Polygon' and b.area*k*ky>.35:
    polyline.addPoly([((lon-x)*k,(y-lat)*ky) for lon,lat in b.exterior.coords],True)
   elif hasattr(b,'geoms'):
    for d in b.geoms:add(d)
  add(geo)
  layers.append((iso,polyline))
 return layers
@lru_cache(None)
def countries():
 return [(r['properties']['ADM0_A3'],shape(r['geometry'])) for r in json.load(open('map.json'))['features']]
def panel(n,t,p):
 u=zoom(p,.12,.76)
 kind='asia' if n in ('wipe','korea') else n if n in ('alaska','france') else 'eu'
 boxy(-121,-85,121,85,14,ink,5)
 push();g.clipRRect(s.RRect.MakeRectXY(R(-114,-78,114,78),10,10),doAntiAlias=True)
 rec(-115,-80,115,80,0,lin((0,-79),(0,80),'47d3ff','0c72e6'))
 for j,(iso,b) in enumerate(inset(kind)):
  base=dict(RUS='a18cfe',POL='ff3564',CHN=gold,PRK=RED,KOR='6ae091',FRA='4878fc',USA=gold,CAN='ff4561').get(iso,['83dd99','93e6bb','f3ab74','a9df77'][j%4])
  path(b,base)
  if (iso in ['RUS','BLR','POL'] and kind=='eu') or (iso=='FRA' and kind=='france') or (iso=='PRK' and kind=='asia') or (iso=='USA' and kind=='alaska'):
   push();g.clipPath(b,doAntiAlias=True)
   x=115 if n not in ('takeover','wipe','france','alaska') else -115+230*u
   if kind in ('asia','alaska'):rec(-115,-80,x,80,0,gold if kind=='asia' else 'ff4561')
   else:
    rec(-115,-80,x,80,0,'fff3fa')
    for i in range(-8,8):rec(-115,12*i,x,12*i+6,0,'ff4674')
   end()
  path(b,ink,1.3)
 end()
 txt={'wipe':'PRK','korea':'CHINA','empire':'POLAND','france':'FRANCE','takeover':'POLAND','missing':'RUSSIA?','neighbors':'PL  +  CN','alaska':'ALASKA'}[n]
 if n=='france' and (t>355 or u>.53):txt='POLAND'
 if n=='wipe' and u>.48:txt='CHINA'
 boxy(-80,53,80,91,7,ink,3);label(txt,0,81,25)
 if n=='missing':label('?',29,-6,70,ink)
 elif n=='neighbors':
  for j,c in enumerate('PX'):
   push((2*j-1)*(68-28*u),-10,.38,6*sin(t*4+j));body(c);end()
 elif n in ('empire','korea','takeover','france','wipe','alaska'):
  c={'korea':'X','wipe':'X','alaska':'C'}.get(n,'P')
  push(0,-14,.19+.18*(1 if n in ('empire','korea') else u),7*sin(t*4));body(c);end()
def hour_mark(t):
 # A short clock card at each jump in story time.
 marks=[(0,'USA  /  OFF DUTY'),(111,'00:00'),(116.63,'01:00'),(205.38,'08:00'),(293.89,'16:00'),(366.6,'20:00'),(387.39,'24:00'),(485.2,'+ 1 YEAR')]
 start,txt=max((a,b) for a,b in marks if a<=t)
 d=t-start
 if d>3.1:return
 push(60,64-180*(1-zoom(d,0,.22)+zoom(d,2.76,3.1)))
 w=508 if start==0 else 343
 boxy(0,0,w,91,23,ink,6);rec(9,8,w-9,83,16,'263655')
 push(53,45,.33);clock(d,True);end()
 label(txt,95+(w-103)/2,61,43 if start==0 else 48,W);end()

def response(n,t,p):
 u=zoom(p,.1,.85)
 if n=='sos':
  for i in range(3):
   f=(.96*t+i/3)%1
   disk(0,0,63+40*f,('%02x'%int(235*(1-f)))+'fffbd1',5)
  push(0,0,1+.045*sin(t*11),-6+4*sin(t*7))
  boxy(-94,-46,94,46,19,'b41139',6);rec(-85,-38,85,33,12,'f53145')
  label('SOS',0,23,61,W);end()
 elif n=='safe':
  shape2([(-75,-64),(0,-88),(75,-64),(70,25),(50,58),(0,92),(-50,58),(-70,25)],'1e478b',6)
  shape2([(-64,-54),(0,-74),(64,-54),(58,21),(42,47),(0,76),(-42,47),(-58,21)],'358beb',2)
  star(0,-1,51,gold);fx(-24,-34,.65+.5*sin(t*6))
 elif n=='lens':
  push(-5+17*sin(t*4),-12+9*cos(t*4),1,-9)
  line((38,38),(85,85),ink,31);line((41,41),(83,83),gold,18)
  dot(-5,-5,66,'abbbf3ff',8)
  for j in [-1,1]:
   for h in [-1,1]:
    rec(j*16-14,h*16-14,j*16+14,h*16+14,3,('ff3952' if (j==h) else W))
  path(P().moveTo(-54,-24).quadTo(-43,-52,-16,-54),W,8)
  end()
 elif n in ('papers','vote'):
  push(0,0,1,-10)
  boxy(-72,-83,72,88,8,'ffedb0')
  rec(-65,-77,65,79,4,'fffcf0')
  label('VOTE' if n=='vote' else 'I QUIT',0,-21,35,ink)
  for j in range(3):line((-48,-4+16*j),(47,-4+16*j),'626c92',4)
  if n=='vote':
   for side in [-1,1]:line((-42,side*47),(42,-side*47),RED,12)
  else:
   path(P().moveTo(-42,57).quadTo(-10,27,-29,68).quadTo(9,33,32,58),RED,6)
  end()
 elif n=='patience':
  boxy(-117,-58,117,58,16,ink,5);label('PATIENCE',0,-9,29)
  rec(-95,5,95,37,7,'513050');rec(-95,5,-95+190*(1-u),37,7,RED)
  if u>.75:label('0',0,34,32,gold)
 elif n=='peace':
  dot(0,0,82,ink);disk(0,0,69,'46da91')
  line((0,-68),(0,70),W,10)
  for i in (-1,1):line((0,7),(i*52,46),W,10)
  fx(52,-56,.68+.47*sin(t*6))
