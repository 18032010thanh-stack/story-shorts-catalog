"""Naming Rights"""
from acting import *
from props import box
EU=(3.82,50.33,134)
US=(-75.25,40.4,69)
def fries(x,y,z,angle=0):
 push(x,y,z,angle)
 for j in [0,2,4,6,1,3,5]:
  push((j-3)*12,-26,1,(j-3)*6)
  top=-45-14*cos(9*j)
  box(-8,top,8,36,3,'ffbd29',2.8)
  rec(-5,top+3,1,8,2,'ffe37d')
  end()
 inked(P().moveTo(-52,-25).quadTo(0,2,52,-25).lineTo(40,49).quadTo(0,60,-40,49).close(),lin((-48,0),(43,0),'ac1e39','ff3545','dc0e35'))
 path(P().moveTo(-38,37).quadTo(0,48,38,37),'ffbd29',5)
 star(0,16,17,'ffe67a');end()
def panel(x,y,z,a,american=False):
 push(x,y,z,a)
 box(-117,-52,117,52,11,'fff0be',5)
 box(-109,-44,109,44,6,'1768a4' if american else 'dc2740',2)
 for i in [-1,1]:star(85*i,17,11,GOLD)
 label('AMERICAN' if american else 'FRENCH',0,-19,32,W,200,1.8)
 label('FRIES',0,19,34,GOLD,136,2)
 end()
def reader(x,y,z,day):
 push(x,y,z,-6)
 box(-63,-84,63,84,12,'24354b',5)
 box(-56,-73,56,-7,7,'9cf4d7',3)
 label('RENT',0,-58,19,'193545',91,0)
 label('$500',0,-28,34,'193545',102,0)
 for i in range(3):
  for j in range(3):
   u=(j-1)*33;v=12+23*i
   box(u-13,v-8,u+13,v+8,4,['f23c43',GOLD,'32c386'][j] if i==2 else 'd7e4f0',2)
 if day:
  push(4,-15,1,13);box(-78,-19,78,19,4,'d62042',3);label('PER DAY',0,0,29,W,143,1);end()
 end()
def printer(x,y):
 push(x,y)
 box(-86,-28,86,48,11,'374960',4);box(-84,-38,84,29,10,'accee2',4)
 box(-65,-23,65,-6,4,'29344e')
 disk(56,12,6,'39dc91');disk(56,12,6,INK,2)
 end()
def plane(x,y,a):
 push(x,y,1,a)
 p=P().moveTo(-37,-2).lineTo(-44,-19).lineTo(-34,-19).lineTo(-20,-6).lineTo(39,-6).quadTo(58,0,39,8).lineTo(-33,8).close()
 inked(p,W,3)
 for i in range(6):disk(-11+8*i,0,2,'365276')
 inked(P().moveTo(12,4).lineTo(-8,27).lineTo(-22,27).lineTo(-7,4).close(),'cce2fa',3)
 end()
