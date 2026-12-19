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
off=at('tea',-1)+.28
roll=at('roll')
plug=at('boil',1)+.16
drop=at('wait',2)
music=score(109,38,[7,None,None,9,10,None,9,None,5,None,2,None,None,0,None,None],
 [(0,.9),(off-.06,.94),(off,0),(at('calm'),0),(at('calm')+.15,.79),(roll,.9),(at('priority'),.66),(plug-.16,.04),(plug,.04),(plug+.2,.95),(drop,.8),(drop+.09,0),(at('alarm')+.3,0),(at('alarm')+.48,.83)])
reset()
click(off);pitch(off,590,55,.48,.14);whack(off,.15)
swoosh(roll-.15,.57,.14); whack(roll+.46,.18)
for i in range(10):note(roll+i*.056,45+i%2*4,.078,.11,0,'wood')
bell(at('roll',3))
a=at('station',2)
for n in [61,65]:note(a,n,.088,.47,-.23,'reed')
swoosh(plug-.32,.31,.15);click(plug);whack(plug,.145)
hiss(plug+.12,1.65,2200,8800,.048)
pitch(plug+.4,900,1470,.96,.043)
bell(at('wait')-.14,81)
click(at('alarm',-1)+.3);pitch(at('alarm',-1)+.31,550,67,.48,.14)
save(music)
