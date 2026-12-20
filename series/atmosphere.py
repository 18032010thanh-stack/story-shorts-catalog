from world import *
from objects import box,dot,label,shape,gold,cyan,red,navy,paper

def cloud(x,y,size,c):
    push(x,y,size)
    for u,v,r in [(-74,4,44),(-27,-24,61),(32,-34,53),(80,0,43)]:disk(u,v,r,c)
    rec(-86,0,86,44,15,c)
    end()

def weather(r):
    c=r['cast'][0];chapter=r['chapter'];o=r['prop']
    if o in ('snow','fog','rain','sun','cloud'):return o
    if c=='M':return 'snow' if chapter<7 else 'sun'
    if c=='J' and 3<=chapter<=6:return 'rain'
    if c=='B' and 2<=chapter<=6:return 'sun'
    if c=='B' and chapter>=7:return 'rain'
    if c=='P' and chapter>=3:return 'fog'
    if c=='U' and chapter>=4:return 'cloud'
    return ''

def background(ep,r,t,p,x,y,origin,k):
    if ep=='EP04':
        from paint import trail
        return trail(r,t,p,x,y,origin,k)
    push(x,y)
    mode=weather(r)
    if t<r.get("impact_at",t):mode=""
    if mode=='snow':
        for j in range(96):
            u=(j*361+60*sin(t*2+j)+t*120)%2100-1050
            v=(j*97+t*(118+j%7*18))%1280-640
            disk(u,v,3+j%7,'bfffffff')
        for j in range(18):disk(-1020+j*120,535+24*sin(j),144,'b9f4ffff')
    elif mode=='sun':
        for j in range(14):
            push(754,-400,1,j*360/14+5*t);poly([(0,0),(1500,-129),(1500,129)],'28fff27d');end()
    elif mode in ('rain','cloud'):
        if mode=='cloud':cloud(-160+68*sin(2*t),-351,.97,'464e71')
        for j in range(80):
            v=(j*179+t*880)%1200-600;u=(j*317-t*370)%2150-1075
            if mode=='rain' or (-330<u<45 and v>-350):line((u,v),(u-14,v+32),'b4ffebd3' if mode=='cloud' else '9dd3faff',6)
    elif mode=='fog':
        for j in range(11):
            cloud((440*j+t*51)%2900-1450,270*sin(j*11),3.4,'75e8f5ff')
    end()

def local_object(k,t,p,r):
    if k in ('cloud','rain','snow','fog'):
        cloud(0,-34,1.15,navy if k in ('rain','cloud') else 'e6f6ff')
        if k=='fog':
            for j in range(3):rec(-132+22*sin(j+2*t),16+j*33,134+22*sin(j+2*t),31+j*33,6,'cdf7ffff')
        else:
            for j in range(12):
                x=-86+16*j;y=34+(j*57+t*123)%136
                if k=='snow':
                    for a in range(3):
                        push(x,y,1,a*60+t*40);line((-10,0),(10,0),W,4);end()
                else:line((x,y),(x-5,y+18),cyan if k=='rain' else 'b75219',7)
    elif k=='umbrella':
        path(P().moveTo(0,-44).lineTo(0,100).cubicTo(0,152,65,152,65,99),K,14)
        path(P().moveTo(-148,-15).quadTo(0,-218,148,-15).close(),red)
        path(P().moveTo(-148,-15).quadTo(0,-218,148,-15).close(),K,7)
        path(P().moveTo(-56,-15).quadTo(0,-211,56,-15).close(),gold)
    elif k=='hat':
        push(0,0,1,180 if r['chapter']==1 else 10);m.sombrero();end()
        if r['chapter']==1:
            for j in range(6):disk(-85+j*32,-25+12*sin(j),27,W)
    elif k=='shovel':
        push(0,0,1,23*sin(6*t));box(-12,-131,12,59,5,'ac6339');box(-48,-146,48,-120,10,red)
        shape([(-80,33),(80,33),(70,124),(0,156),(-70,124)],'88bdd8',7)
        line((0,48),(0,114),navy,8);end()
    elif k=='laundry':
        line((-159,-87),(159,-87),navy,9)
        for i in [-1,1]:
            push(i*75,-83,.78,9*sin(t*4+i))
            shape([(-53,0),(-93,39),(-58,65),(-48,54),(-48,151),(48,151),(48,54),(58,65),(93,39),(53,0)],red if i==-1 else W)
            box(-16,-18,10,18,2,gold);end()
    elif k in ('jar','jar_open'):
        box(-89,-105,89,136,35,'b1c4fbff',7)
        cloud(0,46+17*sin(t*4),.63,W)
        if k=='jar_open':
            push(82,-145,1,29);box(-96,-125,96,-81,11,red);end()
            if r['fx']!='whistle':cloud(-22,-137-12*sin(t*5),.56,W)
        else:
            box(-96,-125,96,-81,11,red)
        box(-76,-50,76,1,4,paper);label('FOG',0,-12,32,navy)
    elif k=='ice':
        oval(0,27,170,103,'cbfaff');oval(0,27,170,103,navy,7);oval(0,27,44,25,red,5)
        line((0,-74),(0,128),red,4);dot(119*sin(3*t),27+46*cos(3*t),12,navy)
    elif k=='skate':
        push(0,-12,1,-9)
        for x in [-66,67]:box(x-7,47,x+7,99,4,navy)
        shape([(-104,-127),(-14,-127),(11,-23),(112,14),(111,67),(-104,67)],paper,8)
        for j in range(4):line((-48,-75+21*j),(-6,-75+21*j),red,8)
        path(P().moveTo(-128,101).lineTo(98,101).quadTo(139,101,144,72),navy,15);end()
    else:
        from paint import paint_object
        paint_object(k,t,p,r)
