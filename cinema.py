"""Countryballs Studio 3.2.0 • long-form preview. Requires the hosted Studio runtime."""
import os,sys,runpy,json,subprocess as sp
from bisect import bisect_right
from pathlib import Path
from functools import lru_cache
from PIL import Image
from stage import *
from dialogue import Captions,shot_at,export_srt
assert not m.shorts and os.getenv('RUNNER_ENVIRONMENT')=='github-hosted'
book=read('score')
fps=book['fps']
usa=book.get('project',{}).get('name')=='USA-Day-Off'
rows=book['shots']
starts=[row['start'] for row in rows]
text=Captions(book)
clock=text.starts
from world import *
def camera(cx,cy,z,shake,angle):
    push(960+shake,540,z,angle);m.g.translate(-cx,-cy)
def sheet_time(t):
    return rows[max(0,bisect_right(starts,t)-1)]
def track(c,t):
    return pose(c,t,D['beats'].get(c,[]))
def focus(t,level):
    return lens(t,D['accents'],level)
def only(c,who,amp):
    return amp if c==who else 0.
def burst(x,y,t,at):
    u=(t-at)/.36
    if not 0<u<1:return
    for j in range(3):
        push(x,y,1,j*29-31)
        line((0,-10-21*u),(0,-10-21*u-59*sin(pi*u)),K,17*sin(pi*u))
        line((0,-10-21*u),(0,-10-21*u-59*sin(pi*u)),'ffe943',9*sin(pi*u))
        end()
def france(t,who,amp,level):
    z,dx,roll=focus(t,level)
    camera(0,-63,z,dx,roll)
    land(HOME['F'],71,t)
    if level>=2 and 16.74<t<17.38:
        u=beat(t,16.74,16.98,17.38)
        for j in range(19):
            push(0,0,1,j*360/19)
            poly([(0,-430+48*u),(-21,-1240),(21,-1240)],'%02xffffff'%int(157*u))
            end()
    actor('G',t,(*xy(HOME['G'],HOME['F'],71),172),track('G',t),(-540,360),'panic' if t>16.68 else 'nervous',0)
    actor('F',t,(0,0,260),track('F',t),(-1,.08),'wink' if t<16.8 else 'knowing',amp,scale=.82)
    if level==3:
        for j,at in enumerate([16.73,16.83,16.93]):
            u=clip((t-at)/.62)
            if 0<u<1:
                push(234+295*u+55*j,130-225*sin(pi*u)-121*j,.92,250*u)
                disk(0,0,50,'ffbd23');disk(0,0,50,K,6);disk(0,0,39,'fff0a0',6)
                m.label('$',0,19,54,K);end()
        burst(430,-465,t,17.)
    end()

def north(t,who,amp,level):
    idx,x,y,z=shot_at(D['north'],t)
    pos={'U':(32,36,193),'M':(-18,525,146),'C':(-114,-495,168)}
    pos={c:(*xy(HOME[c],(-102,40.5),22.8),v[2]) for c,v in pos.items()}
    cast=['CUM','CUM','U','CUM','C'][idx]
    mix=curve(t,D['eyes'])
    zoom_in,sway,roll=focus(t,level)
    if level>=2:
        for at in (71.08,82.70):
            if 0<t-at<.57:
                roll+=1.84*sin((t-at)/.57*2*pi)
                sway+=19*sin((t-at)/.57*2*pi)
        if idx in (0,3):y-=46*track('C',t)[1]*(1-zoom(y,-130,165))
        if idx==2:y-=60*track('U',t)[1]
    z*=zoom_in
    camera(x,y,z,sway,roll)
    land((-102,40.5),22.8,t)
    for c in cast:
        xx,yy,r=pos[c];cy=540+(yy-y)*z
        if idx in [0,3] and ((c=='C' and cy<-200) or (c=='M' and cy>1240)):continue
        motion=track(c,t)
        if c=='U':
            look=(-.29+.19*mix,-1+2*mix)
            if 75.18<t<76.15:look=(0,0)
            face='smile' if t<74.76 else 'stern' if t<79.52 else 'doubt'
        elif c=='C':
            look=(.28,1)
            face='nervous' if t<68.41 else 'knowing' if t<71.1 else 'dry' if t<74.8 else 'nervous' if t<79.52 else 'innocent' if t<84.69 else 'panic'
        else:
            look=(.11,-1)
            face='smile' if t<71.08 else 'dry' if t<75.05 else 'panic' if t<82.55 else 'wink'
            if level==3 and 83.56<t<84.07:look=(1,.2);face='knowing'
        if level==3 and c=='M' and state(t)[0]=='peek':
            u=beat(t,83.16,83.66,84.7)
            ruler(xx+80+142*u,yy+50-100*u,1.12,-64+40*u)
        scale=.60 if idx==1 or (idx==3 and c=='U') else .85
        actor(c,t,pos[c],motion,look,face,only(c,who,amp),scale,minimal=True,
              blink_at={'C':[68.3,70.18,73.8,79.46,82.62,84.62],'M':[71.04,72.87,75.33,78.94,82.55,84.5],'U':[]}[c])
    if level>=2:
        burst(166,390,t,77.06);burst(103,-628,t,84.72)
    end()
