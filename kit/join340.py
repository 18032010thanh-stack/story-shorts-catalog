import json,subprocess as sp,shutil
from pathlib import Path
book=json.load(open('timed/score.json'))
bounds=[round(t*book['fps']) for t,_ in book['chapters']]+[book['frames']]
for i,(lo,hi) in enumerate(zip(bounds,bounds[1:])):
    data=json.load(open(f'checks/part{i}.json'))
    assert data['frames']==hi-lo and data['fps']==book['fps']
ids=set()
for i in range(len(book["chapters"])):ids.update(json.load(open(f'checks/part{i}.json'))['captions'])
assert ids==set(range(len(book['captions'])))
Path('build/list.txt').write_text(''.join(f"file 'part{i}.mp4'\n" for i in range(len(book["chapters"]))))
out=Path('review');out.mkdir(exist_ok=True)
dst=str(out/'Who-Signed-for-Texas-PREVIEW.mp4')
sp.run('ffmpeg -y -v error -f concat -safe 0 -i build/list.txt -i timed/dialogue.m4a -map 0:v -map 1:a -c copy -movflags +faststart'.split()+[dst],check=True)
sp.run(['ffmpeg','-xerror','-v','error','-i',dst,'-f','null','-'],check=True)
v,a=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',dst]))['streams']
assert abs(float(v['duration'])-float(a['duration']))<.07
assert int(v['nb_frames'])==book['frames']
for f in ['timed/readability.json','EP01.md','timed/EP01.en.srt']:shutil.copy(f,out)
r=dict(frames=book['frames'],audio=a['duration'],video=v['duration'],resolution=[v['width'],v['height']],captions=len(ids),lines=len(book['lines']),chapters=book['chapters'])
print(r)
Path('checks/report.json').write_text(json.dumps(r,indent=2))
import hashlib
def digest(path):
    with open(path,'rb') as f:return hashlib.sha256(f.read()).hexdigest()
def audio(path):
    return sp.check_output(['ffmpeg','-v','error','-i',path,'-map','0:a:0','-c','copy','-f','hash','-hash','sha256','-']).decode().strip()
assert audio(dst)==audio('timed/dialogue.m4a')
assert (v['width'],v['height'],v['avg_frame_rate'])==(960,540,'30/1')
r.update(audioHash=audio(dst),score=digest('timed/score.json'),srt=digest('timed/EP01.en.srt'),videoHash=digest(dst))
r['parts']=[dict(index=i,status=Path(f'checks/part{i}.status').read_text().strip(),sha=digest(f'build/part{i}.mp4')) for i in range(len(bounds)-1)]
Path('checks/report.json').write_text(json.dumps(r,indent=2))
print('Preview verified:',r['videoHash'],[x['status'] for x in r['parts']])
