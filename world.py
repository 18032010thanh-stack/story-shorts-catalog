"""3.2.0. Static world coordinates in degrees. All lenses use the same projection."""
from stage import *
from functools import lru_cache
import runpy,sys
RATIO=1.45
HOME=dict(U=(-100.6,39.41),C=(-107,55.47),M=(-102.8,24.62),B=(-2.4,53.7),F=(2.6,46.5),G=(10.4,51.35),P=(19.45,52.1),R=(40,56),Y=(28,53.6),X=(111,35.5),K=(126.6,40.3),D=(127.8,36.35),J=(138.4,36.1),A=(134,-25),N=(175,-38),I=(78,22),S=(8,47),E=(-4,40),V=(106,16),H=(5.6,52),T=(12.5,43))
TX=(-99.95,31.6)
def xy(place,origin,k):
    return ((place[0]-origin[0])*k,(origin[1]-place[1])*k*RATIO)
def phase(t):
    return sum(t>=mark for mark in D['mapChanges'])
@lru_cache(100)
def tile(center,k,step):
    name='world320_%s_%s_%s_%d'%(*center,k,step)
    old=sys.argv;canvas=m.g
    try:
        sys.argv=['atlas.py','0']
        runpy.run_path('atlas.py',init_globals={'cinema_zone':(name,(*center,k,'')),'requested_pair':'FG','story_phase':step})
    finally:
        sys.argv=old;m.g=canvas
    return name
def land(center,k,t):
    target=m.g
    img=m.load(tile(center,k,phase(t)))
    assert target is m.g
    target.drawImage(img,-1500,-950,s.SamplingOptions(s.FilterMode.kLinear))
    x,y=xy(TX,center,k)
    if t>=298.09 and abs(x)<1700 and abs(y)<1200:texas(t,x,y,k*.059)
def alive(c,t):
    return not (c in 'RY' and phase(t)>=1 or c=='K' and phase(t)>=2 or c=='F' and phase(t)>=3)
def shock(t):
    d=t-227.16
    return 43*sin(d*62)*exp(-5*d) if 0<=d<.61 else 0
def frame_plan(row,t):
    c=row['speaker'];n=row['id'];other=row['reaction']
    # Named lenses sample a single atlas. Unrelated countries get a straight cut.
    if n==83:
        return ((132.7,38.4),90,'KDJ',155)
    if n in (109,110,111,112,113,114,140,141,142,165,166,167):
        return ((-102,39),28,'UMC',156)
    if n in (63,94,132) and t>row['stop']-.65:
        return (HOME[{63:'R',94:'K',132:'F'}[n]],{63:16,94:105,132:65}[n],'',0)
    if row['view']=='pair' or n in (3,4,11,45,78,95):
        if c in 'BFGP' and other in 'BFGP':return ((9.5,50.8),54,'BFGP',168)
        if c in 'PRY' and other in 'PRY':return ((29.5,54),51,'PRY',179)
        if c in 'KDJX' and other in 'KDJX':
            if c=='X' or other=='X':return ((124.8,37.5),51,'XKDJ',136)
            return ((132,38.25),87,'KDJ',185)
        if c in 'UCM' and other in 'UCM':return ((-102,47 if 'C' in c+other else 32),23,c+other,181)
    k=dict(U=34,C=28,M=51,X=35,F=82,G=86,P=90,B=116,J=114,K=143,D=159,Y=97,R=22).get(c,64)
    return HOME[c],k,c,241

def effects(t):
    # Screen-space accents are behind the caption track.
    if 227.04<t<227.30:
        u=(t-227.04)/.26
        for i in range(22):
            x=(i*283-2400*u)%2440-260;y=(i*137)%1010
            line((x,y),(x+312*sin(pi*u),y),'9cffffff',3+i%6)
    for at in D['mapChanges']+[385.64]:
        u=(t-at+.064)/.52
        if 0<u<1:
            color='%02xffffff'%int((1-u)*201)
            disk(960,490,110+915*u,color,22*(1-u))
            for i in range(20):
                a=i*2*pi/20;d=210+(480+i%4*92)*u
                x=960+cos(a)*d;y=490+sin(a)*d+192*u*u
                disk(x,y,(13+i%6*5)*(1-u),color)
            for j in range(10):
                push(960,490,1,j*36)
                poly([(0,296+760*u),(-38,1230),(38,1230)],color);end()
    for at in (75.34,387.84,444.19):
        u=(t-at)/.36
        if 0<u<1:
            rec(0,0,1920,1080,0,m.rad(960,517,1080,'00061439','02061439','%02x061439'%int(115*sin(pi*u))))
