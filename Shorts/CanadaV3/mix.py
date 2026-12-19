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
 locked=json.loads((D/'locked.json').read_text())
 for row in (D/'story.txt').read_text().splitlines():
  name,c,spoken,phrases=row.split('|')
  first,duration=locked[name]
  times[name]=cursor;words[name]=[cursor+w for w in first]
  stop=cursor+duration
  j=0
  for phrase in phrases.split(' / '):
   n=len(phrase.split());on=cursor+first[j]
   off=cursor+first[j+n] if j+n<len(first) else stop
   if name=='panic':phrase=['NO!','NO, NO!','NO, NO, NO!'][j]
   captions.append([on,off,phrase.upper(),c,name])
   j+=n
  assert j==len(first),name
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
 assert N==913 and abs(drop-14.395)<.0001
 return N,times,captions,words
