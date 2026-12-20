from world import *
from objects import box,dot,label,shape,gold,cyan,red,navy,paper
wet='fa3878';dry='ffe35a'
def trail(r,t,p,x,y,origin,k):
    # Geographic anchors stay fixed even when the camera cuts to the other side.
    stage=r['chapter'];who=r['cast'][0]
    pt=lambda lon,lat:xy((lon,lat),origin,k)
    ax,ay=pt(7.6,48.5)
    bob=sin(5*t)*12
    path0=P().moveTo(*pt(6.1,49.5)).quadTo(ax+25,ay-22,ax,ay)
    if stage<3:
        middle=pt(8.9 if stage==1 else 13.4,49.4)
        path0.quadTo(ax+82,ay+97,*middle)
        if stage==2:path0.cubicTo(*pt(14.5,52),*pt(17.5,50.4),*pt(19.2,52.2))
    elif stage<6:
        path0.cubicTo(*pt(0,47.8),*pt(6,51.4),*pt(-2.4,53.7))
        path0.moveTo(ax,ay).quadTo(*pt(14,51),*pt(19.2,52.2))
    elif stage in (6,7):
        path0.lineTo(*pt(7.8,47.6))
    else:
        path0.moveTo(ax,ay+80).quadTo(*pt(7.6,47.6),*pt(8.1,47.5))
    if stage in (5,6):
        u,v=pt(15.1,51.1)
        z=k*1.68
        oval(u,v,z,z*.7,'7d4229');oval(u,v,z,z*.7,navy,10)
        for j in range(6):line((u-.67*z,v+(j-2.5)*z*.16),(u+.67*z,v+(j-2.5)*z*.16),'965337',6)
        oval(u,v,z*.61,z*.55,'30181a',18)
    path(path0,navy,26);path(path0,wet if stage<7 else dry,15)
    if stage<4 or (r["fx"]=="zip" and t>=r["prop_timing"][0]):
        cx,cy=pt(*HOME[who])
        curve=P().moveTo(ax,ay).cubicTo(ax-80,ay+146,cx-80+bob,cy+300,cx,cy+132)
        path(curve,navy,23);path(curve,wet,14)
        for j in range(5):disk(cx+72*sin(j+1)+bob,cy+155+j*14,9-j*.9,wet)
    if r['fx']=='zip' and t>=r['prop_timing'][0]:
        p=min(1,(t-r['prop_timing'][0])/.9)
        for j in range(17):
            for sign in [-1,1]:
                u=x+sign*(23+max(0,p*18-j)*14)
                box(u-26,y-575+65*j+sign*13,u+26,y-550+65*j+sign*13,4,gold)
        box(x-38,y-610+1200*p,x+38,y-530+1200*p,14,navy)
    if stage==8 and who=='P' and r.get('cue') not in {'C08L008','C08L010','C08L012'}:
        u,v=pt(*HOME['P'])
        for j in range(8):box(u-44+54*(j%2),v-320+32*j,u-4+54*(j%2),v-296+32*j,4,gold)
def paint_object(k,t,p,r):
    if k=='water':
        shape([(-90,-111),(90,-111),(67,115),(-67,115)],'cbffff',8)
        poly([(-75,-42),(75,-42),(58,106),(-58,106)],'51b7ff')
        oval(0,-43,76,14,'8ffbff');line((-48,-18),(-39,72),W,8)
    elif k=='splitrule':
        push(0,0,1,-11)
        box(-166,-45,166,45,7,gold)
        for mark in range(31):
            x=-157+10.4*mark
            line((x,-43),(x,-26 if mark%5 else -13),navy,3)
        for mark in (0,11,30):
            label(str(mark),-146+9.7*mark,22,24,navy)
        line((-47,-109),(-47,118),navy,18)
        line((-47,-110),(-47,112),wet,12)
        disk(-47,111+8*sin(7*t),11,wet)
        end()
    elif k=='roller':
        push(0,10*sin(9*t),1,14*sin(7*t))
        line((0,95),(0,13),navy,14);line((0,13),(133,-14),navy,14);line((133,-14),(133,-84),navy,14)
        box(-24,38,24,159,12,gold);box(-142,-126,137,-38,16,wet,8)
        line((-120,-99),(112,-99),'ff9dc1',8)
        for j in range(5):disk(-107+j*52,-29+8*abs(sin(t*4+j)),13,wet)
        end()
    elif k in ('warning','warning_pulled'):
        if k=='warning_pulled':
            rise=min(1,max(0,(t-r['prop_timing'][0])/.38)) if r.get('cue')=='C08L010' else 1
            push(0,-55*rise,1,-8*rise)
        box(-14,0,14,164,5,'b87840')
        box(-151,-116,151,58,9,gold,9)
        label('WET',0,-50,57,navy);label('PAINT',0,20,57,navy)
        for j in range(3):disk(-66+70*j,62+16*sin(t*4+j),12,wet)
        if k=='warning_pulled':end()
    elif k=='can':
        path(P().moveTo(-96,5).cubicTo(-136,-186,136,-186,96,5),navy,11)
        box(-102,-57,102,121,12,paper,8)
        oval(0,-61,105,34,navy);oval(0,-62,94,26,wet)
        label('MAPS',0,33,46,navy);label('ONLY',0,83,38,red)
    elif k in ('paint','ring'):
        if k=='ring':oval(0,0,131,98,'874031',22)
        else:
            q=P().moveTo(-142,-118).cubicTo(160,-126,192,-14,-25,4).cubicTo(-198,10,-119,144,134,104+18*sin(7*t))
            path(q,K,34);path(q,wet,24)
            for j in range(4):disk(105+j*11,102+24*sin(t+j),7,wet)
    elif k=='butter':
        box(-152,32,152,83,24,paper)
        for d in [-1,1]:box(-50+d*(54+21*p),-42,50+d*(54+21*p),47,6,gold)
        line((0,-79),(0,64),wet,8)
    elif k in ('bread','crumbs'):
        if k=='bread':
            for j in range(-3,4):
                push(j*38,j*j*6,1,j*20)
                oval(0,0,32-abs(j)*3,65-abs(j)*11,navy)
                oval(0,0,27-abs(j)*3,60-abs(j)*11,'ffc165')
                line((-7,-22),(9,-10),'bf6531',5);end()
        else:
            oval(0,10,141,72,paper);oval(0,10,141,72,K,6)
            for j in range(9):dot(89*sin(2*j),39*cos(j),6,gold,2)
    elif k=='hole':
        oval(0,0,155,115,navy);oval(0,0,133,93,'814026')
        for j in range(5):line((-91,-47+j*22),(90,-50+j*22),'a36231',6)
    elif k=='drop':
        push(0,135*p-80)
        d=P().moveTo(0,-110).cubicTo(12,-67,120,70,0,81).cubicTo(-120,70,-13,-67,0,-110).close()
        path(d,'3cdaff');path(d,K,7);disk(-20,12,12,W);end()
    elif k in ('tree','tree_draft','tree_complete'):
        box(-75,-36,-47,112,5,'97502b')
        for x,y in [(-111,-52),(-63,-105),(-16,-53)]:dot(x,y,54,'43cf72',6)
        if k!='tree_draft' or t>=r['bench_at']:
            for x in (4,118):box(x,50,x+10,113,3,navy)
            for y in (0,34,67):box(-19,y,150,y+25,6,'ffad56')
        if k=='tree_complete' or (k=='tree_draft' and t>=r['bakery_at']):
            box(156,-143,267,-42,5,paper,6)
            box(148,-153,276,-123,3,wet,6)
            box(195,-98,227,-42,4,gold,4)
    else:raise ValueError(k)
