import hashlib,json,subprocess as sp,re,shutil,math
from pathlib import Path
from PIL import Image
import numpy as np
from itertools import chain
from datetime import timedelta
def digest(f):
    with open(f,'rb') as h:return hashlib.file_digest(h,'sha256').hexdigest()
def load(f):return json.loads(Path(f).read_text())
def probe(f):
    return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(f)]))['streams']
def audio(f):
    return sp.check_output(['ffmpeg','-v','error','-i',str(f),'-map','0:a:0','-c','copy','-f','hash','-hash','sha256','-']).decode().strip()
base='Map-Panic-Club-EP01-Who-Signed-for-Texas'
out=Path('delivery');out.mkdir(exist_ok=True)
mp4=out/(base+'-1080p.mp4')
music='timed/dialogue.m4a';sub='timed/EP01.en.srt'
assert digest(music)=='ffd01cbbc66b95687f1e2938b9ed54886fc7093b0ae9eecf7deaa87a564dc753'
assert digest(sub)=='fbb921c1bcf3da7ffa4d814bace927c0c37126641b5e3b55c54d305ea89363b6'
book=load('timed/score.json');caps=book['captions'];N=book['frames']
assert len(caps)==451 and len(book['lines'])==139 and N==12855
seen=set();bounds=[round(t*30) for t,_ in book['chapters']]+[N]
for i in range(11):
    data=load(f'checks/part{i}.json');seen.update(data['captions'])
    assert data['frames']==bounds[i+1]-bounds[i]
assert seen==set(range(len(caps)))
srt=Path(sub).read_text().strip().split('\n\n')
assert len(srt)==len(caps)
def stamp(t):
    h,m,s,ms=map(int,re.split('[:,]',t));return 3600*h+60*m+s+ms/1000
last=0
for j,(row,(a,b,c,g,*_)) in enumerate(zip(srt,caps),1):
    idx,span,words=row.splitlines()
    st,en=map(stamp,span.split(' --> '))
    assert int(idx)==j and words==g and '[' not in g and ']' not in g
    assert last<=st<en<=N/30 and max(abs(st-a),abs(en-b))<=.00051
    last=en
Path('build/concat.txt').write_text(''.join(f"file 'part{i}.mp4'\n" for i in range(11)))
sp.run(['ffmpeg','-v','error','-xerror','-y','-f','concat','-safe','0','-i','build/concat.txt','-i',music,'-map','0:v','-map','1:a','-map_metadata','-1','-metadata','title=Who Signed for Texas? | Map Panic Club EP01','-c','copy','-movflags','+faststart',str(mp4)],check=True)
v,a=probe(mp4)
assert (v['width'],v['height'],v['codec_name'],v['pix_fmt'],v['color_space'],v['avg_frame_rate'],int(v['nb_frames']))==(1920,1080,'h264','yuv420p','bt709','30/1',N)
assert (a['codec_name'],a['sample_rate'],a['channels'])==('aac','48000',2)
assert abs(float(v['duration'])-float(a['duration']))<.034
assert float(a['start_time'])==float(v['start_time'])==0
track=audio(mp4);assert track==audio(music)
r=sp.run(['ffmpeg','-nostats','-xerror','-i',str(mp4),'-vn','-af','loudnorm=I=-16:LRA=9:TP=-1.5:print_format=json','-f','null','-'],stderr=sp.PIPE,check=True)
loud=json.loads("{"+r.stderr.decode().rsplit("\n{",1)[1].split("}")[0]+"}")
metrics={key:float(loud['input_'+key]) for key in ['i','tp','lra']}
assert -20<metrics['i']<-12 and metrics['tp']<0,metrics
print('Audio verified',metrics,flush=True)
pts=sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','packet=pts_time','-of','csv=p=0',str(mp4)])
ts=sorted(map(float,pts.split()))
assert len(ts)==N and max(abs(t-i/30) for i,t in enumerate(ts))<.00001
# Inspect the decoded export, including every caption and both sides of the joins.
marks=sorted(set([0,N-1]+[x for y in bounds[1:-1] for x in [y-1,y]]+[round(t*30) for t in [5.8,74,77,88,138.7,139.5,186.9,187.3,188.7,207.9,208.5,251,291.6,293.3,322,345,394,395.7,423.2,425.8]]))
samples={round((u+w)*15):j for j,(u,w,*_) in enumerate(caps)}
sheets=Image.new('RGB',(1440,203*math.ceil(len(marks)/4)))
black=[];weak=[];count=0
with sp.Popen(['ffmpeg','-v','error','-xerror','-i',str(mp4),'-an','-vf','scale=480:270:flags=area','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE) as p:
    while True:
        raw=p.stdout.read(480*270*3)
        if not raw:break
        pic=np.frombuffer(raw,np.uint8).reshape(270,480,3)
        if pic.max()<43:black.append(count)
        if count in samples and pic[218:255,36:444].max()<110:weak.append(samples[count])
        if count in marks:
            j=marks.index(count);sheets.paste(Image.fromarray(pic).resize((360,203)),(j%4*360,j//4*203))
        count+=1
    assert p.wait()==0 and count==N
sheets.save('checks/export.jpg',quality=91)
assert len(samples)==451 and not weak,weak
assert all(x/30>=book['lines'][-1][3]-.034 for x in black),black[:12]
shutil.copy(sub,out/(base+'.en.srt'))
report=dict(studio='3.2.1',sha256=digest(mp4),aac=track,frames=count,video=v['duration'],audio=a['duration'],captions=len(samples),levels=metrics,darkFrames=len(black),sampleTimes=[round(x/30,3) for x in marks])
Path('checks/verified.json').write_text(json.dumps(report,indent=1))
print(report)
