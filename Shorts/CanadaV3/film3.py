"""Maple Minor • Canada V4 • staging and photography."""
from pathlib import Path
import sys,os
from mix import build,D
sys.path.insert(0,str(D.parent/'Canada'))
import v2 as v
from v2 import *
import cairosvg
import io
from functools import lru_cache
from PIL import ImageDraw
# The legacy studio imports change cwd. All episode paths below are absolute.
N,T,captions,words=build()
S,H,J,A,L,B,F,Q,X,E=[T[n] for n in ['share','idea','saw','warning','drop','bank','save','call','end','length']]
U=T['strike'];Z=T['steel'];M=T['beg'];O=T['panic']
YELLOW='ffd446'; SKY='91f4ff'
@lru_cache(None)
def art(key):
 svg=(D/'art'/(key+'.svg')).read_bytes()
 raster=Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg,scale=4))).convert('RGBA')
 pixels=np.ascontiguousarray(raster,dtype=np.uint8)
 if key=='syrup':assert pixels[350,175,3]>230 and pixels[420,160,3]>230
 img=s.Image.fromarray(pixels,colorType=s.ColorType.kRGBA_8888_ColorType,copy=True)
 return img
def asset(key,x,y,z=1,a=0,flip=1):
 im=art(key)
 push(x,y,z,a);g.scale(flip*.25,.25)
 xx,yy={'helm':(180,196),'stick':(18,140),'maple':(116,255),'syrup':(50,65),'saw':(94,34),'puck':(33,18)}[key]
 g.drawImage(im,-xx*4,-yy*4,s.SamplingOptions(s.FilterMode.kLinear));end()
def woods(shake=0):
 shadow(423,492,49);asset('maple',423,492,.82,1.15*sin(t*3)+shake)
def wave(a,b):return zoom(t,a,b)
def glint(x,y,n,amt=1):
 for j in range(n):
  a=j*2.4;fx(x+sin(a)*82,y+cos(a)*70,amt*(.19+.16*cos(t*10+j)),16)
def emote(c,x,y,r,mood,tilt=0,sq=1,gear=0):
 shadow(x,y+r*.96,r*.98)
 push(x,y,r/100,tilt);g.scale(1/sq,sq)
 if gear>.001:
  disk(0,0,184,rad(0,0,184,'ccdcffff','aa60ebff','6707b3fa','00004aba'))
  for j in range(16):
   h=(t*1.6+j*.618)%1;xx=127*cos(j*13)
   line((xx,70-221*h),(xx+4,94-221*h),alpha(SKY,gear*sin(h*pi)),3)
 m.body(c)
 if gear>.001:asset('helm',0,-(1-gear)*131,gear)
 if c=='B' and t<L:top(-8,-81,.90,-7)
 push(7 if c=='C' else -6,7 if gear>.1 else -2)
 if mood=='cool':glasses()
 else:
  for k in [-1,1]:
   push(k*32,0);g.scale(k,1)
   if mood in ['happy','blink','closed']:
    path(P().moveTo(-22,2).quadTo(0,-25 if mood=='happy' else 17,22,2),I,6)
   elif mood in ['cold','angry','smug','calm']:
    h={'smug':-7,'calm':1,'angry':-28,'cold':-31}[mood]
    if mood=='cold':disk(0,0,47,rad(0,0,47,W,'80a4ffff','0011bffe'))
    p=P().moveTo(-29,8 if mood!='calm' else 0).lineTo(26,h).cubicTo(31,20,2,39 if mood=='angry' else 32,-29,8 if mood!='calm' else 0).close()
    obj(p,'bdfeff' if mood=='cold' else W,4.4)
    if mood=='cold':line((-17,7),(20,-18),W,5)
   elif mood=='ko':
    line((-15,-17),(15,17),I,6);line((15,-17),(-15,17),I,6)
   else:
    h=29 if mood=='fear' else 13 if k<0 else 25
    oval(0,0,22,h,W);oval(0,0,22,h,I,4)
   end()
 end()
 if mood=='fear':
  obj(P().moveTo(61,-60).quadTo(37,-20,61,-21).quadTo(82,-21,61,-60).close(),SKY)
  for k in [-1,1]:
   b=sin(t*40+k);line((k*39,-43),(k*14,-51+b*5),I,4)
 if mood=='angry':
  for j in range(4):
   push(54,-53,1,j*90);path(P().moveTo(3,14).quadTo(3,3,14,3),'ae1736',4.4);end()
 if mood=='ko':
  for j in range(3):star(75*sin(t*7+j*2.094),-113+11*cos(t*7+j*2.094),17,YELLOW)
 end()
