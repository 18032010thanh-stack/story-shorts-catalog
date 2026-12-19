"""Generate the original instrumental bed and timed foley on the GitHub runner."""
from pathlib import Path
import sys,json,re,subprocess as sp
import numpy as np
base=Path(__file__).resolve().parent
private=base.parent/'private'
sys.path.insert(0,str(base.parent/'.agents/skills/countryballs-shorts/assets/studio'))
import soundtrack as st
from soundtrack import R,tm,put,fizz,note,swoosh,pop,whack,sparkle,pitch
cfg=json.loads((base/'project.json').read_text())
markers={}; cursor=0; levels=[]
for q in cfg['lines']:
 k=q['id']
 a=json.loads((private/(k+'.json')).read_text())['alignment']
 s=re.sub(r'\[[^\]]*\]',lambda m:' '*len(m[0]),''.join(a['characters']))
 markers[k]=[cursor+a['character_start_times_seconds'][m.start()] for m in re.finditer(r'\S+',s)]
 data=sp.check_output(['ffmpeg','-v','error','-i',str(private/(k+'.mp3')),'-ac','2','-ar',str(R),'-f','f32le','-'])
 x=np.frombuffer(data,np.float32)
 levels.append(float(np.sqrt(np.mean(x*x)))*q.get('gain',.85))
 cursor+=len(x)/(2*R)+q.get('gap',0)
def at(k,i=0):return markers[k][i]
end=cursor+1.
def reset():
 st.foley=np.zeros((int(end*R),2),dtype=np.float32)
def hiss(a,d,lo,hi,v):
 x=tm(d); put(a,v*fizz(x,lo,hi)*np.sin(x*np.pi/d)**1.3)
def bell(a,n=83):
 for shift in [0,12,19]:note(a,n+shift,.056,.68,.12,'bell')
def click(a):
 for offset,n in [(0,720),(.041,435)]:
  x=tm(.078);put(a+offset,.19*(fizz(x,900,6900)+np.sin(6.283*n*x))*np.exp(-61*x))
def score(tempo,root,pattern,cut):
 beat=60/tempo
 for bar in range(int(end/(beat*4))+1):
  t=bar*beat*4
  low=root+[0,5,0,7,3,5,0,7][bar%8]
  for i in range(8):
   v=t+beat*(i*.5+.065*(i%2))
   x=tm(.085)
   put(v,(.054 if i%2 else .034)*fizz(x,5100,11700)*np.exp(-49*x),.27)
   if i in (0,3,4,7):
    note(v,low+[0,0,0,7,12,0,0,10][i],.16,.38,-.08,'bass')
   if i in (0,5):
    x=tm(.24);put(v,.18*np.sin(6.283*(49*x+2.4*(1-np.exp(-41*x))))*np.exp(-18*x))
   if i in (2,6):
    x=tm(.13);put(v,.11*fizz(x,500,4700)*np.exp(-29*x),-.15)
   if i in (1,4,7):
    for j in [16,22,26]:note(v,low+j,.034,.18,-.35,'wood')
   j=pattern[(bar%2)*8+i]
   if j is not None:note(v,root+24+j,.07,.34,.24,'wood')
 x=np.arange(len(st.foley))/R
 mono=np.interp(x,[z[0] for z in cut],[z[1] for z in cut])
 return st.foley*mono[:,None]
def save(music):
 level=float(np.median(levels))
 limit=min(1.35,max(.32,level/.085))
 # project.json applies 0.22 to the composite bed. Voice takes are left intact.
 y=limit*(music*.87+st.foley*2.25)
 y*=np.clip((cursor-np.arange(len(y))/R)/.23,0,1)[:,None]
 print('Timeline',round(cursor,3),'Median speech RMS',round(level,4),'Bed RMS',round(np.sqrt(np.mean(y*y))*.22,4))
 sp.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(R),'-ac','2','-i','-','-b:a','256k',str(private/'music.mp3')],input=np.clip(y,-.98,.98).astype('<f4').tobytes(),check=True)
st.rng=np.random.default_rng(419)
reset()
toss=at('gift',-1);stop=at('post')
box=at('box',2);back=at('back')-.2; tag=at('marker',1);go=at('fly',2)
ring=at('ring')-.42;land=at('sign')-.15;duck=at('duck',-1)+.28
music=score(124,40,[0,3,None,7,None,None,10,7,5,None,None,3,2,None,None,None],
 [(0,.89),(stop-.1,.9),(stop,0),(at('post',3),.8),(back-.12,.8),(back,0),(at('address'),.79),(go,.9),(ring-.2,.82),(ring,0),(land,0),(land+.2,.76),(at('duck'),0),(duck,.1),(duck+.15,.81)])
reset()
swoosh(toss,.39,.14);pitch(stop,650,165,.22,.13)
click(box);whack(box,.16)
swoosh(back-1,1,.13);pitch(back-.75,330,770,.67,.046);whack(back,.19)
for i in range(4):hiss(tag+i*.18,.13,1900,4600,.09)
click(at('marker',-1))
swoosh(go-.05,.74,.18);pop(go+.96,460)
swoosh(go+1.09,.64,.16);bell(ring,79);bell(ring+.29,75)
whack(land,.19);pop(land+.12)
hiss(at('keep'),.33,1650,6100,.068);pop(at('duck',3),690)
swoosh(duck-.14,.4,.19);swoosh(duck+.38,.39,.19);pitch(duck+.28,360,925,.45,.056)
save(music)
