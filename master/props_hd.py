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
