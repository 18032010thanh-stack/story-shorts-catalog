"""Countryballs Studio 3.1.1 • long-form preview. Requires the hosted Studio runtime."""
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
def make_bg(tag,pair,area,phase):
    name='cb_'+tag+str(phase)
    if not Path(name+'.png').exists():
        old=sys.argv[:]
        previous_canvas=m.g
        try:
            sys.argv=['atlas.py','0']
            runpy.run_path('atlas.py',init_globals={'cinema_zone':(name,area),'requested_pair':pair,'story_phase':phase})
        finally:
            sys.argv=old
            m.g=previous_canvas
    return name
@lru_cache(96)
def asset(tag,phase):
    if tag in D.get('stages',{}):
        layout=D['stages'][tag]
        return make_bg(tag,layout['pair'],tuple(layout['zone']),phase)
    if tag=='North':return make_bg(tag,'UC',(-102,40.5,13.22,''),phase)
    if tag=='France':return make_bg(tag,'FG',(2.6,46.5,72,''),phase)
    if tag=='Texas':return make_bg(tag,'UM',(-99.95,31.6,41,''),phase)
    return make_bg(tag,tag+('U' if tag!='U' else 'B'),'land'+tag,phase)
def background(tag,phase=0,x=960,y=540,z=1):
    push(x,y,z)
    target=m.g
    tile=m.load(asset(tag,phase))
    assert target is m.g, "Map generation took over the scene canvas"
    m.g.drawImage(tile,-1500,-950,s.SamplingOptions(s.FilterMode.kLinear))
    end()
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
    background('France',0,0,0,1.21)
    if level>=2 and 16.74<t<17.38:
        u=beat(t,16.74,16.98,17.38)
        for j in range(19):
            push(0,0,1,j*360/19)
            poly([(0,-430+48*u),(-21,-1240),(21,-1240)],'%02xffffff'%int(157*u))
            end()
    actor('G',t,(554,-406,172),track('G',t),(-540,360),'panic' if t>16.68 else 'nervous',0)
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
    background('North',0,0,0,22.8/13.22)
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
def border(t,who,amp,level):
    after=t>=443.36
    left='U' if after and t<449.49 else 'C'
    z,shake,roll=focus(t,level)
    aim=0
    if level>=2:
        for at,direction in [(298.1,-1),(302.77,1),(307.54,-1),(379.51,-1),(383.96,1),(443.4,-1),(447.11,1),(449.5,-1)]:
            aim+=direction*beat(t,at,at+.37,at+2.25)
        z+=abs(aim)*.126
    camera(159*aim,-26,z,shake,roll)
    background('Texas',0,0,0,1.15)
    if level==3:texas(t,-33,-36,2.44)
    elif t>=304.88:
        push(0,0,1.55);m.holiday('crooked',t,.5);end()
    for c,spot,side in [(left,(-532,36,205),1),('M',(516,72,194),-1)]:
        target=(1.*side,-.15)
        reaction='dry'
        if c=='U':reaction='doubt'
        if c=='M':
            reaction='nervous' if 379<t<447.1 else 'wink' if 447.1<t<449.6 else 'knowing'
            if t<307.1 or 384<t<387.4:target=(-1,.43)
        if c=='C':
            reaction='panic' if 307.4<t<390 else 'innocent'
        if level==3 and c=='M':
            act=state(t)[0]
            if act in ['measure','lever','hide']:
                u=(zoom(t,300.32,301.14)*(1-zoom(t,305.27,306.34)) if t<380 else beat(t,383.94,384.93,385.68) if t<400 else 1-zoom(t,447.35,448.16))
                ruler(spot[0]-60-199*u,spot[1]-64-135*u,1.06+.50*u,-70+55*u)
        actor(c,t,spot,track(c,t),target,reaction,only(c,who,amp),.92,minimal=True)
    if level>=2:burst(108,-191,t,385.6);burst(-245,-156,t,445.56)
    end()
