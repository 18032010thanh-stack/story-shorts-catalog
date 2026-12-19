"""Return to Sender"""
from acting import *
from props import box
V=(162.3,-35.35,15.5)
def boom(x,y,z,a,pen=False):
 push(x,y,z,a)
 p=P().moveTo(-63,28).quadTo(-10,-47,5,-37).quadTo(26,-29,61,25).quadTo(67,41,49,39).lineTo(4,3).quadTo(0,0,-6,4).lineTo(-47,41).quadTo(-69,49,-63,28).close()
 inked(p,lin((0,-32),(0,40),'7ae5fb','265ac9') if pen else lin((0,-39),(0,38),'ffcd4d','cc5426','8f2f1b'))
 push();f.g.clipPath(p,doAntiAlias=True)
 for side in (-1,1):
  for i in (0,10):
   line((side*(22+i),22),(side*(44+i),2),ICE if pen else 'ffe280',6)
  for i in range(4):disk(side*(5+6*i),-21+5*i,2.3,W)
 end()
 if pen:poly([(-63,33),(-74,50),(-52,41)],INK)
 end()
def package(x,y,z,a,tag):
 push(x,y,z,a)
 box(-68,-35,68,45,5,lin((0,-35),(0,44),'f9c278','d9803e'),4)
 inked(P().moveTo(-68,-35).lineTo(-43,-55).lineTo(46,-55).lineTo(68,-35).close(),'ffdd91',3)
 poly([(-12,-33),(-7,-53),(10,-53),(13,-33),(13,-8),(-12,-8)],'ffe3af')
 box(-56,-14,40,30,2,'fffae6',2)
 if tag:label('NZ',-8,8,34,'224677',82,0)
 for i in (-1,1):line((52+5*i,15),(52+5*i,29),INK,2)
 end()
def marker(x,y,z,a):
 push(x,y,z,a)
 box(-9,-42,9,33,5,'2776d3')
 box(-10,-44,10,-24,4,'162e5b')
 rec(-5,-19,-2,22,2,ICE)
 poly([(-9,29),(9,29),(0,48)],INK)
 end()
def cap(x,y):
 push(x,y,1,-7)
 box(-45,-30,45,3,10,'167eb8',4);box(-57,-4,44,8,6,'204073',4)
 box(-15,-23,15,-6,2,W,2);path(P().moveTo(-14,-21).lineTo(0,-11).lineTo(14,-21),INK,2)
 end()
def trail(x,y,a):
 push(x,y,1,a)
 for i in range(-2,3):
  line((-31,i*10),(-75-18*cos(i*8),i*10),fade(W,.62),3)
 end()
