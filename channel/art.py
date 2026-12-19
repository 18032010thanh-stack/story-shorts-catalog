import os, math, random
from pathlib import Path
assert os.getenv('RUNNER_ENVIRONMENT')=='github-hosted'
import cairosvg
from PIL import Image,ImageFont
out=Path('brand');out.mkdir(exist_ok=True)
navy='#100e32';yellow='#ffdc39';red='#ff315e';mint='#42ffcb'
def group(x,y,s=1,r=0):return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">'
def circle(x,y,r,c,edge='none',sw=0):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{edge}" stroke-width="{sw}"/>'
def path(d,c,edge='none',sw=0):return f'<path d="{d}" fill="{c}" stroke="{edge}" stroke-width="{sw}"/>'
def box(x,y,w,h,c,r=0):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>'
def oval(x,y,w,h,c,edge='none',sw=0):return f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}" fill="{c}" stroke="{edge}" stroke-width="{sw}"/>'
def title(x,y,t,size,c,edge=0,rot=0):
    f=ImageFont.truetype('LilitaOne-Regular.ttf',size)
    w=sum(f.getlength(a) for a in t)
    return group(x,y,1,rot)+''.join(f'<text x="{-w/2}" y="{dy}" font-family="Lilita One" font-size="{size}" stroke="{navy if sw else "none"}" stroke-width="{sw}" fill="{col}">{t}</text>' for dy,sw,col in ([(edge*.52,edge,navy),(0,edge,navy)] if edge else [])+[(0,0,c)])+'</g>'
def star(x,y,r,c):
    return group(x,y,r/50)+path('M0 -50 Q6 -6 48 0 Q6 6 0 50 Q-6 6 -48 0 Q-6 -6 0 -50',c)+'</g>'
def field(w,h):
    a=box(0,0,w,h,'url(#space)')+box(0,0,w,h,'url(#dot)')
    random.seed(203)
    for i in range(int(w/10)):
        x=random.randrange(w);y=random.randrange(h)
        a+=circle(x,y,random.choice([1,2,3,4]),random.choice(['#7263df','#584bb2','#a6bcff']))
    for i in range(3):
        a+=group(w*.5,h*.5,1,-16+i*16)+oval(0,0,w*.59,h*(.28+i*.06),'none','#4a40a0',4)+'</g>'
    return a
def mascot(x,y,s):
    a=group(x,y,s,-10)
    a+=circle(0,8,206,navy,'white',12)+circle(0,0,191,'url(#sea)')
    a+='<g clip-path="url(#round)">'
    for d in ['M-208 -124 L-90 -188 -24 -166 -28 -135 -69 -116 -68 -81 -108 -64 -129 -20 -157 -32 -159 6 -125 28 -152 46 -207 30Z','M-183 42 L-110 35 -74 61 -50 98 -75 123 -103 124 -108 181 -212 139Z','M59 -194 L150 -201 212 -94 165 -64 123 -99 86 -85 62 -121 22 -124 13 -153Z','M180 -50 L158 0 128 19 134 51 95 84 83 135 118 165 216 73 211 -39Z','M-37 176 L-21 148 7 160 15 192Z']:
        a+=path(d,'#3bee99',navy,7)
    a+=path('M-202 -46 Q-132 178 69 125 Q157 103 204 -22 L202 211 -209 205Z','#101e7e') .replace('<path','<path opacity=".29"')
    a+='</g>'
    a+=path('M-140 -86 Q-105 -148 -44 -155','none','white',15)
    a+=oval(-41,-19,45,60,'white',navy,13)+oval(56,-30,41,55,'white',navy,13)
    a+=path('M-40 88 Q-28 25 15 34 Q57 33 67 96 Q64 114 31 103 Q1 96 -22 106 Q-45 113 -40 88Z',navy)
    a+=path('M-27 91 Q-5 59 16 80 Q35 64 52 92 Q15 85 -27 95',red)
    a+=path('M-112 -21 Q-158 25 -134 40 Q-100 50 -112 -21','white',navy,7)
    a+=group(150,-152,1,27)+path('M-29 -99 Q0 -109 30 -98 L16 -10 -16 -10Z',yellow,navy,12)+circle(0,21,20,yellow,navy,10)+'</g>'
    return a+'</g>'
