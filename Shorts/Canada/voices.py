"""Revoice the two verified picture-identical approval mixes without re-encoding video."""
import subprocess as sp, os, pathlib, json, numpy as np, scipy.signal as sig, soundfile as sf
assert os.environ.get('RUNNER_ENVIRONMENT')=='github-hosted'
P=pathlib.Path
R=48000
out=P('review');out.mkdir(exist_ok=True)
def read(f,mono=True):
 data=sp.check_output(['ffmpeg','-v','error','-i',str(f),'-ar',str(R),'-ac',str(1 if mono else 2),'-f','f32le','-'])
 x=np.frombuffer(data,np.float32)
 return x if mono else x.reshape(-1,2)
def normalize(x,db):
 rms=np.sqrt(np.mean(x*x))
 return x*(10**(db/20))/max(.00001,rms)
def trim(name,dialog):
 x=read('takes/'+name+'.mp3')
 mask=np.flatnonzero(abs(x)>abs(x).max()*(.022 if dialog else .045))
 x=x[max(0,mask[0]-550):mask[-1]+1550]
 if dialog:
  gaps=np.where(np.diff(mask)>6000)[0]
  for j in reversed(gaps):
   i=mask[j]-max(0,mask[0]-550)
   x=np.concatenate((x[:i+2100],x[i+mask[j+1]-mask[j]-2100:]))
 return x
def sound(name,d,dialog):
 options=[name,name+'2',name+'3'] if name in ['chance','cold'] else [name]
 if name in ['shot','deny']:options=[name+'4']
 x=min([trim(k,dialog) for k in options],key=lambda a:abs(len(a)-d*R*.93))
 factor=len(x)/(d*R)
 if factor>1:
  x=np.frombuffer(sp.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-af',f'atempo={factor:.5f}','-f','f32le','-'],input=x.tobytes(),stdout=sp.PIPE,check=True).stdout,np.float32)
 x=x[:round(d*R)].copy()
 assert len(x)>.105*R,name
 x[:330]*=np.linspace(0,1,330);x[-1100:]*=np.linspace(1,0,1100)
 if dialog:
  print(name,'tempo',round(max(1,factor),2),'length',round(len(x)/R,3))
  x=sig.sosfilt(sig.butter(2,85,fs=R,btype='highpass',output='sos'),x)
 return x
voice=np.zeros((24*R,2));effects=np.zeros_like(voice);duck=np.ones(len(voice))
lines=[('snatch',.035,1.12),('mine',1.18,2.53),('bud',2.55,3.72),('take',4.12,5.22),('tree',5.24,6.44),('syrup',8.28,9.22),('sure',9.24,9.88),('angry',9.99,10.95),('chance',11.21,12.015),('deny',13.73,14.59),('wait',14.66,15.41),('shot',15.53,16.58),('mercy',16.64,17.91),('cold',18.07,18.91),('time',19.31,20.66),('sorry',21.05,22.13),('cakes',22.18,23.4)]
lines.append(('panic',12.06,13.17))
for name,start,stop in lines:
 if name=='chance':start=11.115
 if name=='cold':stop=19.015
 if name=='deny':start,stop=13.66,14.635
 if name=='shot':start,stop=15.50,16.62
 i=round(start*R);x=sound(name,stop-start,True);n=len(x)
 loud=name in ['angry','chance','shot','deny','wait','mercy','panic']
 x=.74*np.tanh(normalize(x,-10.6 if loud else -12.8))
 voice[i:i+n]=x[:,None]
 lo=max(0,i-3300);hi=min(len(duck),i+n+6400)
 duck[lo:hi]=np.minimum(duck[lo:hi],np.interp(np.arange(lo,hi),[lo,i,i+n,hi],[1,.47,.47,1]))
 if name in ('shot','deny'):duck[i:i+n]*=.70
for name,start,d,db in [('saw',6.63,1.62,-18),('ice',10.98,1.58,-19),('skate',13.17,.63,-21),('smack',13.65,.5,-18),('skate',14.51,.71,-22),('smack',15.45,.59,-17),('skate',16.33,.55,-23),('smack',17.96,.62,-18),('ding',19.06,.61,-24)]:
 x=sound(name,d,False);i=round(start*R);effects[i:i+len(x)]+=normalize(x,db)[:,None]
sf.write('dialog.wav',voice[:,0],R)
hashes=[]
for f in sorted(P('prior').glob('*.mp4')):
 music=read(f,False)[:24*R].copy()
 assert music.shape==voice.shape
 # Restore the underlying beat instead of the old synthesized voice.
 tag='A' if '-A-' in f.name else 'B'
 song=read('takes/'+tag+'.mp3',False).copy()
 offset=round((8.11 if tag=='A' else 8.13)*R)
 start=round(11.1*R)-offset
 song*=min(1.3,.244/max(.001,np.sqrt(np.mean(song[12*R-start:18*R-start]**2))))
 lo,hi=round(12.015*R),round(13.24*R)
 ticks=np.arange(lo,hi)/R
 fade=np.interp(ticks,[12.015,12.055,13.16,13.24],[0,1,1,0])[:,None]
 music[lo:hi]=music[lo:hi]*(1-fade)+fade*.72*np.tanh(song[lo-start:hi-start]*.41)
 gain=duck*1.13
 mix=voice+effects+music*gain[:,None]
 sf.write('mix.wav',.86*np.tanh(mix*1.25),R)
 dst=out/f.name.replace('V2-','V2-Voice-')
 sp.run(['ffmpeg','-v','error','-y','-i',str(f),'-i','mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',str(dst)],check=True)
 v,a=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(dst)]))['streams']
 assert int(v['nb_frames'])==720 and abs(float(a['duration'])-24)<.05
 def digest(file):return sp.check_output(['ffmpeg','-v','error','-i',str(file),'-map','0:v','-c','copy','-f','hash','-'])
 hashes.append(digest(dst));assert hashes[-1]==digest(f)
 sp.run(['ffmpeg','-v','error','-xerror','-i',str(dst),'-f','null','-'],check=True)
 print('Verified',dst,round(abs(read(dst,False)).max(),3),a['duration'])
assert len(hashes)==2 and hashes[0]==hashes[1]