def journey():
 w=wave(J+.27,J+1.68)
 return (uk[0]+(449-uk[0])*w,uk[1]+(592-uk[1])*w-91*sin(w*pi),uk[2]+(53-uk[2])*w)
def lens():
 if t<.88:return keys([(0,241,525,1.51),(.09,236,518,1.63),(.88,255,534,1.07)])
 if t<S:return keys([(.88,209,650,1.51),(S,214,646,1.72)])
 if t<H:return keys([(S,197,431,1.68),(H,216,451,1.42)])
 if t<J+.25:return keys([(H,216,451,1.42),(H+.37,656,429,.85),(H+.78,uk[0],uk[1],3.25),(J+.25,uk[0],uk[1],3.88)])
 if t<J+1.81:
  x,y,r=journey();return x-48*pulse(J+.28,1.38)-94*wave(J+1.4,J+1.81),y-72*wave(J+1.23,J+1.81),lerp(J+.27,J+1.35,3.88,1.17)
 if t<A:return keys([(J+1.81,408,516,1.51),(A,415,512,1.87)])
 if t<T['hockey']:return keys([(A,192,431,1.67),(A+1.32,192,424,1.88),(T['charge'],192,421,2.12),(T['flare'],193,419,2.7),(T['hockey'],193,419,2.16)])
 if t<L:return keys([(T['hockey'],193,419,2.16),(L-.29,210,428,1.36),(L,201,422,1.49)])
 if t<L+1.2:return keys([(L,201,422,1.49),(L+.36,211,385,1.32),(L+1.2,216,389,1.28)])
 if t<U-.58:return keys([(L+1.2,317,640,1.1),(L+2.82,315,640,1.13),(U-.58,313,666,1.16)])
 if t<U+.13:return keys([(U-.53,241,470,1.11),(U-.22,253,473,1.25),(U+.13,292,511,1.49)])
 if t<Z+.64:return keys([(U+.13,292,511,1.49),(Z,401,513,1.69),(Z+.64,328,551,1.1)])
 if t<B+.25:return keys([(Z+.64,328,551,1.1),(B-1.74,172,668,1.40),(B-.76,156,666,1.36),(B-.44,230,593,1.05),(B,180,635,1.24),(B+.25,139,662,1.25)])
 if t<F+.14:return keys([(B+.25,139,662,1.25),(B+.61,434,618,1.27),(F-.76,427,625,1.32),(F-.43,317,552,1.02),(F,412,610,1.15),(F+.14,426,607,1.18)])
 if t<Q:return keys([(F+.14,426,607,1.18),(Q,270,518,.96)])
 if t<X:return (270,511,1+.04*pulse(Q,X-Q))
 return keys([(X,254,528,1.05),(X+1.43,248,524,1.22),(E-.53,231,564,1.23),(E-.04,241,525,1.51)])
