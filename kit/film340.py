"""Night Desk. Source clock is the new Eleven v4 performance."""
import cinema as cam
from cinema import *
from world import *
from bisect import bisect_right
lines=book['lines'];ts=[r[3] for r in lines]
def tail(i):return lines[i-1][4]
times=[tail(i)+.19 for i in (45,68,96)]
reset=tail(130)+.24
D['mapChanges']=times
D['continuity']=[[0,'hidden','home'],[305.03,'lever','lifting'],[306.32,'pocket','missing'],[383.94,'measure','returning'],[385.64,'pocket','crooked']]
pac=next(a for a,b,c,g,*_ in book['captions'] if g=='PACIFIC!')
def clocktx(t):
    if t<ts[6]:return 447.4
    if t<ts[28]:return 0
    if t<ts[86]:return 300
    if t<ts[102]:return 305.03+1.29*zoom(t,ts[86],tail(87))
    if t<tail(108):return 383.94+1.69*zoom(t,ts[102],tail(108))
    if t<reset+1.1:return 446
    return 300

from art340 import draw_model
from cast340 import CAST,performance
from catalog import BY_LINE
from director340 import Monitor
props=set(BY_LINE)
monitor=Monitor(30)
from production import adjustments
bounds=[round(t*30) for t,_ in book['chapters']]+[book['frames']]
tweaks=[adjustments(Path('scenes')/f'{i}.json') for i in range(len(bounds)-1)]
for i,opts in enumerate(tweaks):
    allowed={str(n) for n,_,_,a,b,_ in lines if n in props and a<bounds[i+1]/30 and b>bounds[i]/30}
    if set(opts)-allowed:raise ValueError(f'Unknown prop cue in scenes/{i}.json')
