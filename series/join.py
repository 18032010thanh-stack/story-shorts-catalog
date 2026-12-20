from pathlib import Path
import sys,subprocess as sp,json,shutil,hashlib,os
from story import parse,summary
from dialogue import export_srt
assert os.getenv('RUNNER_ENVIRONMENT')=='github-hosted'
ep=sys.argv[1];data=parse(ep+'.txt');out=Path('review');out.mkdir(exist_ok=True)
count=0;caps=[];ch=[];ids=[]
for i in range(4):
    book=json.load(open(f'checks/score{i}.json'));proof=json.load(open(f'checks/part{i}.json'))
    assert book['frames']==proof['frames'] and proof['captions']==list(range(len(book['captions'])))
    for r in book['rows']:
        ids.append(r['id'])
        if r['first']:ch.append([round(count/30+max(0,r['a']-.55),3),data['chapters'][r['chapter']-1]])
    caps.extend([[a+count/30,b+count/30,*rest] for a,b,*rest in book['captions']])
    count+=book['frames']
assert ids==list(range(1,len(data['rows'])+1)) and len(ch)==8
assert all(0<=a<b<=count/30 and '[' not in g and ']' not in g for a,b,_,g,_ in caps)
assert all(l[1]<=r[0]+.0001 for l,r in zip(caps,caps[1:]))
for kind in ('mp4','wav'):
    Path('build/'+kind+'.txt').write_text(''.join(f"file 'part{i}.{kind}'\n" for i in range(4)))
dst=out/(ep+'-ANIMATIC.mp4')
sp.run('ffmpeg -v error -xerror -y -f concat -safe 0 -i build/mp4.txt -f concat -safe 0 -i build/wav.txt -map 0:v -map 1:a -c:v copy -af loudnorm=I=-16:TP=-1.5:LRA=9 -ar 48000 -c:a aac -b:a 192k -movflags +faststart'.split()+[dst],check=True)
sp.run(['ffmpeg','-v','error','-xerror','-i',dst,'-f','null','-'],check=True)
v,a=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',dst]))['streams']
assert (v['width'],v['height'],int(v['nb_frames']))==(960,540,count)
assert abs(float(v['duration'])-float(a['duration']))<1/30
export_srt(caps,out/(ep+'.en.srt'))
shutil.copy(ep+'.txt',out)
report=dict(**summary(ep),studio='3.5.0',temporary_voice='Kokoro v1.0, not approved for final',video=v['duration'],audio=a['duration'],frames=count,captions=len(caps),timeline=ch,sha256=hashlib.file_digest(dst.open('rb'),'sha256').hexdigest())
print(report)
Path('checks/qa.json').write_text(json.dumps(report,indent=2))
