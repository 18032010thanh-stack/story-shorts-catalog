"""GitHub-only renderer. Episode-specific acting lives in the project's scene.py."""
from pathlib import Path
import hashlib,json,os,subprocess as sp,sys,importlib.util
assert os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('RUNNER_ENVIRONMENT')=='github-hosted'
import numpy as np, soundfile as sf, skia
from PIL import Image
from voice import take
root=Path.cwd();ep=root/'episode';out=root/'review';out.mkdir(exist_ok=True)
assets=Path(__file__).resolve().parents[1]/'assets'
sys.path[:0]=[str(assets/'studio'),str(ep)]
import film
os.chdir(assets/'studio')
cfg=json.loads((ep/'project.json').read_text(encoding='utf8'))
approved=root/'approved';final=(approved/'preview.mp4').is_file()
R=48000;fps=30
def digest():
 h=hashlib.sha256()
 for base in (ep,assets/'studio',assets/'art',assets.parent/'scripts'):
  for p in sorted(base.rglob('*')):
   if p.is_file() and p!=ep/'run.json' and '__pycache__' not in p.parts and p.suffix not in ('.enc','.pyc'):
    h.update(str(p.relative_to(root)).encode());h.update(p.read_bytes())
 return h.hexdigest()
def read(name):
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(root/'private'/(take(name)+'.mp3')),'-ac','2','-ar',str(R),'-f','f32le','-']),np.float32).reshape(-1,2)
def build():
 import re
 tracks=[];cues={};cursor=0
 for line in cfg['lines']:
  k=take(line['id']);x=read(k);a=json.loads((root/'private'/(k+'.json')).read_text())['alignment']
  if k in cues:raise ValueError(k)
  chars=''.join(a['characters']);clean=re.sub(r'\[[^\]]*\]',lambda m:' '*len(m[0]),chars)
  words=[(m[0],a['character_start_times_seconds'][m.start()],a['character_end_times_seconds'][m.end()-1]) for m in re.finditer(r'\S+',clean)]
  start=float(line.get('start',cursor));stop=start+len(x)/R;cursor=max(cursor,stop+line.get('gap',0))
  phrases=[];idx=0
  for phrase in line['captions']:
   n=len(phrase.split());assert n>0
   group=words[idx:idx+n];assert len(group)==n,k
   phrases.append([start+group[0][1],start+group[-1][2],phrase]);idx+=n
  assert idx==len(words),k
  cues[k]=dict(start=start,end=stop,speaker=line['speaker'],captions=phrases,words=[[w,start+a,start+b] for w,a,b in words])
  tracks.append((start,x,line.get('gain',.85)))
 for item in cfg.get('sounds',[]):
  x=read(item['id']);tracks.append((item['start'],x,item.get('gain',.4)))
  cursor=max(cursor,item['start']+len(x)/R)
 frames=int(np.ceil(max(cursor,cfg.get('duration',0))*fps));assert frames>0
 y=np.zeros((frames*(R//fps),2))
 for start,x,gain in tracks:
  i=round(start*R);assert i>=0
  y[i:i+len(x)]+=x*gain
 if cfg.get('music'):
  b=cfg['music'];off=round(b.get('offset',0)*R);assert off>=0
  music=read('music')[off:off+len(y)];assert len(music)==len(y),'Provide a longer music excerpt'
  env=b['envelope'];y+=music*np.interp(np.arange(len(y))/R,*zip(*env))[:,None]
 sf.write(out/'mix.wav',.81*np.tanh(y),R)
 return dict(frames=frames,cues=cues,source=digest())
if final:
 meta=json.loads((approved/'edit.json').read_text());assert meta['source']==digest(),'Source changed. Preview again.'
 audio=approved/'preview.mp4';width=1080
else:
 meta=build();(out/'edit.json').write_text(json.dumps(meta,indent=2))
 audio=out/'mix.wav';width=720
height=width*16//9
mod=importlib.util.spec_from_file_location('scene',ep/'scene.py');scene=importlib.util.module_from_spec(mod);mod.loader.exec_module(scene)
dest=out/('final.mp4' if final else 'preview.mp4')
enc=['-c:a','copy'] if final else ['-c:a','aac','-b:a','192k']
proc=sp.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgba','-s',f'{width}x{height}','-r','30','-i','-','-i',str(audio),'-map','0:v','-map','1:a:0','-c:v','libx264','-pix_fmt','yuv420p','-crf','15' if final else '17','-preset','fast',*enc,'-movflags','+faststart',str(dest)],stdin=sp.PIPE)
ids=np.linspace(0,meta['frames']-1,20).astype(int).tolist();sheet=Image.new('RGB',(900,1280))
for i in range(meta['frames']):
 surf=skia.Surface(width,height);canvas=film.g=surf.getCanvas();canvas.clear(0xff314965);canvas.scale(width/540,width/540)
 scene.draw(canvas,i/fps,meta['cues'],assets)
 pix=surf.makeImageSnapshot().toarray(colorType=skia.ColorType.kRGBA_8888_ColorType)
 proc.stdin.write(pix.tobytes())
 if i in ids:
  j=ids.index(i);sheet.paste(Image.fromarray(pix).convert('RGB').resize((180,320)),(j%5*180,j//5*320))
proc.stdin.close();assert proc.wait()==0
sheet.save(out/'review.jpg',quality=92)
v,a=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(dest)]))['streams']
assert int(v['nb_frames'])==meta['frames'] and abs(float(a['duration'])-meta['frames']/30)<.05
sp.run(['ffmpeg','-v','error','-xerror','-i',str(dest),'-f','null','-'],check=True)
if final:
 def packet_hash(p):return sp.check_output(['ffmpeg','-v','error','-i',str(p),'-map','0:a','-c','copy','-f','hash','-'])
 assert packet_hash(dest)==packet_hash(audio)
else:(out/'mix.wav').unlink()