def draw(frame,level,width):
    t=frame/30
    idx=max(0,bisect_right(ts,t)-1)
    n,scene,speaker,a,b,say=lines[idx];p=clip((t-a)/(b-a))
    canvas=s.Surface(width,width*9//16);m.g=canvas.getCanvas();m.g.scale(width/1920,width/1920);m.g.clear(m.col('009dfb'))
    other=next((q[2] for q in lines[idx+1:idx+4] if q[2]!=speaker),lines[max(0,idx-1)][2])
    change=next((i for i,mark in enumerate(times) if mark-.64<t<mark+.86),None)
    rev=int((t-reset)/.52) if reset<=t<reset+1.56 else None
    if rev!=None:change=2-rev
    active=phase(t) if t<reset else max(0,2-int((t-reset)/.52))
    pacific=pac-1.25<t<pac+1.12
    detail=n in (87,104,106,108,119) or (n==130 and t>=reset+1.56)
    tweak=tweaks[bisect_right(bounds,frame)-1].get(str(n),{})
    use_prop=n in props and not tweak.get("hide",False)
    solo=use_prop or n in (3,7,14,21,30,34,49,50,60,73,88,100,112,126,139)
    cx=0;cy=-62;z=1;dx=roll=0
    k=dict(U=33,C=28,M=53,B=109,F=74,G=89,P=88,X=33,R=24,K=147,D=139,J=115,Y=86)[speaker]
    center=HOME[speaker];cast=speaker;r=231
    if change!=None:
        center,k,cast,r=[((32,54),36,'PYR',147),((126,39),75,'KD',151),((4,48),64,'FG',169)][change]
    elif pacific:
        center,k,cast,r=(132.7,38.4),90,'KDJ',160
        u=zoom(t,pac-.12,pac+.1);cx=-410+800*u;cy=-206+404*u;dx=shock(t-pac+227.16)
    elif detail:center,k,cast,r=TX,54,'',0;cy=0
    elif solo:
        if use_prop:cx=302 if n%2 else -302
    else:
        if speaker in 'UCM':
            if speaker=='U' and other not in 'CM':other='C'
            center,k,cast,r=((-102,47),23,'CU',186) if speaker=='C' or (speaker=='U' and other=='C') else ((-102,32),23,'UM',182)
            other=cast.replace(speaker,'')
        elif speaker in 'RY' or speaker=='P' and n in range(37,41):
            center,k,cast,r=(30,54),47,'PYR',175
        elif speaker in 'BFPG':center,k,cast,r=(9.5,50.9),54,'BFGP',183
        elif speaker in 'XKDJ':center,k,cast,r=(124.6,37.7),52,'XKDJ',148
        x,y=xy(HOME[speaker],center,k);cx=.4*x;cy=.61*y-47
    if n in (2,23,33,46,77,98,111,125,139) and change==None:
        z,dx,roll=lens(t,[(a+.28,'punch')],3)
    camera(cx,cy,z,dx,roll)
    m.g.drawImage(m.load(tile(center,k,active)),-1500,-950,s.SamplingOptions(s.FilterMode.kLinear))
    tx,ty=xy(TX,center,k);ct=clocktx(t)
    if ct and abs(tx)<1550 and abs(ty)<1000:texas(ct,tx,ty,k*.059)
    if detail and n<=108:ruler(330-143*sin(p*pi),-164+65*p,1.48,-22-24*p)
    m.caller=other;m.tall=False;m.reaction=n%5;m.length=b-a
    tracks={}
    model=None
    for c in sorted(cast,key=lambda c:c==speaker):
        if (c in 'RY' and active>=1) or (c=='K' and active>=2) or (c=='F' and active>=3):continue
        lead=c==speaker
        x,y=xy(HOME[c],center,k)
        goal=other if lead else speaker
        if c in 'CM' and len(cast)>1 and change==None:goal='U'
        if c=='U' and len(cast)>1:goal=cast.replace('U','')[0]
        look=xy(HOME[goal],HOME[c],k)
        if use_prop and len(cast)==1:look=(cx,0)
        if pacific:look=xy(HOME['J' if c=='K' else 'K'],HOME[c],k)
        sign=1 if look[0]>=0 else -1
        face=CAST[c][1]
        if '?' in say and lead:face='doubt' if c=='U' else 'nervous'
        if '!' in say:face='stern' if lead else 'panic'
        if change!=None:face='panic' if c in 'FRKY' else 'knowing' if c=='P' else 'nervous'
        if n in (2,28,31,77,111,118):face='innocent'
        if n in (46,61,125):face='dry'
        keys=performance(c,lead,face,say,a,b,sign)
        if pacific and c=='J':keys=[(pac+.17,'panic',1)];face='panic'
        size=r*(1 if lead else .77)
        if c in 'DK' and len(cast)>1:size=min(size,2*k)
        motion=pose(c,t,keys)
        tracks[c]=(motion[0]*size,motion[1]*size,motion[3],face)
        actor(c,t,(x,y,size),motion,look,face,book['volume'][frame] if lead and a<=t<b else 0,.82 if lead else .72,minimal=c in 'UC')
        if not lead and face=='panic':burst(x-sign*size,y-size,t,a+.28)
    if use_prop and len(cast)==1 and not pacific and change==None:
        model=tweak.get("model",BY_LINE[n])
        push(672 if cx>0 else -672,-116+11*sin(5*t),1.54*tweak.get("scale",1)*(.86+.14*zoom(p,0,.14)),4*sin(3*t)+tweak.get("tilt",0));draw_model(model,t,p);end()
    end()
    if pacific:effects(t-pac+227.16)
    if change!=None and rev==None:effects(t)
    rec(0,0,1920,1080,0,m.rad(960,540,1190,'00041531','00041531','76041531' if pacific else '35041531'))
    if frame<125 or t-ts[6]<2 and t>=ts[6] or 0<=t-ts[21]<2 or 0<=t-ts[102]<2:
        tag='24 HOURS EARLIER' if t>=ts[6] and t<ts[21] else '09 MIN LEFT' if t>=ts[102] else 'NIGHT DESK' if t>=ts[21] else 'INCOMING CALL'
        rec(45,40,497,119,22,'ed10182d');m.label(tag,270,92,35,'ffdf68')
    if n==139:m.g.clear(m.col('080e1a'))
    assert m.g.getSaveCount()==1
    if width==960 and n!=139:
        monitor.frame(frame,n,speaker,(center,k,round(cx/32),round(cy/32)),tracks,model)
    text.draw(m.g,t)
    return canvas.makeImageSnapshot()
cam.draw=draw
i=int(sys.argv[1])
lo,hi=bounds[i:i+2]
review=[round(30*(a+.44*(b-a))) for n,sc,c,a,b,say in lines if lo<=round(30*(a+.44*(b-a)))<hi]
cam.movie('part'+str(i),lo,hi,960,3,review)

if monitor.shots:monitor.save(Path('../checks')/f'track{i}.json')
