"""North America 01:07.400 to 01:25.200. Times below are on the original audio clock."""
import math, subprocess as sp, sys, os, json
from pathlib import Path
import numpy as np
from PIL import Image
import film as m
from film import (s,P,K,W,body,glasses,oval,disk,path,shadow,rec,line,push,end,zoom,clip,mouth)
from math import sin,cos,exp,pi,hypot

assert not m.shorts
fps=30
start=67.4
count=534
# Use the episode's Studio atlas on one common plane throughout the exchange.
assert m.scenes[24]['pair']=='UC'
os.environ['MAP_PHASE']='0'
sys.argv=['atlas.py','24']
atlas=Path('atlas.py').read_text()
anchor="Path('layout.json').write_text(json.dumps(layout))"
assert anchor in atlas
atlas=atlas.replace(anchor, "zones={'north':(-102,40.5,22.8,'')}\n"+anchor)
atlas=atlas.replace("CAN='ff7062'","CAN='ff5548'").replace("USA='ffdb30'","USA='ffe33a'")
exec(compile(atlas,'atlas.py','exec'),{'__name__':'__main__'})
bg=m.load('north0')
def place(lon,lat,r):
    return ((lon+102)*22.8,(40.5-lat)*22.8/cos(math.radians(40.5)),r)
pos={'C':place(-107,57,168),'U':place(-100.6,39.3,193),'M':place(-102.8,23,146)}
# The waveform only controls articulation. Never mix it back into the sound.
raw=sp.check_output(['ffmpeg','-v','error','-ss','67.4','-t','17.8','-i','../source.m4a','-ac','1','-ar','24000','-f','f32le','-'])
wave=np.frombuffer(raw,dtype='<f4')
wave=np.pad(wave,(0,max(0,800*count-len(wave))))[:800*count].reshape(count,800)
spec=abs(np.fft.rfft(wave*np.hanning(800),axis=1))
speech=np.sqrt(np.sum(spec[:,6:94]**2,axis=1))
floor,top=np.percentile(speech,[14,96])
amp=np.clip((speech-floor)/(top-floor),0,1)**.7
amp=np.convolve(amp,[.16,.68,.16],mode='same')
# Each switch is a change of voice, not a camera cut.
voices=[(67.50,71.03,'C'),(71.07,75.12,'M'),(75.17,79.54,'U'),
        (79.68,82.58,'C'),(82.70,85.16,'M')]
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
# Main motion is planted, with anticipation and settling on stressed syllables.
stress={'C':[(67.79,.13),(68.64,.105),(69.39,.11),(69.9,.17),(70.45,.08),
             (79.89,.10),(80.30,.24),(81.13,.13),(81.5,.08),(81.85,.11),(82.38,.06)],
        'M':[(71.33,.12),(71.74,.085),(72.26,.11),(73.4,.12),(73.78,.10),(74.66,.17),
             (82.95,.13),(83.51,.08),(84.07,.12),(84.40,.10),(84.88,.16)],
        'U':[(75.56,.20),(76.02,.09),(76.44,.14),(77.04,.12),(77.62,.09),
             (77.97,.12),(78.32,.21),(78.65,.11),(79.28,.16)]}
def strain(t,c):
    return sum(v*(pulse(t,b,.085)-.44*pulse(t,b-.115,.072)-.3*pulse(t,b+.145,.082))
               for b,v in stress[c])
def direction(c,t):
    x,y,r=pos[c]
    def look(other):
        u,v,_=pos[other]
        distance=hypot(u-x,v-y)
        return np.array([(u-x)/distance,(v-y)/distance])
    if c!='U':return look('U')
    # America turns to the next speaker before the camera follows him.
    mix=curve(t,[(67.4,0),(70.95,0),(71.12,1),(75.06,1),(75.28,.48),
                 (76.10,.48),(76.30,0),(76.75,0),(76.95,1),(78.53,1),
                 (78.73,0),(82.50,0),(82.67,1),(85.2,1)])
    return look('C')*(1-mix)+look('M')*mix
def face(c,t):
    if c=='U':
        return 'smile' if t<74.79 else ('stern' if t<79.51 else 'doubt')
    if c=='C':
        if t<68.36:return 'nervous'
        if t<71.12:return 'knowing'
        if t<73.99:return 'dry'
        if t<79.48:return 'nervous'
        if t<84.70:return 'innocent'
        return 'panic'
    if t<71.08:return 'smile'
    if t<74.96:return 'dry'
    if t<77.36:return 'nervous'
    if t<82.56:return 'panic'
    return 'wink'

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