def morning():
 a=t if t<X else t-E
 woods()
 if a<0 and t<X+1.66:
  emote('B',419+221*wave(X+.83,X+1.66),634-67*pulse(X+.83,.83),53,'happy',9)
 if not .88<=a<S:
  emote('C',192,419+3*sin(a*6),73,'happy' if a<0 or a>S+.38 else 'fear' if a<.52 else 'calm',-4+7*bump(.17),1+.08*bump(.15))
  cakes(176,511,.81)
  if S+.1<t<H:hand(258,441+11*cos(11*t),13)
 x=201-22*pulse(.01,.68);y=648-31*pulse(.01,.68)+2*sin(6*a)
 emote('U',x,y,64,'cool' if a>=0 else 'happy' if a<-.95 else 'curious',-4-12*pulse(.07,.63),1-.12*pulse(.09,.34))
 if -.4667<a<0:
  u=zoom(a,-.4667,-.08);xx=x-4+123*(1-u);yy=y-2+85*(1-u)-63*sin(pi*u)
  push(xx,yy,.64,-4+125*(1-u));glasses();end()
  if a<-.07:hand(xx+42,yy+6,11,'25479d')
 u=zoom(a,-.04,.43);xx=282-19*u;yy=518+74*u-49*sin(pi*u)
 asset('syrup',xx,yy,.87,-6-26*u+10*sin(a*9)*u)
 if a>-.22:
  v=zoom(a,-.22,-.02);hand(xx-24-(1-v)*47,yy+19+63*(1-v),14,'23478a')
 hit(274,505,.02,.78)
def setup():
 x,y,r=journey()
 woods((2.4*sin(49*t) if J+1.66<t<A else 0))
 if t<A:
  emote('C',192,419,73,'calm' if t<J+1.67 else 'curious',-7*pulse(J+1.54,1.32));cakes(176,511,.8)
 emote('U',201,648,64,'cool',-6);asset('syrup',264,591,.82,-19);hand(241,606,14,'234b9c')
 if t>H+.23:
  if J+.27<t<J+1.79:
   streak(x,y,r,1)
   for k in range(1,13):
    a=zoom(t-k*.028,J+.27,J+1.68)
    disk(uk[0]+(449-uk[0])*a,uk[1]+(592-uk[1])*a-91*sin(a*pi),6-k*.27,'b8ffffff')
  emote('B',x,y+6*bump(J+1.67),r,'smug' if t<T['charge'] else 'fear',-17*pulse(J+.25,1.45)+7*bump(J+1.71),1+.18*bump(J+1.68))
  u=wave(J-.31,J+.14)
  if u>.01:
   k=r/53;w=wave(J+1.37,J+1.72)
   sx=x+k*(-51+45*w)+(13*sin(36*t)*w if t<A else 0);sy=y+k*(32-149*w)
   asset('saw',sx,sy,.9*k*u,16-20*w);hand(sx+52*k,sy-3*k,13*k,'32519c')
   if J+1.65<t<A:
    for j in range(9):
     f=(t*3.7+j*.183)%1
     push(420-f*(52+30*sin(j*8)),480-114*f+160*f*f+29*f*cos(j*3),1-f*.54,j*19+389*f);rec(-5,-2,5,2,1,'ffe17b');end()
 if t>=A:
  u=wave(A+1.28,T['charge']+.63);w=wave(T['charge'],T['flare'])
  rec(-80,101,780,966,0,alpha('0e1636',.16+.53*u))
  if u:frost(192,478,175*u,11)
  if w:disk(192,421,141,rad(192,421,141,alpha('fc8622',w),alpha('ec182c',w),'00fc1500'))
  mode='curious' if t<A+.72 else 'calm' if t<A+1.42 else 'blink' if t<T['charge'] else 'angry'
  dx=sin(90*t)*u*2.3
  emote('C',192+dx,419,73,mode,4*u-5,1-.11*u)
  if w:
   for k in (-1,1):
    push(198+dx+k*25,421,w,-k*20);oval(0,0,30,19,rad(0,0,25,W,'d6ff8933','00ff4221'));line((-12,0),(12,0),W,2.8);end()
  for j in range(9):
   f=(t*.83+j*.15)%1;push(79+29*j+13*sin(t*6+j),309+219*f,.09+j*.006,t*152+j*40);leaf(0,0,1);end()
  if t>T['flare']:ice(192,419,.84*wave(T['flare'],T['flare']+.52))
