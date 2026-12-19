"""Build the edit from recorded takes and word timestamps, at natural speed."""
from pathlib import Path
import subprocess as sp, json, re, os, math
import numpy as np, scipy.signal as sig, soundfile as sf
assert os.environ.get('RUNNER_ENVIRONMENT')=='github-hosted'
D=Path(__file__).resolve().parent
R=48000
def read(name):
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(D/'audio'/(name+'.mp3')),'-ac','2','-ar',str(R),'-f','f32le','-']),np.float32).reshape(-1,2)
def level(y,target):
 return y*(10**(target/20))/max(.0001,np.sqrt((y*y).mean()))
def build():
 captions=[];times={};cursor=0.;takes=[];words={}
 gaps={'grab':.01,'share':.025,'idea':.05,'saw':.69,'warning':.02,'hockey':2.24,'panic':.35,'wait':.08,'beg':.79,'call':.14,'end':.67}
 for row in (D/'story.txt').read_text().splitlines():
  name,c,spoken,phrases=row.split('|')
  audio=read(name);a=json.loads((D/'audio'/(name+'.json')).read_text())
  s=''.join(a['characters']);ws=[m for m in re.finditer(r'\S+',s) if not m[0].startswith('[')]
  first=[a['character_start_times_seconds'][m.start()] for m in ws]
  times[name]=cursor;words[name]=[cursor+w for w in first]
  takes.append((name,cursor,audio))
  stop=cursor+len(audio)/R
  j=0
  for phrase in phrases.split(' / '):
   n=len(phrase.split());on=cursor+first[j]
   off=cursor+first[j+n] if j+n<len(ws) else stop
   if name=='panic':phrase=['NO!','NO, NO!','NO, NO, NO!'][j]
   captions.append([on,off,phrase.upper(),c,name])
   j+=n
  assert j==len(ws),name
  cursor=stop+gaps[name]
 N=round(cursor*30);dur=N/30;assert 25<=dur<=35
 # The line ends in "Canada plays hockey." The last word triggers the full reveal.
 drop=words['hockey'][-1]
 times.update(drop=drop,charge=words['warning'][-4],flare=words['warning'][-1],length=dur)
 times['strike']=drop+5.625
 times['steel']=times['strike']+.375
 times['bank']=drop+8.625
 times['save']=drop+10.5
 assert times['bank']<times['beg']+.4 and times['save']<times['call']+.4
 clock=np.arange(R*N//30)/R;voice=np.zeros((len(clock),2));fx=np.zeros_like(voice)
 duck=np.ones(len(clock))
 for name,at,a in takes:
  i=round(R*at);x=level(sig.sosfilt(sig.butter(2,78,fs=R,btype='highpass',output='sos'),a,axis=0),-15.4 if name not in ['panic','warning','beg'] else -14.8)
  x[:260]*=np.linspace(0,1,260)[:,None];x[-570:]*=np.linspace(1,0,570)[:,None]
  voice[i:i+len(x)]+=.79*np.tanh(1.6*x)
  v=np.max(abs(x[:len(x)//480*480].reshape(-1,960)),axis=1)
  from scipy.ndimage import maximum_filter1d,gaussian_filter1d
  gate=gaussian_filter1d(maximum_filter1d((v>.034).astype(float),23),5)
  duck=np.minimum(duck,1-.60*np.interp(clock,at+np.arange(len(v))*.01,gate,left=0,right=0))
 song=read('music')
 bass=sig.sosfilt(sig.butter(3,115,fs=R,output='sos'),song.mean(axis=1))
 rms=np.sqrt(np.mean(bass[:len(bass)//480*480].reshape(-1,480)**2,axis=1))
 onset=next(i for i in range(1630,1680) if rms[i]>np.percentile(rms[1650:1800],90)*.30)
 offset=round((onset/100-drop)*R)
 assert offset>=0
 bed=song[offset:offset+len(clock)]
 bed=level(bed[0:len(clock)],-13)
 env=np.interp(clock,[0,.28,3.7,8.5,times['charge'],drop-1.45,drop-.46,drop-.11,drop,drop+10.65,times['call']+.44,times['end'],dur-.41,dur],[0,.12,.16,.24,.32,.47,.12,.015,1.04,1.04,.33,.14,.11,0])
 def put(t,x):
  i=round(R*t);m=min(len(x),len(fx)-i)
  if x.ndim==1:x=x[:,None]
  fx[i:i+m]+=x[:m]
 def file(name,t,db,d):
  x=read('fx_'+name)[:int(R*d)]
  a=level(x,db);a[-1200:]*=np.linspace(1,0,1200)[:,None];put(t,a)
 import soundtrack as snd
 snd.foley=fx;snd.rng=np.random.default_rng(112)
 for t0 in [.01,times['idea']-.12,times['saw']+.26,times['warning']-.26,drop-.31,drop+.49,times['strike']-.26,times['steel']+.21,times['bank']-.33,times['save']-.28,times['end']-.16,dur-.47]:snd.swoosh(t0,.34,.21)
 snd.pitch(.045,1080,243,.28,.15);snd.pop(times['share']+.41,754,.11)
 file('saw',times['saw']+1.62,-20,1.28)
 snd.pitch(times['charge'],48,119,1.25,.09)
 file('ice',times['flare']-.07,-20,1.42);file('ice',drop,-17,1.28)
 snd.sparkle(drop+.09);snd.whack(drop,.42);snd.pitch(drop+1.72,890,174,.70,.10)
 snd.pop(drop+2.55,582,.15);snd.pop(drop+2.77,284,.13)
 for at in [times['bank'],times['save']]:
  snd.swoosh(at-.58,.24,.18);file('smack',at-.375,-18,.28)
 for k in ['strike','steel','bank','save']:
  at=times[k];snd.whack(at,.39);file('smack',at,-16,.48)
 for at in [drop+4.98,times['steel']+.31,times['bank']-.74,times['save']-.75]:file('skate',at,-22,.65)
 file('ding',times['call'],-19,.54);snd.sparkle(times['end']+.78);snd.pop(dur-.11,600,.13)
 y=voice+bed*(env*duck)[:,None]+fx*(.27+.73*duck)[:,None]
 y=.68*np.tanh(y*1.36);y[-1500:]*=np.linspace(1,0,1500)[:,None]
 sf.write(D/'mix.wav',y,R)
 print('Natural voice timing',times,'Music onset',onset/100,flush=True)
 return N,times,captions,words
