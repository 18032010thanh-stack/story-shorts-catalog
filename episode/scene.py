"""Emergency Power"""
from acting import *
from props import box
VIEW=(.65,50.9,68)
def kettle(t,x,y,a,on,steam):
 push(x,y,1,a)
 p=P().moveTo(32,-24).cubicTo(92,-63,87,26,33,30)
 path(p,INK,23);path(p,'28405c',14);path(p,'54728a',4)
 inked(P().moveTo(-30,19).lineTo(-75,-33).lineTo(-54,-37).lineTo(-24,-12).close(),'ced9eb')
 box(-78,-39,-52,-31,3,'374661')
 box(-53,39,53,53,7,'34425b',4)
 inked(P().moveTo(-29,-41).quadTo(-60,3,-49,36).quadTo(0,49,49,36).quadTo(59,4,29,-41).close(),lin((-52,0),(49,0),'068c9d','70f8ef','10bac2','03718b'))
 box(-34,-47,34,-37,5,'203956')
 box(-10,-56,10,-46,4,'44546a')
 path(P().moveTo(-21,-28).quadTo(-33,-9,-32,5),'abffffff',6)
 box(-7,-19,8,23,7,'255274',2)
 for i in range(4):line((-4,-11+i*9),(3,-11+i*9),ICE,2)
 if on:disk(25,28,20,rad(25,28,20,'fff693','00fff591'))
 disk(25,28,6,GOLD if on else '445374'); disk(25,28,6,INK,2)
 if steam:
  for j in range(4):
   u=(t*1.48+j/4)%1
   disk(-66+8*sin(6*u),-46-62*u,5+14*u,fade(W,.75*(1-u)))
 end()
def cup(x,y,z,a=0):
 push(x,y,z,a)
 oval(31,0,16,14,INK,10);oval(31,0,16,14,W,5)
 inked(P().moveTo(-33,-12).quadTo(-32,27,0,27).quadTo(32,27,33,-12).close(),lin((-30,0),(26,0),'bbd5f3',W,'d6f4ff'))
 oval(0,-12,33,9,W);oval(0,-12,33,9,INK,3);oval(0,-11,27,5,'a94a21')
 for j in range(3):star((j-1)*15,5,6,'3580c0')
 end()
def gen(x,y,t,plug):
 push(x,y)
 shadow(0,55,82)
 for i in [-48,48]:
  disk(i,48,17,INK);disk(i,48,8,'7c98ac')
 box(-66,-68,-9,-48,7,'283550',5)
 box(-84,-51,84,44,12,'243750',5);box(-75,-43,75,36,9,'f79426')
 rec(-67,-39,63,-31,4,'ffde72')
 box(-64,-24,-6,25,5,'344463')
 for i in range(5):line((-53,-16+8*i),(-18,-16+8*i),'111c34',4)
 disk(36,1,28,INK);disk(36,1,23,'eaf1eb')
 for i in (29,43):disk(i,2,4,INK)
 disk(-36,0,16,INK);poly([(-35,-14),(-46,2),(-36,2),(-39,14),(-25,-2),(-35,-2)],GOLD)
 if not plug:fx(57,-18,.4+.13*sin(t*8))
 end()
def rail(t,x,y,run):
 push(x,y,.8)
 for j in range(-7,8):line((20*j,20),(20*j,37),'353550',7)
 for h in (22,34):line((-150,h),(150,h),'aebdd0',4)
 for j in [-1,0,1]:
  push(j*85,0)
  for k in [-24,24]:disk(k,16,10,INK);disk(k,16,4,'587999')
  box(-43,-26,43,12,16 if j==1 else 6,'edf8ff',4)
  rec(-41,0,41,8,4,'de2448')
  for k in [-26,0,26]:box(k-9,-19,k+9,-6,3,GOLD if run else '3c5781',2)
  end()
 end()
