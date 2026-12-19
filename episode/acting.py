"""Countryballs Shorts 1.0.1 helpers. Coordinates and time use Studio units."""
import json
from math import sin, cos, pi, exp
from functools import lru_cache
from pathlib import Path
import skia as s
import film as f
import props
from film import (push,end,oval,line,disk,path,poly,rec,zoom,shadow,star,rad,lin,
                  clip,sm,paint,P,W,fx)
from shapely.geometry import shape,Point

INK='131930'
GOLD='ffd446'
ICE='91f4ff'
FACE=s.Typeface.MakeFromFile('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')
assert FACE
def fade(c,v):
    return '%02x'%round(255*clip(v))+c[-6:]
def pulse(t,a,d):
    return sin(pi*clip((t-a)/d))
def recoil(t,a):
    x=max(0,t-a)
    return sin(x*30)*exp(-9*x)
def tween(t,a,b,u,v):
    return u+(v-u)*zoom(t,a,b)
def word(q,k,index=0):
    return q[k]['words'][index][1]
def arc(t,a,b,start,finish,height=0):
    p=clip((t-a)/(b-a))
    return (start[0]+(finish[0]-start[0])*p,
            start[1]+(finish[1]-start[1])*p-4*p*(1-p)*height)

def label(txt,x,y,size,hue=W,width=429,w=4.6):
    font=s.Font(FACE,size)
    font.setSubpixel(True)
    length=font.measureText(txt)
    push(x,y)
    f.g.scale(min(.83,width/max(1,length)),1)
    for dy,color,stroke in ((w,'750a1024',2.25*w),(0,INK,2*w),(0,hue,0)):
        f.g.drawString(txt,-length/2,size*.355+dy,font,paint(color,stroke))
    end()

def titles(t,cues,colors=None,y=176):
    rec(0,0,540,960,0,lin((0,0),(0,960),'54213950','00172958','00172958','42102346'))
    palette={'N':'ffecaf','C':W,'U':GOLD,'B':ICE}|(colors or {})
    for cue in cues.values():
        role=cue['speaker']
        for a,b,txt in cue['captions']:
            if a<=t<b:
                push(261,y,.91+.09*zoom(t,a,a+.055)+.045*pulse(t,a+.035,.12),
                     0 if role=='N' else -2)
                label(txt,0,0,53 if len(txt)<=10 else 45,palette.get(role,W))
                end()
                return

@lru_cache(1)
def earth():
    data=json.loads((Path(f.__file__).parent/'map.json').read_text())
    return {o['properties']['ADM0_A3']:o['geometry'] for o in data['features'] if o['geometry']}
def project(lon,lat,view):
    x,y,scale=view
    return 270+((lon-x+180)%360-180)*scale*cos(y*pi/180),480-(lat-y)*scale
@lru_cache(None)
def home(code,lon,lat,view):
    assert shape(earth()[code]).covers(Point(lon,lat)),code
    return project(lon,lat,view)
@lru_cache(6)
def atlas(view):
    old=f.g
    surf=s.Surface(1680,2520)
    f.g=surf.getCanvas()
    f.g.scale(2,2)
    f.g.translate(150,150)
    rec(-150,-150,690,1110,0,lin((0,0),(0,960),'4b708d','657e99','415979'))
    for y in range(-125,1100,79):
        for x in range(-150,690,108):
            for j in range(3):
                u=x+j*10+17*sin(.2*y)
                path(P().moveTo(u,y).quadTo(u+5,y+4,u+10,y),'16ffffff',1.5)
    paths=[]
    for code,d in earth().items():
        p=P()
        p.setFillType(s.PathFillType.kEvenOdd)
        for part in d['coordinates'] if d['type']=='MultiPolygon' else [d['coordinates']]:
            for ring in part:
                xy=[project(i,j,view) for i,j in ring]
                xs,ys=zip(*xy)
                if min(xs)>695 or max(xs)<-155 or min(ys)>1115 or max(ys)<-155:continue
                if max(xs)-min(xs)>180*view[2]*cos(view[1]*pi/180):continue
                p.addPoly(xy,True)
        if not p.isEmpty():paths.append((code,p))
    for code,p in paths:path(p,'49c6ecff',6)
    palette={'CAN':'f37868','USA':'507ed1','MEX':'ebad4b','GBR':'ba688a','IRL':'66b385',
             'GRL':'afced0','FRA':'b18be0','ESP':'e59342','ISL':'74c9c8','AUS':'d7aa69',
             'NZL':'77b284','DEU':'d2997e','NLD':'e59b61','BEL':'e7c462','ITA':'80bc92',
             'JPN':'e88d94','CHE':'e77974','CHN':'d78a77','KOR':'a792be','AUT':'91afc3'}
    for code,p in paths:
        path(p,palette.get(code,'8bb7a6'))
        path(p,'323c58',1.6)
    rec(-150,-150,690,1110,0,lin((0,0),(0,960),'4b152344','00152444','00152444','63152444'))
    f.g=old
    return surf.makeImageSnapshot()
