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

def ticket(t,p,txt,barcode=False):
    h=146+94*zoom(p,0,.44)
    rec(-134,-114,134,101,23,'26344b');rec(-134,-114,134,101,23,K,7)
    rec(-106,-65,106,-25,7,K);disk(90,59,10,'68ff9c')
    push(0,-46)
    poly([(-92,0),(92,0),(92,h)]+[(92-11.5*i,h-10*(i%2)) for i in range(1,17)],'fff6d5')
    line((-92,0),(-92,h),K,4);line((92,0),(92,h),K,4)
    m.label(txt,0,42,24,K)
    for j in range(3):line((-68,67+j*18),(65-j*13,67+j*18),'977961',5)
    if barcode:
        for j in range(26):
            x=-66+5*j;line((x,116),(x,143),K,1+(j*7)%4)
        y=126+19*sin(t*13);line((-84,y),(84,y),'ff2134',6)
    end()

def item(n,t,p):
    if n in (8,9,10,134,135,136,137):
        rec(-170,-39,170,53,40,'e19035');rec(-173,-8,173,22,12,'642928')
        for j in range(8):disk(-145+41*j,0,18,'55b838')
        rec(-173,-67,173,-3,32,'ffca65');rec(-173,-67,173,-3,32,K,5)
        for j in range(6):line((-121+46*j,-54),(-135+46*j,-27),'bd792a',6)
        if n==137:ticket(t,p,'SCAN',True)
    elif n in (41,42,43,44,45,62,64,65,66,67,68,129):
        rec(-174,-91,174,92,18,'1f293f');rec(-150,-65,150,65,12,'35d4af' if n==129 else 'ffb62f')
        m.label('CLOSE ALL' if n==129 else 'HOLD LAND' if n>60 else 'TAKE IT' if n!=42 else 'REJECT',0,12,36,K)
    elif n in (53,54,55,56,57,58,59,63,128):
        for j in range(3):
            push(-95+j*92,31*sin(6*t+j),1,-14);oval(0,0,27,18,K);line((22,0),(22,-90),K,11);line((22,-90),(59,-68),K,12);end()
    elif n in (61,):
        u=beat(p,0,.15,.41);rec(-76,-5,76,77,27,W);rec(-76,-5,76,77,27,K,5)
        oval(0,-10-125*u,76,18,'a74c15')
    elif n in (16,124,125):m.obj('pencil',t,p)
    elif n in (79,118,132):m.sombrero()
    elif n in (85,86):ruler(0,0,1.35,-23)
    else:ticket(t,p,'TX-001' if n<=6 or 74<=n<89 or n>=103 else 'RETURN' if n>=69 else 'HELP',n>=89)

props=set([1,4,6,8,9,10,13,15,16,17,25,27,29,37,41,42,44,45,53,54,55,57,59,61,62,65,66,68,72,75,77,79,82,83,84,85,89,91,93,95,96,113,115,117,118,122,124,125,128,129,132,134,135,136,137,138])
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
    solo=n in props or n in (3,7,14,21,30,34,49,50,60,73,88,100,112,126,139)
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
        if n in props:cx=302 if n%2 else -302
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
    for c in sorted(cast,key=lambda c:c==speaker):
        if (c in 'RY' and active>=1) or (c=='K' and active>=2) or (c=='F' and active>=3):continue
        lead=c==speaker
        x,y=xy(HOME[c],center,k)
        goal=other if lead else speaker
        if c in 'CM' and len(cast)>1 and change==None:goal='U'
        if c=='U' and len(cast)>1:goal=cast.replace('U','')[0]
        look=xy(HOME[goal],HOME[c],k)
        if n in props and len(cast)==1:look=(cx,0)
        if pacific:look=xy(HOME['J' if c=='K' else 'K'],HOME[c],k)
        sign=1 if look[0]>=0 else -1
        face='knowing' if c in 'PM' else 'dry' if c in 'GBX' else 'smile'
        if '?' in say and lead:face='doubt' if c=='U' else 'nervous'
        if '!' in say:face='stern' if lead else 'panic'
        if change!=None:face='panic' if c in 'FRKY' else 'knowing' if c=='P' else 'nervous'
        if n in (2,28,31,77,111,118):face='innocent'
        if n in (46,61,125):face='dry'
        keys=[(a+.27,'power' if '!' in say else 'lean' if 'whisper' in say else 'hop' if '?' in say else 'bounce',sign)]
        if b-a>1.6:keys.append((a+1.23,'reply',-sign))
        if b-a>2.74:keys.append((b-.43,'bounce',sign))
        if not lead:keys=[(a+.53,'recoil' if face=='panic' else 'nod',sign)]
        if pacific and c=='J':keys=[(pac+.17,'panic',1)];face='panic'
        size=r*(1 if lead else .77)
        if c in 'DK' and len(cast)>1:size=min(size,2*k)
        actor(c,t,(x,y,size),pose(c,t,keys),look,face,book['volume'][frame] if lead and a<=t<b else 0,.82 if lead else .72,minimal=c in 'UC')
        if not lead and face=='panic':burst(x-sign*size,y-size,t,a+.28)
    if n in props and len(cast)==1 and not pacific and change==None:
        push(672 if cx>0 else -672,-116+11*sin(5*t),1.54*(.86+.14*zoom(p,0,.14)),4*sin(3*t));item(n,t,p);end()
    end()
    if pacific:effects(t-pac+227.16)
    if change!=None and rev==None:effects(t)
    rec(0,0,1920,1080,0,m.rad(960,540,1190,'00041531','00041531','76041531' if pacific else '35041531'))
    if frame<125 or t-ts[6]<2 and t>=ts[6] or 0<=t-ts[21]<2 or 0<=t-ts[102]<2:
        tag='24 HOURS EARLIER' if t>=ts[6] and t<ts[21] else '09 MIN LEFT' if t>=ts[102] else 'NIGHT DESK' if t>=ts[21] else 'INCOMING CALL'
        rec(45,40,497,119,22,'ed10182d');m.label(tag,270,92,35,'ffdf68')
    if n==139:m.g.clear(m.col('080e1a'))
    assert m.g.getSaveCount()==1
    text.draw(m.g,t)
    return canvas.makeImageSnapshot()
cam.draw=draw
i=int(sys.argv[1]);bounds=[0]+[round(book['chapters'][j][0]*30) for j in [2,4,6,8,10]]+[book['frames']]
lo,hi=bounds[i:i+2]
review=[round(30*(a+.44*(b-a))) for n,sc,c,a,b,say in lines if lo<=round(30*(a+.44*(b-a)))<hi]
cam.movie('part'+str(i),lo,hi,960,3,review)
