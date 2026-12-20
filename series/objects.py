from world import *
from art340 import draw_model
from story import LIB
from prop_registry import PALLETTES, asset
box=m.boxy;dot=m.dot;label=m.label;shape=m.shape2
gold='ffcb43';cyan='2fefde';red='fa4756';navy='203157';paper='fffae6'
def prop(k,t,p,r):
    if k=='truck_fleet':
        push(-102,-24,.72)
        prop('truck',t,p,r)
        end()
        for i,(x,y) in enumerate(((49,16),(147,59))):
            push(x,y,.53)
            box(-108,-70,104,59,20,('ffcb43','c5464f')[i],8)
            for xw in (-61,-14,33,78):box(xw-14,-54,xw+15,-10,4,'a5f4ff')
            for wheel in (-65,60):dot(wheel,66,24,navy)
            end()
        return
    if k in LIB:
        if k in ('manual','files','paper','card'):
            if k=='files':box(-126,-102,115,145,9,gold)
            push(0,12*sin(7*t) if r['fx']=='rewind' else 0,1,5*sin(4*t))
            box(-111,-142,111,130,7,paper,6)
            h={'manual':'MANUAL','files':'FILING','paper':'NOTE','card':'MEETINGS'}[k]
            label(h,0,-77,32,navy)
            for i in range(5):line((-73,-33+i*25),(74-(i%3)*18,-33+i*25),navy,4)
            if k=='card':
                line((-80,-59),(82,89),red,11);line((82,-59),(-80,89),red,11)
            end();return
        if k in ('clock','timer'):
            shape_id, bezel, _ = PALLETTES[r['cast'][0]]
            if k=='clock' and shape_id<22:
                box(-127,-119,127,119,shape_id,bezel,8)
            else:
                dot(0,0,122,bezel)
                if k=='clock' and shape_id>=31:
                    for foot in (-84,84):box(foot-18,75,foot+18,134,10,bezel)
            dot(0,0,108,paper)
            for j in range(12):
                push(0,0,1,j*30);line((0,-96),(0,-83),navy,7);end()
            push(0,0,1,p*360);line((0,0),(0,-74),red,8);end()
            line((0,0),(48,17),navy,10);dot(0,0,9,gold)
            if k=='timer':
                box(-75,68,75,124,10,navy);label('05 MIN' if r['chapter']==2 else '00:00',0,105,28)
            return
        if k=='phone':
            corner, screen, trim = PALLETTES[asset(r.get('episode','DEMO'),r,k)['owner']]
            half_width = 58 + corner//3
            box(-half_width,-127,half_width,134,corner,navy,7)
            rec(14-half_width,-106,half_width-14,95,min(20,corner),screen)
            if corner%2:rec(-32,-122,32,-116,2,trim)
            else:box(-half_width-13,-75,-half_width,-33,5,trim)
            dot(0,2,38,cyan);line((-17,6),(10,28),navy,12)
            line((-20,-6),(-17,7),navy,14);line((10,27),(21,18),navy,14)
            label('CALL',0,-58,24);disk(0,114,9,W)
            for side in [-1,1]:
                for j in range(2):
                    u=side*(92+22*j);path(P().moveTo(u,-45).quadTo(u+side*(38+13*sin(t*17)),0,u,45),gold,8)
            return
        if k=='parcel':
            box(-131,-87,131,104,8,'d8a16a',7);rec(-19,-82,19,99,0,'ffd69e')
            box(-92,-48,92,56,5,paper)
            label('ON ICE' if r['chapter']==8 else 'SNOW DAY',0,1,27,navy)
            for j in range(24):line((-69+j*6,15),(-69+j*6,39),navy,1+j%4)
            return
        if k=='truck':
            box(-148,-79,48,63,8,'e6fcff',7);box(49,-36,136,63,8,red)
            rec(64,-22,121,13,3,'97def7');label('ICE',-52,12,48,navy)
            for x in (-94,90):dot(x,65,32,navy);dot(x,65,14,W)
            return
        return draw_model(LIB[k],t,p)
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
    elif k in ('tv','tv_off','queue','sign','queue_sign'):
        if k in ('sign','queue_sign'):
            owner=asset(r.get('episode','DEMO'),r,k)['owner']
            corner,color,_=PALLETTES[owner]
            box(-12,40,12,165,4,'bf803f')
            box(-163,-104,163,94,corner,color,8)
            rec(-147,-90,147,78,max(4,corner-8),paper)
            if k=='queue_sign':
                label('CHECK THE',0,-24,38,navy);label('QUEUE',0,28,51,navy)
            else:
                label(('MY TURN?' if r['chapter']>5 else 'SHHH...') if 'friend' not in r['text'] else 'SATURDAY?',0,8,38,K)
            return
        else:
            box(-19,55,19,129,5,navy);box(-90,115,90,128,6,navy)
        box(-163,-104,163,94,19,navy,7);rec(-147,-90,147,78,9,paper if k=='sign' else '0d759e')
        if k=='tv_off':
            rec(-147,-90,147,78,9,'182333')
            return
        if k=='tv':
            for j in range(6):rec(-138+46*j,-80,-92+46*j,65,1,[gold,cyan,red,'5def8e','5a49ea','ee83e0'][j])
            box(-80,-32,80,27,5,navy);label('LIVE',0,13,32)
        elif k=='queue':
            label('PLAYBACK',0,-36,29,cyan);state=r.get('prop_timing')
            value=r.get('queue_before','') if state and t<state[0] else r.get('queue_display','')
            label(value,0,30,50)
        else:
            label(('MY TURN?' if r['chapter']>5 else 'SHHH...') if 'friend' not in r['text'] else 'SATURDAY?',0,8,38,K)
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
    elif k in ('fish','fish_battery','sea','buoy'):
        if k in ('fish','fish_battery'):
            shape([(-56,0),(-146,-68),(-146,68)],gold);oval(0,0,102,68,'f58425');oval(0,0,102,68,K,7)
            dot(54,-14,17,W);disk(60,-14,7,K)
            if k=='fish_battery':
                push(125+14*abs(sin(t*11)),26,1,-18);box(-33,-17,47,17,5,navy);rec(18,-14,42,14,2,gold);end()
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
    else:
        from atmosphere import local_object
        local_object(k,t,p,r)