def sport():
 woods(4*bump(L)+2*bump(Z))
 # Puck rests on the ice. Contact is blade tip (98,99) on its left side.
 h=wave(L,L+.32)
 # Three slapshots. Each rebound stops at the blade before the next wind-up.
 left=Z+.72<=t<B+.53
 pivot=300 if left else 157
 shot=U if not left and t<B else B-.375 if left else F-.375
 facing=-1 if left else 1
 cx,cy,r,ang=keys([(L,192,417,79,0),(L+.29,187,395,90,-4),(O,193,408,80,2),
  (U-.63,183,407,76,5),(U-.34,140,423,69,-19),(U,157,404,70,12),(U+.08,157,404,70,12),
  (Z+.06,160,381,68,19),(Z+.28,157,404,70,1),(Z+.61,157,404,70,0),
  (Z+1.14,300,404,70,-3),(B-1.05,300,404,70,-3),(B-.69,320,420,69,19),(B-.375,300,404,70,-12),
  (B-.29,300,404,70,-12),(B+.08,297,386,70,-16),(B+.42,300,404,70,0),
  (B+.97,157,404,70,0),(F-.67,138,421,70,-20),(F-.375,157,404,70,12),(F-.29,157,404,70,12),(F+.1,164,394,70,17),(Q,239,381,66,-4)])
 if t<Q:
  frost(cx,cy+r,100+79*pulse(L,.89),7)
  if t<U-.22:ice(cx,cy,.77*h)
  if t>Z+.38:streak(cx,cy,r,1 if t<B else -1)
  # Both hands follow the shaft. Stick never follows the free puck.
  rot=keys([(L,-9),(L+.53,3),(shot-.69,4),(shot-.32,61),(shot,0),(shot+.075,0),(shot+.32,-71),(shot+.61,0)])[0]
  sx=cx+facing*(68+44*(1-wave(L+.37,L+.81)));sy=cy+32-218*(1-wave(L+.08,L+.42))
  # Keep the raised grip outside the helmet and follow through above the puck.
  if rot<0:asset('stick',sx,sy,1,rot*facing,facing)
  emote('C',cx,cy,r,'cold',ang,1+.13*bump(L)-.09*pulse(shot-.56,.49)+.10*bump(shot),h)
  if rot>=0:asset('stick',sx,sy,1,rot*facing,facing)
  if t>L+.31:
   push(sx,sy,1,rot*facing)
   for y in (-31,24):hand(0,y,13,'dd253d')
   end()
  hit(192,419,L,2.37);debris(192,419,L,1.32)
 if t<Z+.47:
  a=wave(Z+.055,Z+.47)
  asset('saw',443+260*a,475-206*a-94*sin(pi*a),.9,-4+402*a)
  hit(416,484,Z,1);debris(416,484,Z,.86)
 x,y=keys([(L,201,648),(L+.55,180,655),(Z+.66,182,648),(B-1.12,146,650),(B-.4,87,667),(B,87,667),(B+.10,87,667),(B+.48,1,543),(B+1.13,43,744),(F,44,719),(Q,178,611)])
 bx,by=keys([(L,449,592),(O,448,652),(Z+.04,448,649),(Z+.39,498,674),(F-.79,434,638),(F,473,643),(F+.07,473,643),(Q,353,606)])
 if t<B:
  x+=2.8*sin(58*t)*wave(L+1.63,L+2.06);y-=14*pulse(O+.47,.39)
 if t<F:bx+=2.4*cos(58*t)*wave(L+1.65,L+2.04)
 emote('U',x,y,61,'ko' if t>B else 'fear' if t>L+1.57 else 'cool',-6+4*sin(22*t)*wave(L+1.8,O)-355*wave(B+.08,B+.57),1+.18*bump(L+1.57)+.23*bump(B))
 emote('B',bx,by,54,'ko' if t>=F else 'fear' if t>L+1.65 else 'curious',5+4*sin(18*t)*wave(L+1.65,O)+39*wave(F,Q),1+.19*bump(L+1.65)+.21*bump(F))
 if T['wait']<t<B:
  for k in (-1,1):hand(x+k*54,y-36+8*cos(t*22),11,'32539c')
 if M<t<F:
  for k in (-1,1):hand(bx+k*42,by-40+10*sin(t*22),12,'374499')
 if t<Z+.56:
  if t>L+1.57:
   w=wave(L+1.57,L+2.58)
   push(x-4-82*w,y-2+109*w-18*sin(pi*w),.61,-6-116*w);glasses();end()
  w=wave(L+1.82,L+2.81)
  top(bx-3+28*w,by-44+143*w-96*sin(pi*w),.50,-3+212*w)
  asset('syrup',*fly(L+1.72,L+2.53,(264,591),(248,736),91),.76,lerp(L+1.72,L+2.53,-18,82))
 # Lock the puck between shots. Each free flight lasts 0.30 seconds.
 route=[(U+.075,341,535),(Z,415,484),(Z+.08,415,484),(Z+.38,116,535),
  (B-.30,116,535),(B,146,664),
  (B+.08,146,664),(B+.38,341,535),
  (F-.30,341,535),(F,423,647),(F+.08,423,647),(F+.38,703,372),(Q+.1,703,372)]
 px,py=341,535
 for (a,x0,y0),(b,x1,y1) in zip(route,route[1:]):
  if a<=t<b:
   w=(t-a)/(b-a);px=x0+w*(x1-x0);py=y0+w*(y1-y0)
   if (x1,y1)!=(x0,y0):
    for j in range(1,9):
     d=min(w,.016*j/(b-a));disk(px-d*(x1-x0),py-d*(y1-y0),10-.9*j,alpha(SKY,.83-j*.084))
   break
 if t<=U:
  assert px==341 and py==535
 if abs(t-shot)<.017:
  a=rot*pi/180
  tip=(sx+facing*(98*cos(a)-99*sin(a)),sy+98*sin(a)+99*cos(a))
  assert abs(px-facing*.60*30-tip[0])<2 and abs(py-tip[1])<3 and abs(rot)<3
  print('Puck contact at',t,tip,flush=True)
 shadow(px,py+12,16);asset('puck',px,py,.60,0 if t<=U else t*627)
 for a,x0,y0 in [(U,323,535),(B-.375,134,535),(F-.375,323,535),(B,146,664),(F,423,647)]:
  hit(x0,y0,a,1.04);debris(x0,y0,a,.87)