def sea(view):
    img=atlas(view)
    push(-150,-150,.5)
    f.g.drawImage(img,0,0,s.SamplingOptions(s.FilterMode.kLinear))
    end()

def hand(x,y,r=15,hue='ed3446'):
    disk(x,y,r+2.3,INK)
    disk(x,y,r,rad(x-.3*r,y-.4*r,1.36*r,hue,hue,'751530'))
    oval(x-.3*r,y-.52*r,.36*r,.15*r,'89ffffff')
def inked(p,c,w=4):
    path(p,c)
    path(p,INK,w)
def burst(t,at,x,y,z=1):
    u=(t-at)/.32
    if not 0<=u<1:return
    push(x,y,z*(.4+.6*sm(3*u)),u*16)
    for i in range(12):
        push(0,0,1,30*i)
        poly([(-6,-29-40*u),(0,-84-14*sin(i*17)),(6,-29-40*u)],fade(GOLD if i%2 else W,1-u))
        end()
    end()

# Eye silhouettes and poses adapted from the Studio Canada V4 emote artwork.
def ball(t,c,x,y,r,mood,tilt=0,sq=1,look=-6,hat=True,ground=None):
 g=f.g
 shadow(x,y+r*.96 if ground is None else ground,r*.98)
 push(x,y,r/100,tilt);g.scale(1/sq,sq)
 if c=='BEL':
  push()
  g.clipPath(P().addCircle(0,0,100),doAntiAlias=True)
  for i,color in enumerate(['191929','ffda46','ef233c']):
   rec(-102+i*68,-101,-33+i*68,101,0,color)
  disk(0,0,102,rad(-20,-33,137,'00ffffff','00ffffff','05a685b1','11002562','8a150f36'))
  oval(-28,-74,44,11,'28ffffff')
  end()
  disk(0,0,100,f.K,3.85)
 else:f.body(c)
 if c=='B' and hat:props.draw('top',-8,-81,.90,-7)
 push(look,-2)
 if mood=='cool':props.draw('glasses',0,0)
 else:
  for k in [-1,1]:
   push(k*32,0);g.scale(k,1)
   if mood in ['happy','blink','closed']:
    path(P().moveTo(-22,2).quadTo(0,-25 if mood=='happy' else 17,22,2),INK,6)
   elif mood in ['cold','angry','smug','calm']:
    h={'smug':-7,'calm':1,'angry':-28,'cold':-31}[mood]
    if mood=='cold':disk(0,0,47,rad(0,0,47,W,'80a4ffff','0011bffe'))
    p=P().moveTo(-29,8 if mood!='calm' else 0).lineTo(26,h).cubicTo(31,20,2,39 if mood=='angry' else 32,-29,8 if mood!='calm' else 0).close()
    inked(p,'bdfeff' if mood=='cold' else W,4.4)
    if mood=='cold':line((-17,7),(20,-18),W,5)
   elif mood=='ko':
    line((-15,-17),(15,17),INK,6);line((15,-17),(-15,17),INK,6)
   else:
    h=29 if mood=='fear' else 13 if k<0 else 25
    oval(0,0,22,h,W);oval(0,0,22,h,INK,4)
   end()
 end()
 if mood=='fear':
  inked(P().moveTo(61,-60).quadTo(37,-20,61,-21).quadTo(82,-21,61,-60).close(),ICE)
  for k in [-1,1]:
   b=sin(t*40+k);line((k*39,-43),(k*14,-51+b*5),INK,4)
 if mood=='angry':
  for j in range(4):
   push(54,-53,1,j*90);path(P().moveTo(3,14).quadTo(3,3,14,3),'ae1736',4.4);end()
 if mood=='ko':
  for j in range(3):star(75*sin(t*7+j*2.094),-113+11*cos(t*7+j*2.094),17,GOLD)
 end()

def delivery(q,role,t):
    """Drive a short body accent from the onset of each spoken word."""
    return max((pulse(t,start-.055,min(.25,max(.13,stop-start+.04)))
                for cue in q.values() if cue['speaker']==role
                for _,start,stop in cue['words']),default=0)
def camera(x=270,y=480,z=1,tilt=0):
    push(270,480,z,tilt)
    f.g.translate(-x,-y)
