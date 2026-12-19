"""Independent motion, lens, facial performance and prop tracks, in Studio units."""
import film as m
from film import (s,P,K,W,body,glasses,oval,disk,path,shadow,rec,line,push,end,zoom,clip,mouth,poly,fx)
import json
from pathlib import Path
from math import sin,cos,exp,pi,hypot
def read(n):
    return json.loads(Path(n+'.json').read_text())
D=read('direction')
S=read('presets')
def state(t):
    return next(row[1:] for row in reversed(D['continuity']) if t>=row[0])
def beat(t,a,b,c):
    return zoom(t,a,b)*(1-zoom(t,b,c))
def pulse(t,center,width):
    return exp(-((t-center)/width)**2)
def curve(t,keys):
    val=keys[0][1]
    for (a,v),(b,w) in zip(keys,keys[1:]):
        if t<b:return v+(w-v)*zoom(t,a,b)
        val=w
    return val

def eye(k,state,blink):
    if state=='wink' and k==1:
        for h in [-10,0,10]:line((-13,2),(17,h),K,4)
        return
    if blink>.90:
        path(P().moveTo(-17,2).quadTo(0,7,17,2),K,4)
        return
    push()
    m.g.scale(1,1-.95*blink)
    if state in ['knowing','innocent']:
        p=P().moveTo(-20,13).cubicTo(-22,-38,22,-38,20,13).quadTo(0,8,-20,13).close()
        path(p,W);path(p,K,4)
    elif state=='dry':
        p=P().moveTo(-19,-12-5*k).quadTo(0,-7,19,-12+5*k).cubicTo(19,34,-19,34,-19,-12-5*k).close()
        path(p,W);path(p,K,4)
    else:
        a,h=(21,26) if state=='panic' else (19,23)
        oval(0,0,a,h,W);oval(0,0,a,h,K,4)
        if state in ['nervous','panic']:
            path(P().moveTo(24*k,6).quadTo(26*k,15,17*k,24),K,2.4)
    end()

def lips(state,amount,rounded):
    if amount>.125:
        if rounded:
            oval(0,1,7+5*amount,6+10*amount,K)
        elif state in ['stern','panic','nervous']:
            mouth(amount,'shock')
        else:
            mouth(amount,'smile')
    elif state in ['stern','doubt']:
        p=P().moveTo(-21,4).quadTo(-24,-13,0,-10).quadTo(25,-13,21,4).quadTo(0,-4,-21,4).close()
        path(p,W);path(p,K,4)
    elif state in ['panic','nervous']:
        path(P().moveTo(-17,4).quadTo(-11,-6,-5,1).quadTo(1,6,6,0).quadTo(11,-6,17,4),K,4)
    elif state=='dry':
        line((-12,0),(12,0),K,4)
    else:
        path(P().moveTo(-16,-4).quadTo(-1,13,16,-4),K,4.4)



def pose(c,t,keys):
    height,slide,angle=S['profiles'].get(c,[1,1,1])
    x=y=tilt=squash=lag=land=0.
    for peak,name,side in keys:
        if abs(t-peak)>.72:continue
        h,dist,duration=S['motion'][name]
        h*=height
        d=t-peak+duration/2
        u=clip(d/duration)
        v=clip((d-duration)/.202)
        # Two ballistic arcs, a bent lateral path, plant, recoil and delayed settling.
        arc=4*u*(1-u)
        recoil=.185*4*v*(1-v)
        y+=h*(arc+recoil)
        x+=slide*side*dist*(arc*(1.31-.62*u)-.47*recoil)
        comp=pulse(d,-.022,.064)+pulse(d,duration,.058)+.35*pulse(d,duration+.205,.05)
        squash+=h*(.095*arc-.168*comp)
        tilt+=side*angle*(10*arc-5.4*h*comp-3*recoil)
        lag+=h*(8*pulse(d,duration+.04,.06)-7*pulse(d,.078,.075))
        if h>.56 and 0<d-duration<.21:land=max(land,(d-duration)/.21)
    return (max(-.8,min(.8,x)),min(y,1.25),max(-.19,min(.15,squash)),tilt,lag,land)

def lens(t,cues,level,follow=0):
    z=1;offset=roll=0
    if level<2:return (z,offset,roll)
    for at,name in cues:
        d=t-at
        if d<-.155 or d>1.7:continue
        dz,shake,angle,track=S['camera'][name]
        env=beat(d,-.145,.06,1.54)
        if name=='reveal':env=1-zoom(d,-.11,.49);dz=-dz
        if name=='snap':env=beat(d,-.075,.056,.82)
        z+=dz*env
        offset+=track*follow*env
        roll+=angle*env
        if d>0:offset+=shake*sin(d*58)*exp(-6.2*d)
    return z,offset,roll