def general(t,row,who,amp,level):
    n=row['id'];c=row['speaker'];mate=row['reaction'];d=t-row['start']
    p=d/(row['stop']-row['start']);peak=row['motion'][0][0]
    prop,_,hand=row['prop'].partition('@')
    m.caller=mate;m.tall=False;m.reaction=n%5;m.length=row['stop']-row['start']
    center,k,cast,r=frame_plan(row,t) if usa else (HOME[c],55,c,228)
    takeover=next((at for at in D["mapChanges"] if at-.68<=t<at+.68),None) if usa else None
    detail=usa and (300.3<=t<301.92 or 303.97<=t<306.9 or 382.5<=t<386.7 or 444.8<=t<446.95 or 447.3<=t<448.55)
    if detail:center,k,cast=TX,56,''
    elif usa and n in (109,110,111,112,113,114,140,141,142,165,166,167):
        center,k,cast,r=(HOME['C'],28,'C',221) if c=='C' else ((-102,32),23,'UM',154)
    origin=xy(HOME[c],center,k)
    if usa and 298<=t<387.39 and c=='M' and not detail:
        center,k,cast,r=HOME['M'],44,'M',211
    cx=cy=dx=roll=0;z=1
    if cast and takeover is None:
        cx=origin[0]*.34;cy=origin[1]*.68-54
        if takeover is None and len(cast)==1 and row['view']=='duo':cx=273 if row['pair'][0]==c else -273
    if level>=2:
        if takeover is None and n in (15,49,64,87,125,150,159,177,184):
            z,dx,roll=lens(t,[(peak,'impact')],level)
        if n in (46,68,121,129):cx+=85*(zoom(d,.12,.76)-.5)
        if n==83 and usa:
            cx=-390+775*zoom(t,227.035,227.235)
            cy=-207+396*zoom(t,227.035,227.235)
            dx=shock(t);z=1.04
        if detail:z=1+.055*beat(t,305,305.35,306.2)
    camera(cx,cy,z,dx,roll)
    land(center,k,t if usa else 0)
    if detail:
        if 300.32<=t<306.32 or 383.94<=t<385.64 or 447.25<=t<448.16:
            u=zoom(t,300.32,301.1)*(1-zoom(t,305.31,306.32)) if t<380 else beat(t,383.94,384.65,385.64) if t<400 else 1-zoom(t,447.3,448.16)
            ruler(474-245*u,243-311*u,1.75,-60+39*u)
        if 385.6<t<386.25:burst(201,-172,t,385.6)
    elif takeover is not None and t>=takeover:
        u=zoom(t,takeover,takeover+.27)
        push(0,-150+120*u,.5+.42*u+.14*pulse(t,takeover+.29,.08),-10+10*u)
        m.obj('crown',t,u);end()
    for role in sorted(cast,key=lambda a:a==c):
        if usa and not alive(role,t):continue
        x,y=xy(HOME[role],center,k)
        lead=role==c;goal=mate if lead else c
        if n==83 and lead:goal='J'
        look=xy(HOME[goal],HOME[role],k)
        if role=='M' and 298<t<452:look=xy(TX,HOME[role],k)
        side=1 if look[0]>=0 else -1
        face={'+':'smile','-':'dry','?':'nervous','!':'stern'}[row['mood']] if lead else ('panic' if d>.19 and row['mood']=='!' else 'nervous')
        if role=='P' and not lead and t>163:face='knowing'
        if n==83 and role=='J':face='panic'
        if takeover is not None:
            face='panic' if role in 'RYKF' else 'knowing' if role=='P' else 'nervous'
            look=xy(center,HOME[role],k)
        at=227.26 if n==83 and role=='J' else peak+(.18 if role==mate else .34)
        action=pose(role,t,row['motion'] if lead else [(at,'recoil' if face=='panic' else 'nod',side)])
        if usa and n in (109,110,111,112,113,114,140,141,142,165,166,167):action=track(role,t)
        if takeover is not None:
            action=pose(role,t,[(takeover-.19,'recoil',side)] if role in 'RKFY' else [(takeover+.18,'hop',side)])
        rr=r if lead or takeover is not None else r*.76
        if role in 'DK' and len(cast)>1:rr=min(rr,k*2.06)
        if n==83 and role=='K':
            push(x-199,y+64,.87);m.obj('danger',t,p);end()
        actor(role,t,(x,y,rr),action,look,face,only(role,who,amp),.85 if lead else .66,hand if lead else '',minimal=role in 'UCM')
        if not lead and role==mate and row['mood']=='!':burst(x-side*rr,y-rr,t,at)
    if takeover is None and len(cast)==1 and row['view']=='duo' and prop not in ('clear','empire','missing','korea','takeover','wipe','france','theft','restoretx','crooked','alaska','neighbors'):
        push(667 if cx>0 else -667,-43+11*sin(t*5),1.94*(.79+.21*zoom(d,0,.2)),3*sin(3*t));m.obj(prop,t,p);end()
    end()
