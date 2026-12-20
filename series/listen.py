"""Editorial listening reel and integrated levels from the decoded animatic."""
import sys,json,os,subprocess as sp
from pathlib import Path
assert os.environ['RUNNER_ENVIRONMENT']=='github-hosted'
src=next(Path('source/review').glob('*.mp4'))
qa=json.load(open('source/checks/qa.json'))
out=Path('listen');out.mkdir(exist_ok=True)
import hashlib
assert hashlib.file_digest(src.open('rb'),'sha256').hexdigest()==qa['sha256']
cmd=['ffmpeg','-v','info','-nostats','-xerror','-i',str(src),'-vn','-af','loudnorm=I=-16:LRA=9:TP=-1.5:print_format=json','-f','null','-']
res=sp.run(cmd,check=True,stderr=sp.PIPE)
levels=json.loads('{'+res.stderr.decode().rsplit('\n{',1)[1].split('}')[0]+'}')
marks=[0,qa['timeline'][3][0],qa['timeline'][6][0],float(qa['video'])-6]
samples=[]
for t in marks:
    samples.append(sp.check_output(['ffmpeg','-v','error','-ss',str(t),'-i',str(src),'-vn','-t','6','-ar','16000','-ac','1','-f','s16le','-']))
sp.run(['ffmpeg','-v','error','-f','s16le','-ar','16000','-ac','1','-i','-','-b:a','64k',str(out/'sample.mp3')],input=(b'\x00'*9600).join(samples),check=True)
d=dict(source=src.name,at=marks,lufs=levels['input_i'],peak=levels['input_tp'])
print(d)
(out/'listen.json').write_text(json.dumps(d))
