"""Single-chapter preview. Execute from studio/ on a hosted runner."""
import json,os,sys,runpy,subprocess as sp,shutil
from pathlib import Path
from PIL import Image,ImageDraw
from director340 import review
from motion350 import suggestions
from dialogue import export_srt
from production import audit
import cinema as cam

assert os.environ.get('RUNNER_ENVIRONMENT')=='github-hosted'
book=cam.book
fps=book['fps']
i=int(sys.argv[1])-1
assert fps==30 and 0<=i<len(book['chapters'])
sys.argv=['desk_film.py',str(i)]
movie=cam.movie
cam.movie=lambda *args:None
film=runpy.run_path('desk_film.py')
cam.movie=movie
lo,hi=film['lo'],film['hi']
out=Path('../review');out.mkdir(exist_ok=True)
qa=Path('../checks')
part=f'part{i}'
draw=film['draw']
# Sample only the current chapter and both sides of each available splice.
samples=set()
for n,_,_,a,b,_ in book['lines']:
    for q in ((.12,.5,.88) if n in film['props'] else (.5,)):
        f=round((a+q*(b-a))*fps)
        if lo<=f<hi:samples.add(f)
for f in sorted(samples):draw(f,3,480)
board=Image.new('RGB',(960,588),'#161b2b')
pen=ImageDraw.Draw(board)
edges=[]
for j,bound in enumerate([lo,hi]):
    for side in (0,1):
        f=bound-1+side
        if f<0 or f>=book['frames']:continue
        pic=draw(f,3,480)
        frame=Image.fromarray(pic.toarray(colorType=cam.s.ColorType.kRGBA_8888_ColorType))
        assert frame.getbbox() and frame.size==(480,270)
        board.paste(frame,(480*side,294*j))
        pen.text((480*side+10,294*j+275),f"Frame {f}   {f/fps:.3f} s",fill='white')
        edges.append(f)
board.save(qa/'cuts.jpg',quality=94)
cam.text.seen.clear()
movie(part,lo,hi,960,3,film['review'])
notes=review(film['monitor'].shots)
proposals=suggestions(film['monitor'].shots,notes)
for item in proposals:item['preview_peak']=round(item['absolute_peak']-lo/fps,3)
(qa/'motion.json').write_text(json.dumps(proposals,indent=2))
(qa/'director.json').write_text(json.dumps(notes,indent=2))
meta=json.loads((qa/(part+'.json')).read_text())
caps=[];ids=[]
for idx,(a,b,*words) in enumerate(book['captions']):
    if a<hi/fps and b>lo/fps:
        caps.append([max(0,a-lo/fps),min((hi-lo)/fps,b-lo/fps),*words])
        ids.append(idx)
assert set(ids)==set(meta['captions']), (ids,meta)
name=f'EP01-Chapter-{i+1:02}-PREVIEW'
srt=out/(name+'.en.srt')
export_srt(caps,srt)
assert caps
readability=audit(dict(fps=fps,frames=hi-lo,volume=book['volume'][lo:hi],
                      chapters=[[0,'local']],captions=caps),srt.read_text())
(qa/'readability.json').write_text(json.dumps(readability,indent=2))
dest=out/(name+'.mp4')
# Trim the locked mix to exact output samples, keep video packets untouched.
sp.run(['ffmpeg','-v','error','-xerror','-y','-i',f'../build/{part}.mp4','-i','../timed/dialogue.m4a',
        '-map','0:v','-map','1:a','-c:v','copy','-af',f'atrim=start_sample={lo*1600}:end_sample={hi*1600},asetpts=PTS-STARTPTS',
        '-c:a','aac','-b:a','192k','-movflags','+faststart',dest],check=True)
v,a=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',dest]))['streams']
assert (v['width'],v['height'],int(v['nb_frames']),v['avg_frame_rate'])==(960,540,hi-lo,'30/1')
assert (a['sample_rate'],a['channels'])==('48000',2)
assert all(abs(float(stream['duration'])-(hi-lo)/fps)<.002 and abs(float(stream['start_time']))<.002 for stream in (v,a))
sp.run(['ffmpeg','-v','error','-xerror','-i',dest,'-f','null','-'],check=True)
lock=json.loads(Path('../timed/lock.json').read_text())
report=dict(version='3.5.0',chapter=i+1,fromFrame=lo,toFrameExclusive=hi,frames=hi-lo,edgeFrames=edges,
            sampled=len(samples),captions=len(ids),notes=notes,suggestions=proposals,video=v['duration'],
            audio=a['duration'],mix=lock['files']['dialogue.m4a'],sourceKeys=lock['key'],settings=film['tweaks'][i])
(qa/'report.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report))