def ball(x,y,s,who,rot=0):
    a=group(x,y,s,rot)+circle(0,7,107,navy)
    a+='<g clip-path="url(#ball)">'+box(-110,-110,220,220,'white')
    if who=='US':
        for i in range(7):a+=box(-110,-103+i*31,220,16,'#f82c4c')
        a+=box(-109,-109,112,114,'#154ba5')
        for i in range(4):
            for j in range(5):a+=circle(-96+j*21,-86+22*i,4,'white')
    if who=='PL':a+=box(-110,0,220,110,'#fb2256')
    if who=='JP':a+=circle(0,0,57,'#f92755')
    if who=='MX':
        a+=box(-110,-110,77,220,'#00a974')+box(33,-110,77,220,'#f52c46')
        a+=path('M-16 22 L0 3 15 19 9 39 -6 42Z','#995422')+path('M-23 29 Q-4 61 23 28','none','#049343',5)
    if who=='FR':a+=box(-110,-110,77,220,'#2847cd')+box(33,-110,77,220,'#fa3655')
    if who=='CA':
        a+=box(-110,-110,61,220,'#ff3043')+box(49,-110,61,220,'#ff3043')+path('M0 -75 L10 -52 24 -58 20 -32 40 -37 30 -9 7 6 0 27 -7 6 -30 -9 -40 -37 -20 -32 -24 -58 -10 -52Z','#ff2842')
    a+='<path d="M-108 -14 Q-49 105 54 57 Q88 39 104 -12 V110 H-110Z" fill="#160956" opacity=".22"/></g>'
    a+=circle(0,0,100,'none',navy,7)
    if who=='US':
        a+=group(17,-6,1,-7)+path('M-90 -25 L-9 -19 0 -12 8 -19 89 -25 76 22 Q28 40 10 12 L0 1 -10 12 Q-30 40 -80 22Z',navy,navy,5)
        for j in (-57,27):a+=path(f'M{j} -16 l14 0 -15 34 -13 0Z','#5379b0')+path(f'M{j+19} -15 l6 0 -15 33 -6 0Z','white')
        a+='</g>'+oval(24,49,15,18,navy)
    elif who=='MX':
        a+=path('M-74 -28 L-25 -14 Q-45 28 -74 -28 M-11 -14 L38 -34 Q31 14 -11 -14','white',navy,6)
        a+=path('M-104 -83 Q-75 -105 -55 -89 L-28 -150 Q-8 -171 14 -152 L51 -94 Q96 -110 111 -93 Q92 -49 0 -51 Q-81 -44 -104 -83Z','#ffb825',navy,7)
        a+=path('M-53 -95 Q0 -77 50 -96','none','#ec3847',10)+path('M-85 -81 L-65 -68 -48 -78 -25 -65 0 -74 23 -64 49 -75 67 -69 89 -84','none','#00845b',6)
    else:
        for j in (-30,30):a+=oval(j,-5,21,26,'white',navy,6)
        if who=='FR':a+=oval(-15,-85,84,26,navy)
    return a+'</g>'
defs="""<defs>
<radialGradient id="space"><stop stop-color="#4935ae"/><stop offset="1" stop-color="#13113f"/></radialGradient>
<linearGradient id="sea" x2="0" y2="1"><stop stop-color="#57eeff"/><stop offset="1" stop-color="#006bff"/></linearGradient>
<pattern id="dot" width="23" height="23" patternUnits="userSpaceOnUse"><circle cx="4" cy="4" r="2.3" fill="#fff" opacity=".09"/></pattern>
<clipPath id="round"><circle r="191"/></clipPath><clipPath id="ball"><circle r="100"/></clipPath>
</defs>"""
def save(name,w,h,a):
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" stroke-linejoin="round" stroke-linecap="round">'+defs+a+'</svg>'
    (out/'source').mkdir(exist_ok=True)
    (out/'source'/(name+'.svg')).write_text(svg)
    png=out/(name+'.png')
    cairosvg.svg2png(bytestring=svg.encode(),write_to=str(png),output_width=w*2,output_height=h*2)
    im=Image.open(png).resize((w,h),Image.Resampling.LANCZOS)
    im.save(png,optimize=True)
    assert png.stat().st_size<6000000
    return im
logo=save('01-Avatar',1024,1024,field(1024,1024)+star(125,274,55,mint)+star(826,831,44,yellow)+mascot(495,533,1.93))
save('04-Transparent',1024,1024,mascot(484,567,1.88))
a=field(2560,1440)
for x,y,r in [(496,585,42),(1936,555,35),(860,887,36),(1732,859,29),(249,1052,61),(2199,368,49),(900,252,51),(1597,1130,44)]:a+=star(x,y,r,yellow if x%3 else mint)
a+=ball(211,653,2.05,'US',13)+ball(2348,781,1.98,'MX',-16)+ball(458,1036,1.13,'CA',-18)+ball(1997,334,1.19,'FR',19)
a+=mascot(749,732,.84)+group(1370,731,1,-3)+title(0,7,'MAP PANIC',171,'white',24)
a+=path('M-414 80 H-214 M214 80 H414','none',mint,12)+title(0,132,'CLUB',131,yellow,20)+'</g>'
a+=ball(1860,713,1.03,'PL',-12)+ball(1963,793,.73,'JP',14)
banner=save('02-Banner',2560,1440,a)
a=field(1280,720)
a+=title(640,177,'WHO TOOK TEXAS?',142,yellow,21,-2)
a+=ball(234,492,2.13,'US',-14)+ball(1052,514,1.98,'MX',10)
a+=group(661,457,1.52,13)+path('M-83 -124 H-4 V-76 L75 -53 104 -61 118 25 86 55 51 69 61 131 18 111 -23 38 -62 27 -87 48 -158 -19 -83 -19Z',yellow,navy,11)+star(-34,-23,38,'white')+title(36,19,'TX',60,navy)+'</g>'
a+=path('M417 374 L460 346 M380 345 L414 304 M434 425 L476 417','none','white',15)
a+=box(48,627,178,61,navy,16)+title(137,674,'EP 01',48,mint)
thumb=save('03-Thumbnail-EP01',1280,720,a)
review=Image.new('RGB',(1280,1220),'#0f1133')
review.paste(banner.resize((1280,720),Image.Resampling.LANCZOS),(0,0))
review.paste(banner.crop((507,509,2053,932)).resize((1100,301),Image.Resampling.LANCZOS),(88,748))
review.paste(logo.resize((128,128)),(88,1069))
review.paste(logo.resize((48,48)),(252,1109))
review.save('proof.jpg',quality=91)