def general(t,row,who,amp,level):
    a,b=row['pair'];d=t-row['start'];duration=row['stop']-row['start'];p=d/duration
    speak=row['speaker'];mate=row['reaction'];v=row['view']
    prop,_,hand=row['prop'].partition('@')
    m.caller=mate;m.tall=False;m.reaction=row["id"]%5;m.length=duration
    phase=sum(t>=mark for mark in D['mapChanges']) if usa else 0
    motion=pose(speak,t,row['motion'])
    peak=row['motion'][0][0]
    z,dx,roll=lens(t,[(peak,row['lens'])],level,motion[0]*230)
    pan=0
    if level>=2 and row['lens']=='drift':pan=36*(p-.45)
    if level>=2 and row['id'] in (4,22,36,49,55,64,79,84,96,125,150,159,170,184):
        pan+=154*(1-zoom(d,0,.17))
    # Keep regional casts on one axis. The two speakers drive the frame,
    # the other players are silent witnesses with their own reaction delay.
    if usa and v=='pair' and set(row['pair']) in ({'U','C'},{'U','M'}):
        canada='C' in row['pair']
        places={'U':(32,36,193),'M':(-18,525,146),'C':(-114,-495,168)}
        cx,cy=(-42,-220) if canada else (4,286)
        camera(cx,cy,.765*z,dx,roll)
        background('North',0,0,0,22.8/13.22)
        for c,partner in ((a,b),(b,a)):
            x,y,r=places[c]
            tx,ty,_=places[partner]
            gesture=motion if c==speak else pose(c,t,[(peak+.19,'nod',1 if tx>x else -1)])
            face=('panic' if row['mood']=='!' else 'smile' if c==speak else 'doubt' if c=='U' else 'nervous')
            actor(c,t,places[c],gesture,(tx-x,ty-y),face,only(c,who,amp),.72,minimal=True)
        end();return
    stage=next((key for key,block in D.get('stages',{}).items() if row['id'] in block['shots']),None) if usa else None
    if stage:
        layout=D['stages'][stage]
        places=layout['cast']
        assert speak in places and mate in places
        x,y,r=places[speak];tx,ty,_=places[mate]
        lead=.23+.15*zoom(d,.09,.5)
        camera(x*lead+pan*.35,y*.68-58,z*1.04,dx,roll)
        background(stage,phase,0,0,1)
        for c in sorted(places,key=lambda c:c==speak):
            xx,yy,rr=places[c]
            if (phase>=1 and c in 'RY') or (phase>=3 and c=='F') or (phase>=2 and c=='K'):continue
            leadrole=c==speak
            gaze=(tx-x,ty-y) if leadrole else (x-xx,y-yy)
            sign=1 if gaze[0]>0 else -1
            face={'+':'smile','-':'dry','?':'nervous','!':'stern'}[row['mood']] if leadrole else ('panic' if d>.18 and row['mood']=='!' else 'nervous')
            if not leadrole and c=='P' and phase>0:face='knowing'
            wait=.17 if c==mate else .36
            gesture=motion if leadrole else pose(c,t,[(peak+wait,'recoil' if c==mate and row['mood']=='!' else 'nod',sign)])
            actor(c,t,(xx,yy,rr*(1.17 if leadrole else .94)),gesture,gaze,face,only(c,who,amp),.82 if leadrole else .64,hand if leadrole else '')
            if c==mate and level>=2 and row['mood']=='!':burst(xx-sign*rr,yy-rr,t,peak+.14)
        end();return
    camera(960+pan,540,z,dx,roll)
    def perform(c,x,y,r,side):
        islead=c==speak
        face={'+':'smile','-':'dry','?':'nervous','!':'stern'}[row['mood']]
        if c=='U':face='smile' if row['mood']=='+' else 'stern'
        if not islead:face='panic' if row['mood']=='!' and d>.21 else ('doubt' if c=='U' else 'dry' if row['mood']=='+' else 'nervous')
        if islead and prop in ('sos','siren','trip','danger','dead','missing'):face='panic'
        keys=[(peak+.195,'recoil' if row['mood']=='!' else 'nod',side)]
        movement=motion if islead else pose(c,t,keys)
        if usa and level==3 and c=='P' and t>162.8 and islead:
            face='knowing' if row['mood']=='+' else 'stern'
        actor(c,t,(x,y,r),movement,(side,.11 if islead else -.12),face,only(c,who,amp),.78 if r>226 else .92,hand if islead else '')
        if not islead and level>=2 and row['mood']=='!':burst(x-172*side,y-r,t,peak+.09)
    if v=='pair':
        split=960+(1 if speak==a else -1)*64
        for c,left,right,side in ((a,-420,split,1),(b,split,2340,-1)):
            x=split-480*side
            push();m.g.clipRect(m.R(left,-400,right,1480))
            background(c,phase,x,582,1.13)
            perform(c,x,580,217 if c==speak else 191,side)
            end()
        line((split,-200),(split,1280),K,16);line((split,-200),(split,1280),W,6)
        if prop in ('clock','empire','danger','radar','siren','trip','neighbors','peace','hotline','glasses','vote','dove','world','nap','airplane','korea','remaining','missing','papers'):
            push(split,669,1.17*(.87+.13*zoom(d,0,.23)),3*sin(t*3));m.obj(prop,t,p);end()
    else:
        sign=1 if a==speak else -1
        x=960-sign*(114 if v=='solo' else 355)
        background(speak,phase,x,583,1.25 if v=='duo' else 1.44)
        perform(speak,x,613,252 if v=='solo' else 226,sign)
        if v!='solo' or prop in ('trip','papers','year','attack','siren'):
            size=1.42 if v=='solo' else 2.24
            push(960+sign*(529 if v=='solo' else 410),523+13*sin(4*t),size*(.78+.22*zoom(d,0,.25)+.1*pulse(d,.24,.09)),3*sin(2*t))
            m.obj(prop,t,p);end()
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
    elif 109<=q['id']<=114 or 140<=q['id']<=142 or 165<=q['id']<=167:border(t,who,amp,level)
    else:general(t,q,who,amp,level)
    if level>=2:
        m.rec(0,0,1920,1080,0,m.rad(960,500,1200,'00071728','00071728','33071728'))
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
