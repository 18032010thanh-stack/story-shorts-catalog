from math import hypot, ceil
from cinema import *
import cinema as cam
from cast340 import CAST,performance
from objects import prop,navy
from speech_motion import speech_pose, startled
from camera_plan import layout, dip_opacity
from prop_timing import active_prop, zip_visible
from prop_registry import stage_anchor
ep=book['project']['name']
part=int(sys.argv[1])
events=book['rows']
width=int(os.environ.get('STUDIO_WIDTH','960'))
assert width in (960,1920)

def draw(frame,level,width):
    t=frame/30
    i=max(0,bisect_right(starts,t+.00001)-1)
    row=events[i];n=row['id'];a=row['a'];b=row['b'];p=clip((t-a)/(b-a))
    cast=row['cast'];lead=cast[0];obj=active_prop(row,t);cue=row['fx'];say=row['text']
    managed='prop_timing' in row
    if row.get('impact_at',a)>t:cue=''
    shot=s.Surface(width,width*9//16);m.g=shot.getCanvas();m.g.scale(width/1920,width/1920);m.g.clear(m.col('1b9afa'))
    duo=len(cast)==2
    origin=HOME[lead]
    k=dict(U=31,C=24,M=43,G=86,B=97,J=76,P=78,F=75,D=119,X=29)[lead]
    radius=232 if n%4 else 260
    anchor=stage_anchor(ep,row)
    if duo or anchor:
        loc_a,loc_b=(HOME[c] for c in anchor[0]) if anchor else (origin,HOME[cast[1]])
        origin=tuple((x+y)/2 for x,y in zip(loc_a,loc_b))
        h,v=xy(loc_a,loc_b,1)
        k=min(99,563/max(1,abs(h)),414/max(1,abs(v)),492/max(1,hypot(h,v)))
        radius=169
    side=1 if (n//3+row['chapter'])%2 else -1
    if duo:side=1 if xy(HOME[lead],origin,k)[0]>0 else -1
    reaction=not duo and not cue and (n%5==0 or (i>0 and events[i-1]['prop']==obj and n%2==0))
    cx=side*(272 if duo else 318);cy=-23 if duo else -63
    if obj in ('hat','splitrule','tree','globe','warning','water'):reaction=False
    if reaction:cx=0;cy=-38;radius=283
    # Stage the prop first so camera movement reveals a stationary object.
    ox=cx+side*(480 if duo else 383);oy=-54+16*sin(4*t)
    if anchor:
        country,lon,lat=anchor[1]
        ox,oy=xy((HOME[country][0]+lon,HOME[country][1]+lat),origin,k)
    elif obj=='queue_sign':
        px,py=xy(HOME['U'],origin,k)
        ox,oy=px+side*245,py-20
    draw_cast=cast
    z=1.;shake=angle=0.
    if 'camera' in row:
        mode, move = row['camera']
        reaction = mode == 'close'
        if mode == 'insert':
            draw_cast = ''
        listener = xy(HOME[cast[1]], origin, k) if mode == 'reaction' else None
        if mode == 'reaction':
            draw_cast = cast[1:]
            reaction = True
        if mode == 'establish':
            radius *= .87
        track = layout(row, cx, cy, ox, -54, side, listener)
        _,cx,cy,z = cam.shot_at([track],max(a,t))
        if move == 'shock' or move is None and cue in {'gasp','slam','snap','splash'}:
            effect = 'snap' if cue == 'snap' else 'shock'
            impact,shake,angle = lens(t,[(row.get('impact_at',a+.18),effect)],level)
            z *= impact
    elif cue in ('gasp','slam','snap','splash'):
        z,shake,angle=lens(t,[(a+.1,'shock' if cue!='snap' else 'snap')],3)
        shake+=29*sin(58*(t-a))*exp(-4*max(0,t-a)) if t>=a else 0
    elif cue=='rewind':angle=2.7*sin(9*t);shake=14*sin(35*t)
    elif row['first']:z=1+.055*(1-zoom(t,a,a+.6))
    camera(cx,cy,z,shake,angle)
    m.g.drawImage(m.load(tile(origin,k,0)),-1500,-950,s.SamplingOptions(s.FilterMode.kLinear))
    if ep in ('EP03','EP04'):
        from atmosphere import background
        background(ep,row,t,p,cx,cy,origin,k)
    poses={}
    if ep=='EP02' and obj=='sea':
        for j in range(11):disk(52*j-259,30+sin(t*6+j)*15,51,'b132dbff')
    m.caller=cast[-1];m.tall=False;m.reaction=n%5;m.length=b-a
    for c in reversed(draw_cast):
        speaker=c==lead
        x,y=xy(HOME[c],origin,k)
        look=xy(HOME[cast[1] if speaker else lead],HOME[c],k) if duo else (ox-x,oy-y)
        if reaction:look=(-250*side,75*sin(5*t))
        face=CAST[c][1]
        if '?' in say and speaker:face='doubt'
        if cue in ('gasp','splash','slam') or '!' in say:face='stern' if speaker and cue=='slam' else 'panic'
        if '[dryly]' in row['raw'] or '[deadpan]' in row['raw']:face='dry'
        if obj=='mute' and c=='U':face='panic'
        sign=1 if look[0]>=0 else -1
        keys=performance(c,speaker,face,row['raw'],a,b,sign)
        if not speaker and b-a>2.7:keys.append((b-.42,'lean' if n%2 else 'nod',-sign))
        if cue=='rewind':keys=[(a+.32,'snap',-sign),(a+.94,'reply',sign)]
        if cue in ('splash','slam') and speaker:keys=[(a+.24,'panic',sign),(a+.92,'recoil',-sign)]
        tt=a+.2 if obj=='freeze' and not speaker else t
        if startled(cue, row['raw'], speaker):
            if cue == 'gasp':
                keys = [(a + min(.25, (b-a)*.45), 'panic', sign)]
            motion = pose(c,tt,keys)
        else:
            motion = speech_pose(tt, a, b, sign, speaker, n)
        r=radius*(1 if speaker else .88)
        poses[c]=(motion[0]*r,motion[1]*r,motion[3],face)
        amp=book['volume'][frame] if speaker and a<=t<b else 0
        actor(c,tt,(x,y,r),motion,look,face,amp,.84 if speaker else .71,minimal=c in 'UC' or (c=='M' and obj=='hat' and not reaction))
    close=not duo and cue=='click' and t>b-.18
    scale=1.31 if duo or anchor else 1.59
    push(ox,oy-22,scale*(.86+.14*zoom(p,0,.1))*(1.19 if close else 1),3*sin(t*3))
    if obj is not None and (managed or not reaction):
        prop(obj,t,p,row)
        if zip_visible(row,t):
            opening=clip((t-row['prop_timing'][0])/.9)
            gap=66*opening
            poly([(-gap,-146),(gap,-146),(0,110)],navy)
            for j in range(10):
                for d in (-1,1):
                    u=(1-j/10)*gap*d;v=-138+25*j
                    rec(u-8,v,u+8,v+10,2,'ffe130')
    end()
    end()
    rec(0,0,1920,1080,0,m.rad(960,540,1200,'00041531','00041531','44041531'))
    if row['first'] and t<a+1.7:
        title=book['chapters'][row['chapter']-1].upper()
        if row['chapter']==1:
            title={'EP02':'01   UNIVERSAL REMOTE','EP03':'02   WEATHER EXCHANGE','EP04':'03   WET PAINT'}.get(ep,title)
        rec(36,34,72+len(title)*23,105,18,'e9162848')
        m.label(title,54+len(title)*11.5,80,30,'fff09a')
    if cue=='rewind':
        for q in range(3):rec(0,(t*640+q*387)%1080,1920,(t*640+q*387)%1080+11,0,'40ffffff')
    next_row=events[i+1] if i+1<len(events) else None
    incoming = row.get('camera',[None,None])[1]=='dip' and i>0
    outgoing = next_row is not None and next_row.get('camera',[None,None])[1]=='dip'
    opacity = dip_opacity(t,a,next_row['a'] if next_row else b,incoming,outgoing)
    if opacity:
        rec(0,0,1920,1080,0,f'{opacity:02x}07101c')
    assert m.g.getSaveCount()==1
    return shot.makeImageSnapshot()
def check_prop_frames():
    checked = set()
    for i, row in enumerate(events):
        if 'prop_timing' not in row:
            continue
        at, _, _ = row['prop_timing']
        key_times = [at, *(row[key] for key in ('bench_at', 'bakery_at') if key in row)]
        frames = [ceil(mark * 30) + delta for mark in key_times for delta in (-1, 1)]
        frames.extend((ceil(row['a'] * 30) - 1, ceil(row['a'] * 30)))
        if i + 1 < len(events):
            cut = ceil(events[i + 1]['a'] * 30)
            frames.extend((cut - 1, cut))
        for frame in sorted(set(frames)-checked):
            if 0 <= frame < book['frames']:
                try:
                    draw(frame,3,480)
                except Exception as exc:
                    raise RuntimeError(f"{ep} {row['cue']} prop check at frame {frame}") from exc
                checked.add(frame)
    return len(checked)


cam.draw=draw
checked = check_prop_frames()
if '--check-props' in sys.argv[2:]:
    print(f'{ep}: {checked} prop and cut frames drawn')
else:
    marks=[round((r['a']*.56+r['b']*.44)*30) for r in events]
    cam.movie('part'+str(part),0,book['frames'],width,3,marks)
