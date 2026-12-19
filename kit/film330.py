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
# Shared preview and HD artwork
# EP01 prop pass for Studio 3.2.1. Coordinates are local to the existing side stage.
original_item=item
props.update([7,11,32,38,47,50,58,74,81,88,103,107,111,121,126,131])
def item(n,t,p):
    box=m.boxy;dot=m.dot;shape=m.shape2;label=m.label
    gold='ffca39';sea='21ddca';red='fc425c';steel='304166';ink='192546';paper='fff6da'
    u=zoom(p,.13,.58);wig=sin(t*7)
    if n in (1,7,50,53,88):
        push(5*sin(t*47),0,1,-10+5*sin(45*t))
        box(-80,-136,80,136,24,ink,7);rec(-66,-111,66,109,12,'116ac4')
        rec(-24,-125,24,-118,3,W);dot(0,121,7,sea,2)
        label({1:'WAKE UP',7:'47 CALLS',50:'POLAND',53:'LINE 2',88:'USA'}[n],0,-68,24)
        dot(0,-29,20,paper);rec(-36,-9,36,14,10,paper)
        for i in [-1,1]:
            dot(34*i,64,23,red if i<0 else sea)
            line((34*i-8,64),(34*i+8,64),W,5)
            if i>0:line((34,56),(34,72),W,5)
            for j in [0,1]:
                x=104+j*27
                path(P().moveTo(i*x,-37-20*j).quadTo(i*(x+32+wig*10),0,i*x,37+20*j),gold,9)
        end()
    elif n==8:
        push(0,7*wig,1,-6)
        box(-22,-115,0,-43,7,steel);box(-25,-118,24,-94,8,steel)
        box(-43,-69,45,-26,10,gold)
        shape([(-99,7),(-161,-47),(-161,51)],red)
        box(-130,-36,150,63,49,gold,7)
        for x in [-68,5,78]:
            dot(x,10,23,ink);disk(x,10,16,'3dcef9');disk(x-6,4,5,W)
        end()
        for j in range(3):
            v=(t*.95+.34*j)%1;disk(129+34*v,-33-112*v,10-6*v,'e2ffff',4)
    elif n in (11,13,15,37,82,83,84,117,122):
        push(0,0,.58 if n==15 else 1,9*wig if n==83 else -6)
        if n==83:m.g.scale(.035+.965*abs(cos(pi*p)),1)
        if n in (11,13,15,37):box(-115,-129,115,149,14,'a36b3e')
        box(-99,-113,99,133,5,paper)
        if n in (11,13,15,37):box(-49,-137,49,-95,9,'99a9bf')
        if n==117:
            label('SIGNED',0,-66,26,ink)
            path(P().moveTo(-77,46).cubicTo(50,-124,-70,125,6,8).cubicTo(60,-74,-13,103,68,42),ink,7)
            line((-81,72),(81,72),ink,3)
        elif n!=82 and (n!=83 or p>.5):
            label({11:'SHIFT PLAN',13:'SIGN UP',15:'SIGN UP',37:'TICKET #1',84:'RETURNS',122:'I QUIT'}.get(n,'RETURNS'),0,-60,25,red if n in (84,122) else ink)
            for j in range(4):
                y=-22+j*35
                box(-77,y,-59,y+18,3,W,2);line((-43,y+9),(70-10*(j%2),y+9),'a59378',4)
                if n in (11,37,84) and j/4<u:line((-72,y+8),(-62,y+17),sea,7);line((-62,y+17),(-50,y-7),sea,7)
        end()
    elif n in (17,32,103,121):
        push(0,0,1,-6)
        dot(0,0,119,ink,7);dot(0,0,104,paper)
        for j in range(12):
            push(0,0,1,30*j);line((0,-93),(0,-78),steel,6);end()
        push(0,0,1,360*u+18);line((0,0),(0,-74),red,9);end()
        line((0,0),(44,18),ink,11);dot(0,0,9,gold)
        box(-75,66,75,117,10,steel);label({17:'24 HRS',32:'4 PM',103:'09 MIN',121:'12 ZONES'}[n],0,101,25)
        end()
    elif n in (25,27,75,77):
        box(-139,-81,139,93,18,'663fc7',6);rec(-137,-52,137,-18,0,ink)
        rec(-116,0,-66,35,6,gold);label({25:'DEPOSIT',27:'1 PROVINCE',75:'CHECKOUT',77:'SHIPPING'}[n],0,70,26)
        push(96,-35-28*abs(wig),1,0);dot(0,0,57,'e8930c');dot(0,-6,50,gold);label('$',0,14,61,ink);end()
    elif n==38:
        box(-112,-69,112,100,4,'bde5ef');shape([(-142,-56),(0,-136),(142,-56)],red)
        rec(-87,-30,87,100,0,ink);rec(-87,-30,87,94-100*u,0,steel)
        line((-85,92-100*u),(85,92-100*u),gold,9)
    elif n in (41,44,47,65,66,68,126):
        box(-173,-93,173,96,18,ink,6)
        if n in (41,65):
            for i in [-1,1]:
                dot(i*79,0,58,K);dot(i*79,-12+13*(i==1)*u,55,red if i<0 else sea)
                label('NO' if i<0 else 'YES',i*79,0,29,ink)
        else:
            rec(-153,-68,153,68,12,'232854')
            label({44:'because',47:'UNDO',66:'HOLD TERRITORY',68:'OH...',126:'ADMIN'}[n],0,12,27 if n==66 else 42,sea if n!=68 else gold)
            if n==44 and wig>0:line((97,-23),(97,18),W,4)
    elif n in (55,57,59):
        push(0,10,.84 if n==55 else 1,-18 if n==57 else 12)
        box(-60,100,60,128,9,steel);box(-10,18,10,110,7,steel)
        box(-64,-82,64,58,44,ink);box(-48,-132,48,31,42,'9bc5e6',6)
        for j in range(5):line((-30,-96+21*j),(30,-96+21*j),ink,8)
        dot(0,42,11,red if wig>0 else gold)
        for sign in (-1,1):
            for j in range(4):
                h=15+24*abs(sin(10*t+j));xx=sign*(90+17*j)
                line((xx,-42-h),(xx,-42+h),sea if j<3 else gold,9)
        end()
    elif n in (58,113,115):
        push(0,24*u if n==58 else 0,1,25*u if n==58 else 3)
        box(-139,-98,139,123,6,paper);rec(-123,-83,123,76,0,'6ec9f7')
        disk(76,-44,24,gold);rec(-123,37,123,76,0,'55cc78')
        box(-68,-15,53,63,0,'ffcf83');shape([(-90,-14),(-8,-77),(77,-14)],red)
        box(-28,11,5,63,1,steel);label('HOME',0,111,25,ink);end()
    elif n in (72,74,81,89):
        if n==74:
            push(154-294*u,0,1,0)
            box(-126,-49,-20,69,14,red);box(-113,-35,-51,1,8,'9cecff');box(-22,-96,163,68,8,'ffe2a9')
            for x in [-76,105]:
                dot(x,69,35,ink);dot(x,69,15,W)
            label('TX',69,0,44,ink);end()
        else:
            box(-123,-81,123,111,5,'ce8742',7)
            shape([(-123,-81),(-66,-126),(155,-126),(123,-81)],'f9c577')
            shape([(123,-81),(155,-126),(155,66),(123,111)],'9e5725')
            rec(-21,-80,21,109,0,'f2bd72');box(-90,-39,90,62,5,paper)
            label('POLAND' if n in (89,72) else 'TX-001',0,-6,26,ink)
            for j in range(24):line((-66+j*6,10),(-66+j*6,45),ink,1+j%4)
            if n==89:
                for j in (0,1):
                    x=-128+205*j;y=-128+15*sin(8*t+j)
                    oval(x,y,16,10,ink);line((x+12,y),(x+12,y-42),ink,7)
    elif n in (91,96,138):
        push(-56,-13,1,-18)
        box(-50,0,4,139,12,steel);box(-95,-82,49,18,20,'405677');box(31,-73,75,8,9,ink)
        rec(55,-62,67,-1,5,red);dot(-26,26,11,gold);end()
        box(54,-76,168,90,6,paper)
        for j in range(16):line((66+6*j,-52),(66+6*j,69),ink,2+j%3)
        y=53*sin(t*10);line((24,-59),(162,y),red,4);line((59,y),(162,y),red,8)
    elif n==93:
        box(-122,-33,122,112,6,steel);rec(-110,2,110,94,0,'b5e8ff')
        for i in range(7):
            x=-154+44*i;col=red if i%2==0 else paper
            shape([(x+14,-91),(x+49,-91),(x+44,0),(x,0)],col)
            box(x,-7,x+44,22+3*wig,12,col)
    elif n==95:
        shape([(-53,-98),(-130,-70),(-155,-4),(-91,18),(-75,-9),(-75,126),(75,126),(75,-9),(91,18),(155,-4),(130,-70),(53,-98)],paper,7)
        for j in range(5):rec(-73,-46+j*32,73,-33+j*32,1,'1253b2')
        oval(0,-98,41,22,steel)
    elif n==111: m.leaf(0,0,1.4)
    elif n==124: m.obj('world',t,p)
    elif n==131: oval(0,0,136,65,ink);oval(0,0,136,65,K,7);line((-12,-53),(8,-86),K,13)
    elif n==135: dot(0,0,102,ink);dot(0,0,87,gold);label('#1',0,29,88,ink)
    else:original_item(n,t,p)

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
    if use_prop and len(cast)==1 and not pacific and change==None:
        push(672 if cx>0 else -672,-116+11*sin(5*t),1.54*tweak.get("scale",1)*(.86+.14*zoom(p,0,.14)),4*sin(3*t)+tweak.get("tilt",0));item(n,t,p);end()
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
i=int(sys.argv[1])
lo,hi=bounds[i:i+2]
review=[round(30*(a+.44*(b-a))) for n,sc,c,a,b,say in lines if lo<=round(30*(a+.44*(b-a)))<hi]
cam.movie('part'+str(i),lo,hi,960,3,review)