def actor(c,t,pos,pose_data,look,emotion,amp,scale=1,hand='',minimal=False,blink_at=None):
    x,y,r=pos
    dx,up,sq,tilt,lag,land=pose_data
    up*=scale
    left,right=look
    length=max(1,hypot(left,right))
    lx,ly=left/length,right/length
    side=1 if lx>=0 else -1
    tremble=2.6*sin(49*t) if emotion=='panic' else 0
    sx=x+dx*r+tremble
    stretch=1+sq+.011*sin(4*t+ord(c))+.034*amp
    sy=y+r-r*stretch-up*r
    shadow(x+(sx-x)*.40,y+r,r*(1-.31*up))
    if land:
        for sign in [-1,1]:
            push(x+sign*r*(.66+.54*land),y+r*(.97-.18*land),r/100)
            for j in range(3):
                disk(sign*j*12,-j*6,(10-j*1.6)*(1-land),'acfff9dd')
            end()
    if up>.48:
        for i in [-1,1]:
            for j in (0,1):
                px=sx+i*r*(.82+j*.18);py=sy+r*(.48+j*.19)
                line((px,py),(px-dx*r*.17,py+up*r*(.37-j*.13)),'daffffff',r*.032)
    push(sx,sy,r/100,tilt+sin(3*t+ord(c))*1.35+lx*2.2)
    m.g.scale(stretch**(-.6),stretch)
    body(c)
    if not minimal:
        push(0,lag*.82,1,-lag*.38)
        m.headwear(c);end()
    push(30*lx,-8+29*ly)
    if c=='U':
        push(0,lag+3*ly,.94,-lag*.4)
        if emotion in ('stern','doubt','panic'):
            line((-15,-2),(15,-2),K,6)
            for k in [-1,1]:
                push(35*k,0);m.g.scale(k,1)
                shape=P().moveTo(-30,-9).lineTo(30,-24).lineTo(29,15).quadTo(5,21,-26,15).close()
                path(shape,m.lin((0,-16),(0,21),'394761','12192a','434960'))
                push();m.g.clipPath(shape,doAntiAlias=True)
                for a in [-6,8]:line((a+5*k,-20),(a-5*k,19),'80e2faff',8 if a<0 else 3)
                end();path(shape,K,4.5);end()
        else:glasses()
        if any(0<t-mark<.26 for mark in [10.2,75.21,78.1,387.84,444.83]):
            fx(55,-16,.54*abs(sin(12*t)),t*180)
        end()
    else:
        blink=(sum(pulse(t,v,.042) for v in blink_at) if blink_at is not None else pulse((t+ord(c)*.126)%3.17,1.64,.049))
        for k in [-1,1]:
            push(34*k,0)
            if emotion=='stern':
                oval(0,4,18,19*(1-.92*blink),W);oval(0,4,18,19*(1-.92*blink),K,4)
                line((-21,-13+8*k),(21,-13-8*k),K,6)
            else:eye(k,emotion,blink)
            end()
        if emotion in ('panic','nervous'):
            push(-side*61,23+4*sin(8*t));p=P().moveTo(0,-14).cubicTo(-5,-3,-11,6,0,9).cubicTo(11,6,5,-3,0,-14).close()
            path(p,'68deff');path(p,K,1.8);end()
    push(0,43 if c!='M' else 47,.94)
    lips(emotion,amp,amp>.22 and (sin(16*t)>.62 or emotion=='panic'))
    end();end()
    if not minimal:
        for i in (-1,1):
            push((99+7*amp)*i,43+6*sin(5*t+i)+lag-(amp*20+11*up if i==side else 8*up))
            if i==side and hand in ('rifle','lowergun'):
                push(0,0,.82,-18 if hand=='rifle' else 32);m.g.scale(i,1);m.rifle();end()
            disk(0,1,20,m.rad(-6,-7,30,W,'f5f6ff','a0b5d6'));disk(0,1,20,K,4)
            end()
    end()
    return (sx,sy,r)

def ruler(x,y,z,ang):
    push(x,y,z,ang)
    rec(-100,-17,100,17,5,'ffbc25');rec(-100,-17,100,17,5,K,4)
    for i in range(-9,10):
        line((10*i,-16),(10*i,1 if i%5==0 else -6),K,2)
    rec(-89,8,88,12,2,'ffe78a')
    disk(76,8,21,W);disk(76,8,21,K,4)
    end()

def texas(t,x,y,mag):
    # Texas is a keyable object. Its irregular silhouette fits the cut-out beneath.
    _,mode=state(t)
    points=[(-43,-72),(1,-72),(1,-38),(47,-27),(62,-31),(68,15),(51,31),(28,44),(34,73),(13,64),(-16,20),(-38,18),(-50,30),(-87,-8),(-43,-8)]
    a=zoom(t,305.03,306.31) if mode=='lifting' else 1 if mode=='missing' else 1-zoom(t,383.94,385.64) if mode=='returning' else 0
    crooked=zoom(t,385.,385.64)
    push(x,y,mag)
    poly(points,'70342647');poly(points,K,3.5)
    push(93*a+4*crooked,39*a-68*sin(pi*a)+8*crooked,1,30*a+12*crooked+6*sin(pi*a))
    poly(points,'ffbc22');poly(points,K,4)
    push(-10,-17,.61);m.star(0,0,22,W);end()
    m.label('TX',12,10,24,K)
    end();end()
    if 447.23<t<449.5:
        for j in range(3):
            a=(t*1.6+j*.27)%1
            xx=x-390+720*a;yy=y-98+j*72+22*sin(6*a)
            path(P().moveTo(xx,yy).quadTo(xx+105,yy-25,xx+176,yy+4),'d2ffffff',9)