def draw(canvas,t,cues,assets):
 q=cues
 off=word(q,'tea',-1)+.28; roll=word(q,'roll'); socket=word(q,'roll',3)
 quick=word(q,'station'); pri=word(q,'priority'); plug=word(q,'boil',1)+.16
 train=word(q,'trains'); joke=word(q,'wait'); last=word(q,'alarm'); trip=word(q,'alarm',-1)+.3
 bx,by=home('GBR',-1.8,52.3,VIEW);fr,fy=home('FRA',3.55,48.45,VIEW)
 b=delivery(q,'B',t);h=delivery(q,'F',t)
 shake=recoil(t,off)+recoil(t,plug)+recoil(t,roll+.46)+recoil(t,trip)
 if t<off:cx,cy,z=248,390,tween(t,0,off,1.48,1.33)
 elif t<q['unplug']['start']:cx,cy,z=270,487,1.03
 elif t<q['calm']['start']:cx,cy,z=309,511,tween(t,q['unplug']['start'],q['calm']['start'],1.19,1.32)
 elif t<roll-.32:cx,cy,z=220,392,1.48
 elif t<socket+.51:cx,cy,z=206,521,1.24+.21*pulse(t,socket-.32,.83)
 elif t<quick:cx,cy,z=270,486,1
 elif t<pri:cx,cy,z=273,523,1.17
 elif t<plug-.54:cx,cy,z=202,405,tween(t,pri,plug-.54,1.28,1.76)
 elif t<plug+.48:cx,cy,z=234,505,1.48
 elif t<train:cx,cy,z=284,399,1.65
 elif t<joke:cx,cy,z=301,515,1.26
 elif t<last:cx,cy,z=217,400,1.62+.18*zoom(t,word(q,'wait',2),word(q,'wait',-1))
 elif t<trip:cx,cy,z=235,412,1.4
 else:cx,cy,z=260,495,1.04
 camera(cx+7*shake,cy+8*shake,z,2*shake)
 sea(VIEW)
 black=off<=t
 if black:rec(-165,-160,720,1150,0,'9c0a1940')
 for i in range(12):
  x,y=project(-4.2+i%4*.9,53+i//4*.8,VIEW)
  if not black:
   disk(x,y,15,rad(x,y,15,'fff39b','00fee37a'));disk(x,y,3,'fff8ce')
 rail(t,210+130*(min(off,t)-off),753,not black)
 if black:label('DELAYED',213,797,24,'ffab66',130,2.5)
 if t>=roll-.32:
  gx=tween(t,roll-.32,roll+.46,-120,148)
  gen(gx,613-5*abs(sin(22*t))*(t<roll+.46)+1.2*sin(t*47),t,t>=plug)
 by+=2*sin(3*t)-5*b-12*pulse(t,off,.4)
 mood='happy' if t<off else 'fear' if t<off+.72 else 'calm'
 if pri<=t<plug:mood='cold'
 if plug<=t<last:mood='smug' if t>joke else 'happy'
 if t>last:mood='fear'
 ball(t,'B',bx,by,87,mood,3*sin(2*t)+4*b,1+.036*b,9)
 ball(t,'F',fr,fy-6*h-14*pulse(t,quick,.39),80,'calm' if not black else 'fear' if t<plug else 'angry',-4-7*h,1+.04*h,-11)
 if quick<=t<pri or train<=t<joke:hand(fr-68,fy+32-16*h,14,'4076e2')
 kx,ky=354,419
 u=zoom(t,plug-.47,plug);v=zoom(t,roll+.57,roll+1.08)
 px,py=425-151*v-90*u,506+1*v+107*u
 if t>=off:
  path(P().moveTo(kx+34,ky+46).cubicTo(467,514,px+77,py+68,px+17,py),'11192e',8)
  if t<plug:
   for h0 in [-7,7]:line((px-22,py+h0),(px-7,py+h0),'cddeec',5)
  box(px-10,py-16,px+23,py+16,6,'324261',4)
  if v>0 and t<plug+.22:hand(px+21,py-10,15)
 if t>=plug:burst(t,plug,184,614,.88)
 kettle(t,kx,ky,shake*6,t<off or plug<=t<trip,plug+.4<t<trip)
 if t<off+.26:hand(tween(t,off-.32,off,bx+74,kx-15),by+57+18*pulse(t,off-.13,.27),16)
 w=zoom(t,joke-.57,joke)
 if w>0:
  x=bx+89;y=by+97-63*w+3*sin(t*5)
  cup(x,y,w*1.08,-9*w);hand(x+35,y+9,14*w)
 if t>=trip:burst(t,trip,kx,ky)
 end()
 if 0<=t-off<.12 or 0<=t-trip<.11:rec(0,0,540,960,0,'cc050a1c')
 titles(t,q,{'F':'ffe492'},137 if q['unplug']['start']<=t<joke and cy>=500 else 176)
