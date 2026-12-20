from world import *
from art340 import draw_model
from story import LIB
box=m.boxy;dot=m.dot;label=m.label;shape=m.shape2
gold='ffcb43';cyan='2fefde';red='fa4756';navy='203157';paper='fffae6'
def prop(k,t,p,r):
    if k in LIB:return draw_model(LIB[k],t,p)
    if k in ('remote','rewind','channel','fast','pause'):
        push(0,0,1,-10)
        box(-91,-172,91,174,26,navy,7)
        dot(-49,-134,17,red)
        box(-68,-93,68,-29,8,cyan)
        label(dict(remote='ALL',rewind='BACK',channel='CH 2',fast='2x',pause='II')[k],0,-48,34,K)
        dot(0,45,57,'566690');dot(0,45,29,gold if p>.6 else W)
        for j in [-1,0,1]:dot(j*47,135,13,cyan if j==1 else W)
        if p>.6:
            for j in range(3):line((0,-187-j*22),(0,-195-j*22),gold,11)
        end()
    elif k=='mute':
        dot(0,0,134,red,8);shape([(-84,-33),(-55,-33),(-6,-75),(-6,75),(-55,33),(-84,33)],W)
        for j in [-1,1]:line((27,-32*j),(83,32*j),W,17)
    elif k in ('tv','queue','sign'):
        if k=='sign':box(-12,40,12,165,4,'bf803f')
        else:
            box(-19,55,19,129,5,navy);box(-90,115,90,128,6,navy)
        box(-163,-104,163,94,19,navy,7);rec(-147,-90,147,78,9,paper if k=='sign' else '0d759e')
        if k=='tv':
            for j in range(6):rec(-138+46*j,-80,-92+46*j,65,1,[gold,cyan,red,'5def8e','5a49ea','ee83e0'][j])
            box(-80,-32,80,27,5,navy);label('LIVE',0,13,32)
        elif k=='queue':
            label('PLAYBACK',0,-36,29,cyan);label('812' if r['chapter']==5 else 'REPLAY',0,30,50)
        else:
            label('MY TURN?' if r['chapter']>5 else 'SHHH...',0,8,43,K)
    elif k=='battery':
        for j in [-1,1]:
            push(j*64,16*sin(t*5+j),1,12*j);box(-23,-119,23,-82,4,W)
            box(-39,-95,39,95,9,navy);rec(-33,-85,33,-36,2,gold);label('+',0,-46,40,K)
            label('AA',0,45,34);end()
    elif k=='shred':
        box(-110,-155+80*p,110,30,5,paper)
        for j in range(7):box(-103+30*j,32,-82+30*j,100+50*p+12*sin(j+t),3,paper,2)
        box(-145,-50,145,58,16,navy);line((-100,-18),(100,-18),K,12);dot(109,26,11,red)
    elif k=='tea':m.tea()
    elif k in ('fish','sea','buoy'):
        if k=='fish':
            shape([(-56,0),(-146,-68),(-146,68)],gold);oval(0,0,102,68,'f58425');oval(0,0,102,68,K,7)
            dot(54,-14,17,W);disk(60,-14,7,K)
            for j in range(3):disk(112+10*j,-35-36*((j+t)%3),12-2*j,'c0ffffff')
        elif k=='buoy':
            oval(0,0,106,106,red,54);oval(0,0,135,135,K,7);oval(0,0,78,78,K,7)
            for j in range(4):
                push(0,0,1,j*90);rec(-30,-130,30,-80,2,W);end()
        else:
            for j in range(3):
                for h in range(7):disk(h*44-132,j*43+22*sin(t*5+h),30,('3a91e0','22ccf3','fafafa')[j])
    elif k=='sun':
        for j in range(10):
            push(0,0,1,j*36+t*26);line((0,-114),(0,-146),gold,14);end()
        dot(0,0,91,gold,6)
    elif k=='toast':m.bread(0,0,2.45)
    elif k=='freeze':box(-144,-92,144,92,13,navy);label('PAUSED',0,15,48,cyan)
    else:raise ValueError(k)