def draw(canvas,t,cues,assets):
 q=cues
 trip=word(q,'name',3);arr=q['hope']['start']
 take=word(q,'quiet',2);fix=word(q,'fix');dream=word(q,'dream')
 paper=word(q,'print');pop=word(q,'reveal');rent=word(q,'rent')
 pay=word(q,'rent',4);shock=word(q,'cost');day=word(q,'day');back=word(q,'french')
 bx,by=home('BEL',4.55,50.91,EU);fx0,fy=home('FRA',2.9,49.52,EU)
 u=delivery(q,'U',t);b=delivery(q,'L',t)
 k=recoil(t,pop)+recoil(t,pay)+recoil(t,back)
 if t<trip:
  x,y=home('USA',-76,40.5,US)
  camera(268,473,1.35+.13*zoom(t,0,trip))
  sea(US);ball(t,'U',x-27,y-4*u,97,'cool',-4+5*u,1+.04*u,8)
  fries(x+110,y+36,.91,8+6*u);hand(x+81,y+56,15)
  end()
 elif t<arr:
  p=clip((t-trip)/(arr-trip))
  v=(-37,51,6.3);sea(v)
  a=home('USA',-76,40.5,v);z=home('BEL',4.55,50.91,v)
  for j in range(20):
   if j/20<p:disk(*arc(j/20,0,1,a,z,122),3,W)
  x,y=arc(t,trip,arr,a,z,122)
  ball(t,'U',x,y-28,29,'cool');plane(x,y,27*(2*p-1))
 else:
  if t<q['quiet']['start']:cx,cy,z=290,445,1.26
  elif t<q['fix']['start']:cx,cy,z=218,578,1.32
  elif t<dream:cx,cy,z=247,423,1.28
  elif t<paper:cx,cy,z=333,394,1.68+.14*zoom(t,dream,paper)
  elif t<pop-.3:cx,cy,z=270,497,1.1+.19*zoom(t,paper,pop)
  elif t<rent:cx,cy,z=270,478,1.34
  elif t<pay:cx,cy,z=332,417,1.56
  elif t<shock:cx,cy,z=273,504,1.41
  elif t<day:cx,cy,z=191,435,1.47
  elif t<back-.44:cx,cy,z=316,460,1.38
  else:cx,cy,z=270,486,1.11
  camera(cx+6*k,cy+5*k,z,2*k)
  sea(EU)
  ux=150;uy=409-4*u-15*pulse(t,arr,.41)
  fear=t>=shock
  ball(t,'U',ux,uy,76,'cool' if not fear else 'fear',-4+6*u-6*k,1+.043*u,8)
  if fear:
   d=clip((t-shock)/.56);props.draw('glasses',ux+6-24*d,uy-5+289*d*d,.78,47*d)
  mood='happy' if t<paper else 'calm' if t<pop else 'fear' if t<rent else 'smug'
  ball(t,'BEL',bx,by-7*b-12*pulse(t,arr,.46),79,mood,-6*b+5*k,1+.044*b,-9)
  if dream<t<paper:
   for j in range(5):fx(bx+86*sin(j*2.4),by+88*cos(j*2.4),.28+.23*sin(t*7+j),16)
   hand(bx-22,by+49,13,'f1b340');hand(bx+5,by+49,13,'f1b340')
  h=zoom(t,take,take+.58)-zoom(t,back-.46,back)
  ball(t,'F',fx0-62*h,fy+83-36*h,68,'calm' if h>.5 else 'happy' if t>back else 'fear',-9*h,1,9)
  shadow(393,708,66);fries(393,647,1.13,-7)
  if t<paper or t>back-.45:
   x=262-415*h;y=551+75*h
   panel(x,y,.91,-11*h)
   if take-.13<t<fix or t>back-.45:hand(x-83,y+36,14,'4167be')
  if paper<=t<pay:
   p=zoom(t,paper,pop-.3)
   if t<pop-.3:
    push();canvas.clipRect(s.Rect.MakeLTRB(130,400,409,567))
    panel(264,612-92*p,.65,0,True)
    rec(183,476,350,565,4,'ffeed5')
    for j in range(4):rec(204,494+j*16,329,498+j*16,2,'b5a68f')
    end()
    printer(265,583+1.7*sin(t*64))
   else:
    z0=zoom(t,pop-.3,pop)
    panel(263,562+20*(1-z0)+320*zoom(t,rent,pay),.63+.44*z0+.06*k,5*k,True)
    hand(169,589+320*zoom(t,rent,pay),14)
    burst(t,pop,368,501,.66)
  if pay-.22<t<back-.34:
   d=zoom(t,pay-.22,pay)
   x=269+99*(1-d);y=553-15*d
   reader(x,y,d*1.06,t>day+.42);hand(x+58,y+12,15,'f5aa39');burst(t,pay,x-53,y-52,.65)
  burst(t,back,345,535,.74)
  end()
 titles(t,q,{'L':'a9ffce'})