def bench():
 woods()
 emote('C',229,360+5*sin(t*5),68,'cold' if t<Q+.39 else 'calm',6*bump(Q+.18),1,1-wave(Q+.17,Q+.38))
 push(268,610+241*(1-wave(Q,Q+.23))+17*bump(Q+.23),.94)
 box(-211,-159,211,145,15,'283e5b',6);box(-221,-163,221,-107,8,RED,5)
 label('PENALTY BOX',0,-135,37,W,390,2)
 emote('U',-93,12,67,'ko' if t<Q+.61 else 'calm',-6)
 emote('B',92,12,65,'ko' if t<Q+.52 else 'blink',6)
 for x in [-203,0,203]:box(x-6,-107,x+6,123,5,'91e9fa',3)
 rec(-201,-106,201,114,0,'238ae9ff')
 for x in [-189,12]:poly([(x,-80),(x+24,-105),(x+55,-105),(x,-43)],'57ffffff')
 box(-218,98,218,153,9,'b9f3ff',5);box(-82,90,82,161,9,I,3)
 label('2:00' if t<Q+1.23 else '1:59',0,125,46,YELLOW,147,0);end()
def frame(i):
 global t,g
 t=i/30;old.t=v.t=t
 surf=s.Surface(720,1280);v.canvas(surf);g=v.g;g.scale(4/3,4/3)
 x,y,z=lens()
 k=sum(bump(a) for a in [.04,J+1.68,J+2.07,J+2.46,T['charge'],T['flare'],L,U,Z,B,F,Q+.23])
 strength=max(pulse(H,.79),pulse(J+.26,1.46),pulse(L-.17,.77),pulse(U-.32,.64),pulse(Z+.32,.77),pulse(B+.44,.64),pulse(F-.47,.67))
 push(270+7*k,480+6*k,z,1.3*k-4*pulse(H,.8)+3*pulse(J+.24,1.5)+4*pulse(B,.55));g.translate(-x,-y)
 push(-220,-150,.5);opt=s.SamplingOptions(s.FilterMode.kLinear);g.drawImage(bg,0,0,opt)
 if strength>.09:
  for j in range(1,6):g.drawImage(bg,(-1 if t<J else 1)*j*14*strength,0,opt,paint(alpha(W,.15*strength)))
 end()
 if t<H+.30 or t>=X:morning()
 elif t<L:setup()
 elif t<Q:sport()
 else:bench()
 end()
 if strength>.06:
  for j in range(48):
   a=j*2.4;l=174+((j*.145-t*1.86)%1)*328
   poly([(270+l*cos(a),465+l*sin(a)),(270+615*cos(a-.012),465+615*sin(a-.012)),(270+615*cos(a+.012),465+615*sin(a+.012))],alpha(W,.5*strength))
 rec(0,0,540,960,0,lin((0,0),(0,960),'54213950','00172958','00172958','42102346'))
 for start,stop,msg,c,name in captions:
  if start<=t<stop:
   y0={'panic':217,'wait':230,'beg':214,'hockey':142,'warning':162,'saw':158,'call':181,'end':182}.get(name,176)
   hue={'U':YELLOW,'C':W,'N':'ffecaf','B':SKY}[c]
   if name=='warning' and t>=T['charge']:hue='ffbe41'
   push(261,y0,.91+.09*zoom(t,start,start+.055)+.045*pulse(start+.035,.12),-2 if c!='N' else 0)
   label(msg,0,0,53 if len(msg)<=10 else 45,hue,429,4.6);end()
 for a in (L,Z,B,F):
  if a<=t<a+.09:rec(0,0,540,960,0,alpha(W,(.84 if a==L else .38)*(1-zoom(t,a,a+.09))))
 return surf.makeImageSnapshot().toarray(colorType=s.ColorType.kRGBA_8888_ColorType)