def draw(frame,level,width):
    t=frame/fps
    q=sheet_time(t)
    i=bisect_right(clock,t+1e-8)-1
    who=text.rows[i][2] if i>=0 and t<text.rows[i][1] else ''
    amp=book['volume'][frame] if who else 0
    canvas=s.Surface(width,width*9//16);m.g=canvas.getCanvas()
    m.g.clear(m.col('15a3ed'));m.g.scale(width/1920,width/1920)
    if not usa:general(t,q,who,amp,level)
    elif 67.4<=t<85.3:north(t,who,amp,level)
    elif 12.9<=t<17.4:france(t,who,amp,level)
    else:general(t,q,who,amp,level)
    if level>=2:
        if usa and 225.9<t<227.8:m.rec(0,0,1920,1080,0,m.rad(960,540,1140,"00190019","05190019","a3190019"))
        m.rec(0,0,1920,1080,0,m.rad(960,500,1200,'00071728','00071728','33071728'))
    if usa and level>=2:effects(t)
    if usa:m.hour_mark(t)
    assert m.g.getSaveCount()==1, (t,"unbalanced camera")
    text.draw(m.g,t)
    return canvas.makeImageSnapshot()

def movie(name,lo,hi,width,level,review):
    print(name,lo,hi,width,level,flush=True)
    cmd=f'ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s {width}x{width*9//16} -r {fps} -i - -vf scale=out_color_matrix=bt709,format=yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -threads 3 -preset veryfast -crf 17 -g {fps} ../build/{name}.mp4'.split()
    sheets=Image.new('RGB',(4*352,((len(review)+3)//4)*198))
    text.seen.clear()
    with sp.Popen(cmd,stdin=sp.PIPE) as proc:
        for frame in range(lo,hi):
            snap=draw(frame,level,width)
            if frame in review:
                j=review.index(frame)
                pic=Image.fromarray(snap.toarray(colorType=s.ColorType.kRGBA_8888_ColorType))
                sheets.paste(pic.resize((352,198),Image.Resampling.LANCZOS),(j%4*352,j//4*198))
            proc.stdin.write(snap.tobytes())
        proc.stdin.close();assert proc.wait()==0
    expected={i for i,(a,b,*_) in enumerate(text.rows) if lo/fps<=a and b<=hi/fps}
    assert expected<=text.seen,expected-text.seen
    sheets.save('../checks/'+name+'.jpg',quality=91)
    Path('../checks/'+name+'.json').write_text(json.dumps(dict(frames=hi-lo,captions=sorted(text.seen),fps=fps)))
def run(part):
    if part=='tests':
        assert usa,'The 7 preview cuts belong to USA-Day-Off'
        for name,(lo,hi) in D['clips'].items():
            for level in ([1,2,3] if name=='North' else [3]):
                title=name+str(level)
                marks=[i/100 for i in [6781,6867,6990,7080,7136,7229,7357,7468,7550,7649,7704,7828,7930,7989,8034,8136,8235,8275,8296,8362,8412,8455,8472,8489]] if name=='North' else [lo+(hi-lo)*(i+.45)/16 for i in range(16)]
                movie(title,round(lo*fps),round(hi*fps),1280,level,[round(t*fps) for t in marks])
    else:
        part=int(part)
        section=[r for r in rows if (r['chapter']-1)//book['project'].get('chapterGroup',2)==part]
        frames=[round((r['start']*.55+r['stop']*.45)*fps) for r in section]
        movie('part%d'%part,round(section[0]['start']*fps),round(section[-1]['stop']*fps),960,3,frames)
if __name__=='__main__':run(sys.argv[1])