def draw(canvas,t,cues,assets):
 q=cues
 A,Y=home('AUS',149,-32.2,V);N,H=home('NZL',175.7,-38.5,V)
 toss=word(q,'gift',-1);stop=word(q,'post');wrap=word(q,'box',2);back=word(q,'back')-.2
 tag=word(q,'marker',1);go=word(q,'fly',2);ring=word(q,'ring')-.42;land=word(q,'sign')-.15
 sign=word(q,'sign',2);thanks=word(q,'keep');give=word(q,'keep',2);wait=word(q,'duck')
 snap=word(q,'duck',3);duck=word(q,'duck',-1)+.28
 wob=recoil(t,back)+recoil(t,land)+recoil(t,wrap)
 a=delivery(q,'A',t);n=delivery(q,'Z',t)
 if t<toss:cx,cy,z=175,431,1.58-.23*zoom(t,0,toss)
 elif t<stop:cx,cy,z=270,475,1.05
 elif t<q['box']['start']:cx,cy,z=374,512,1.53
 elif t<back-1:cx,cy,z=185,477,1.43
 elif t<back-.04:cx,cy,z=270,475,1.02
 elif t<q['address']['start']:cx,cy,z=179,485,1.53
 elif t<q['marker']['start']:cx,cy,z=374,532,1.62
 elif t<go:cx,cy,z=194,498,1.53+.24*pulse(t,tag,1.24)
 elif t<ring:cx,cy,z=270,473,1
 elif t<land-.5:cx,cy,z=171,439,1.43
 elif t<sign:cx,cy,z=242,472,1.13
 elif t<thanks:cx,cy,z=300,491,1.52
 elif t<wait:cx,cy,z=213,480,1.18
 elif t<duck-.12:cx,cy,z=308,454,1.55
 else:cx,cy,z=260,488,1.04
 camera(cx+8*wob,cy+6*wob,z,1.8*wob)
 sea(V)
 fl=clip((t-go)/.96)
 nx,ny=arc(t,go+1.07,go+1.76,(N,H),(278,-105),57)
 if t>=land-.5:nx,ny=arc(t,land-.5,land,(278,-105),(351,488),18)
 crouch=pulse(t,duck-.12,1.01)
 ay=Y+3*sin(3*t)-5*a+58*crouch
 ny+=3*cos(t*3)-5*n+58*crouch
 mood='happy' if t<toss else 'calm' if t<back else 'fear' if t<tag else 'smug' if t<ring else 'fear' if t<thanks else 'happy'
 if t>snap:mood='blink' if crouch>.4 else 'fear'
 ball(t,'A',A,ay,80,mood,4*a-6*recoil(t,back),1+.034*a-.29*crouch,10)
 zm='fear' if t<wrap or t>=wait else 'calm' if t<go else 'ko' if land<=t<sign else 'happy' if thanks<t<wait else 'fear'
 ball(t,'N',nx,ny,74,zm,-5*n+8*wob,1+.04*n-.29*crouch,-10)
 if t>go+.6:cap(nx,ny-63+20*crouch)
 if t<wrap:
  u=zoom(t,toss,toss+.46)-zoom(t,stop,stop+.57)
  x=188+124*u;y=411-72*u+88*zoom(t,q['box']['start'],wrap)
  boom(x,y,1,-24+112*u+5*sin(4*t));hand(x-37,y+34,14)
  if stop<=t<stop+.61:hand(N-69,H-36,15,'306fc6')
 elif t<sign+.36:
  x,y=210,526
  a0=0
  if back-1<t<back:
   v=(t-back+1)*2*pi
   x+=109*(1-cos(v));y-=124*sin(v);a0=360*(t-back+1)
  if go<t<go+1.07:
   x,y=arc(t,go,go+.96,(210,526),(N-52,H+48),148);a0=360*fl
  if t>=go+1.07:x,y=nx-55,ny+53
  if t>=land:
   x,y=arc(t,land,land+.19,(296,541),(235,594),15)
  if t>sign:y+=310*zoom(t,sign,sign+.36)
  if back-1<t<back or go<t<go+.96:trail(x,y,a0)
  shadow(x,594,57);package(x,y,.9,a0+8*wob,t>tag+.34)
  if go+1.07<t<land+.15:hand(x+40,y+12,13,'3870c2')
  burst(t,back,210,524);burst(t,wrap,210,524);burst(t,land,247,553)
 if tag-.36<t<go-.1:
  dx=181+44*zoom(t,tag,tag+.58)
  dy=487+10*sin((t-tag)*29)*(tag<t<tag+.64)-50*zoom(t,tag+.66,tag+1)
  marker(dx+18,dy,.97,23);hand(dx+11,dy+11,14)
 if ring<t<ring+.75:
  for k in range(3):line((A+69+k*9,ay-65+k*12),(A+88+k*17,ay-91+k*23),GOLD,5)
 if t>=sign:
  if t<give+.18:
   push(230,526+210*(1-zoom(t,sign,sign+.24))+350*zoom(t,give,give+.18),1,-7)
   box(-45,-58,45,58,5,'915637',4);box(-38,-51,38,51,3,'fff9de',2);box(-20,-61,20,-46,4,'bdcada')
   for j in range(3):line((-24,-26+j*13),(23,-26+j*13),'99a8ba',3)
   if t>thanks: path(P().moveTo(-26,29).quadTo(-5,-9,-9,32).lineTo(9,18).lineTo(26,32),'2260a9',3)
   end()
  x=277-59*zoom(t,sign+.25,thanks)+62*zoom(t,give,give+.45)
  y=457+47*zoom(t,sign+.25,thanks)-71*zoom(t,give,give+.45)
  if thanks<t<thanks+.36:x+=16*sin(33*t)
  if t<snap:
   marker(x,y,1.1,24);hand(x+3,y,13,'3870c2' if t>give+.24 or t<thanks-.33 else 'ed3446')
  else:
   if t>duck:
    dt=t-duck
    x=280+330*sin(6.6*dt);y=431-68*sin(3.3*dt)
    trail(x,y,0 if cos(dt*6.6)>0 else 180)
   boom(x,y,.84+.19*pulse(t,snap,.24),22+max(0,t-duck)*1000,True)
   burst(t,snap,x,y,.77)
 end()
 titles(t,q,{'A':GOLD,'Z':ICE})