bg=v.world();uk=v.UK
out=D/'review';out.mkdir(exist_ok=True)
dst=out/'Canada-V4-Royalty-Preview.mp4'
proc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','720x1280','-r','30','-i','-','-i',str(D/'mix.wav'),'-map','0:v','-map','1:a','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',str(dst)],stdin=subprocess.PIPE)
ids=[round(a*30) for a in [0,.46,1.44,S+.82,H+1.3,J+.56,J+1.93,J+2.35,A+.42,A+2.14,T['charge']+.5,T['flare']+.4,L-.34,L+.47,L+1.05,L+1.44,L+1.77,L+2.10,L+2.48,L+2.82,O+.48,U-.33,U,U+.19,Z+.09,B-1.45,B-.375,B+.12,M+.68,F-.375,F+.05,Q+.61,X+1.68,E-.28,E-.035]]
sheet=Image.new('RGB',(6*207,6*386),'#142034')
for i in range(N):
 pix=frame(i);proc.stdin.write(pix.tobytes())
 if i in ids:
  k=ids.index(i);x=k%6*207;y=k//6*386
  sheet.paste(Image.fromarray(pix).convert('RGB').resize((207,368),Image.Resampling.LANCZOS),(x,y))
  ImageDraw.Draw(sheet).text((x+6,y+370),'%05.2f s'%(i/30),fill='white')
proc.stdin.close();assert proc.wait()==0
sheet.save(out/'Canada-V4.jpg',quality=92)
vv,aa=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(dst)]))['streams']
assert int(vv['nb_frames'])==N and abs(float(aa['duration'])-E)<.05
print('Verified',vv['nb_frames'],aa['duration'])
subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(dst),'-f','null','-'],check=True)