blinks={'C':[68.30,70.18,73.80,79.45,82.61,84.65],'M':[71.04,72.87,75.33,78.94,82.55,84.53],'U':[]}
def perform(c,t,amount):
    x,y,r=pos[c]
    state=face(c,t)
    dx,dy=direction(c,t)
    scared=state in ('nervous','panic')
    # Reactions play even on silent characters.
    nod=strain(t,c)
    if c=='C':
        nod+=.08*pulse(t,74.14,.08)-.08*pulse(t,74.25,.07)+.105*pulse(t,84.76,.055)-.09*pulse(t,84.88,.07)
    if c=='U':nod-=.055*pulse(t,82.62,.075)+.05*pulse(t,71.08,.07)
    sy=1+nod+.012*sin(t*4+ord(c))+.024*amount
    sx=sy**(-.54)
    tilt=sin(t*3+ord(c))*.9+nod*12
    if c=='C':tilt+=-5*beat(t,67.84,68.87,70.95)+5*beat(t,79.49,80.35,82.5)
    if c=='M':tilt+=-6*beat(t,71.09,72.51,74.8)+5*beat(t,82.59,83.54,85.24)
    if c=='U':tilt+=-3*dy+2*nod
    tremble=(1.8*sin(t*52) if scared else 0)
    shadow(x,y+r,r*(.98-.08*nod))
    push(x+tremble,y+r-r*sy,r/100,tilt)
    m.g.scale(sx,sy)
    body(c)
    # Eyes and lips move as one over the sphere. Keep an extra margin for the chin.
    fx=dx*32
    fy=-8+dy*(30 if dy<0 else 28)
    push(fx,fy)
    if c=='U':
        push(0,0,.93)
        if state=='smile':glasses()
        else:
            line((-12,-1),(12,-1),K,6)
            for k in [-1,1]:
                push(35*k,0);m.g.scale(k,1)
                p=P().moveTo(-30,-9).lineTo(30,-24).lineTo(29,15).quadTo(5,21,-26,15).close()
                path(p,m.lin((0,-16),(0,16),'3b4961','12192a','434960'))
                push();m.g.clipPath(p,doAntiAlias=True)
                for a in [-6,8]:line((a+5*k,-20),(a-5*k,19),'80e2faff',8 if a<0 else 3)
                end();path(p,K,4.5);end()
        end()
    else:
        blink=sum(pulse(t,v,.042) for v in blinks[c])
        for k in [-1,1]:
            push(35*k,0);eye(k,state,blink);end()
    push(0,(47 if c=="M" else 41)+(.8*sin(63*t) if scared else 0),.95)
    rounded=any(a<=t<b for a,b in [(69.55,69.81),(71.4,71.68),(72.07,72.28),(74.02,74.15),
                                     (77,77.22),(77.74,78.05),(79.70,80.08),(80.86,81.06),
                                     (82.73,83.0),(83.89,84.13),(84.68,84.92)])
    lips(state,amount,rounded)
    end();end();end()

# Cuts only at the start of each row. Within each row ease the camera, keeping the same map.
takes=[
 [(67.4,-44,-234,.885),(68.82,-52,-232,.91),(69.57,-111,-507,1.85),(70.68,-112,-510,1.99)],
 [(70.70,32,38,1.81),(71.10,32,38,1.74),(71.55,10,262,.994),(72.75,10,270,1.01),(73.40,-17,527,1.89),(74.03,-16,521,1.98)],
 [(74.04,-111,-494,1.93),(75.16,-112,-494,2.17)],
 [(75.17,29,13,1.51),(75.64,28,8,1.66),(76.06,28,5,1.61),(76.40,-38,-23,.694),(77.43,-35,-23,.704)],
 [(77.44,30,15,1.78),(78.42,30,12,1.96),(78.69,29,12,1.84)],
 [(78.70,-109,-493,2.00),(79.46,-115,-494,2.15)],
 [(79.47,-40,-228,.875),(80.58,-44,-240,.924),(81.28,-111,-508,1.92),(81.98,-112,-507,2.03)],
 [(82.00,29,30,1.87),(82.49,29,30,1.96),(82.79,30,67,1.61),(83.22,30,72,1.60),(83.88,7,271,1.017),(84.55,-18,509,1.79)],
 [(84.56,-111,-489,1.93),(84.74,-111,-490,2.12),(85.20,-111,-490,2.07)]
]
def camera(t):
    keys=next(row for row in reversed(takes) if t>=row[0][0])
    return [curve(t,[(k[0],k[i]) for k in keys]) for i in range(1,4)]
def frame(t,v):
    surface=s.Surface(1280,720)
    m.g=surface.getCanvas()
    m.g.scale(2/3,2/3)
    x,y,z=camera(t)
    assert abs(x)+960/z<1500 and abs(y)+540/z<950
    push(960-x*z,540-y*z,z)
    m.g.drawImage(bg,-1500,-950,s.SamplingOptions(s.FilterMode.kLinear))
    for c in 'CUM':
        perform(c,t,v if any(a<=t<b and c==who for a,b,who in voices) else 0.)
    end()
    return surface.makeImageSnapshot()
checks=[67.86,68.67,69.85,70.88,71.13,71.77,73.65,74.81,75.56,76.53,77.16,78.32,
        79.12,79.91,80.30,81.43,82.48,82.6,82.7,83.85,84.37,84.61,84.81,85.1]
samples=[round((t-start)*fps) for t in checks]
sheet=Image.new('RGB',(4*416,6*234))
cmd='ffmpeg -y -v error -f rawvideo -pix_fmt bgra -s 1280x720 -r 30 -i - -vf scale=out_color_matrix=bt709,format=yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -threads 3 -preset veryfast -crf 16 -g 30 ../acting.mp4'.split()
with sp.Popen(cmd,stdin=sp.PIPE) as proc:
    for i in range(count):
        t=start+i/fps
        shot=frame(t,amp[i])
        if i in samples:
            idx=samples.index(i)
            img=Image.fromarray(shot.toarray(colorType=s.ColorType.kRGBA_8888_ColorType))
            sheet.paste(img.resize((416,234),Image.Resampling.LANCZOS),(idx%4*416,idx//4*234))
        proc.stdin.write(shot.tobytes())
    proc.stdin.close()
    assert proc.wait()==0
sheet.save('../checks/checks.jpg',quality=94)
Path('../checks/clock.json').write_text(json.dumps(dict(samples=checks,voices=voices,volume=amp.round(2).tolist())))

