"""Hosted preflight, board, blocking reel, clean-room packaging."""
from pathlib import Path
import os,sys,shutil,subprocess as sp,zipfile,json,tempfile,hashlib
assert os.environ['RUNNER_ENVIRONMENT']=='github-hosted'
root=Path('Countryballs').resolve()
skill=root/'.agents/skills/countryballs-github'
core=skill/'assets/studio'
example=root/'Huong-dan/Cinematic'
out=Path('publish-kit').resolve()
out.mkdir(exist_ok=True)
assert not any(p.suffix in {'.mp4','.m4a','.pyc'} for p in root.rglob('*'))
assert 'release create' not in (skill/'assets/studio.yml').read_text()
assert len(json.loads((core/'library.json').read_text())['characters'])==21
with tempfile.TemporaryDirectory() as td:
    tmp=Path(td)
    for ext in ['txt','md']:
        shutil.copy(root/('Kich-ban/war-twice-sfx.'+ext),tmp/('check-dialogue.'+ext))
    cmd=[sys.executable,'-B',str(skill/'scripts/studio.py'),'plan',str(tmp/'check-dialogue.txt')]
    sp.run(cmd,check=True)
    (tmp/'check-dialogue.captions.json').write_text((example/'north.json').read_text())
    sp.run(cmd,check=True)
    assert sp.run(cmd[:3]+['submit',cmd[-1]]).returncode!=0
src=Path('source.m4a').resolve()
work=Path('studio').resolve()
report=Path('board').resolve()
report.mkdir(exist_ok=True)
sys.path.insert(0,str(work))
os.chdir(work)
from score import compile_score
from stage import pose,D,S,state,lens,m
from dialogue import read
import numpy as np
score=compile_score(str(example),str(src),30)
assert len(score['shots'])==184 and score['duration']>480 and len(score['captions'])>400
from world import HOME,alive,shock,frame_plan
assert len(HOME)==21 and not alive('F',356) and not alive('K',259) and not alive('R',163)
assert shock(227.18)>0 and shock(227.24)<0
assert all(row['speaker'] in HOME and row['reaction'] in HOME for row in score['shots'])
for at in D['mapChanges']:
    def setup(t):
        return frame_plan(next(q for q in score['shots'] if q['start']<=t<q['stop']),t)
    assert setup(at-.5)==setup(at+.5)
assert [line[3] for line in score['captions'] if 487.89<=line[0]<489.89]==['Enjoy Emperor','POLAAAND,','IDIOTS!']
assert state(305.5)[1]=='lifting' and state(385.79)[1]=='crooked'
assert state(447.4)[0]=='hide'
assert lens(13.21,D['accents'],1)==(1,0,0)
assert lens(13.21,D['accents'],2)[0]>1
assert pose('U',78.28,D['beats']['U'])[1]>.7
assert all(0<=x[0]<x[1]<=score['duration'] for x in score['captions'])
assert all(x[0]>=p[1] for p,x in zip(score['captions'],score['captions'][1:]))
for item in ['score.json','timing-review.json','English.srt']:shutil.copy(item,report)
import cinema
from PIL import Image
def picture(t):
    return Image.fromarray(cinema.draw(int(round(t*30)),3,640).toarray(colorType=m.s.ColorType.kRGBA_8888_ColorType))
# The first frame on a fresh map must match a second draw from cache.
for at in (12.90,67.40,298.1,23.30,211.1,227.29,258.28,355.97):
    fresh=picture(at)
    assert fresh.tobytes()==picture(at).tobytes(), ('new map',at)
from PIL import ImageDraw,ImageFont
font=ImageFont.truetype('DejaVuSans-Bold.ttf',15)
for name,lo,hi in [('France',12.9,17.4),('North',67.4,85.2),('Texas',298.1,310.4),('Restore',379.5,387.4),('Damage',443.4,452.4)]:
    board=Image.new('RGB',(1200,4*261),'#142238')
    g=ImageDraw.Draw(board)
    for j,t in enumerate(np.linspace(lo+.15,hi-.22,12)):
        x=j%3*400;y=j//3*261
        pic=picture(t).resize((392,220),Image.Resampling.LANCZOS)
        board.paste(pic,(x+4,y+4))
        who=score['captions'][cinema.bisect_right(cinema.clock,t)-1][2]
        tag=state(t)[1] if name in ('Texas','Restore','Damage') else name
        g.text((x+14,y+230),f'{int(t//60):02}:{t%60:05.2f}   /   {who}   /   {tag}',fill='#ffd666',font=font)
    board.save(report/(name+'-board.jpg'),quality=92)
# Pose-to-pose pass. Expose each drawing for three video frames and keep original sound.
cmd='ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 640x360 -r 10 -i - -ss 67.4 -t 17.8 -i'.split()+[src,'-map','0:v','-map','1:a','-c:v','libx264','-vf','format=yuv420p','-c:a','copy',report/'North-animatic-PREVIEW.mp4']
with sp.Popen(cmd,stdin=sp.PIPE) as proc:
    for i in range(178):proc.stdin.write(picture(67.4+i*.1).convert('RGB').tobytes())
    proc.stdin.close();assert proc.wait()==0
sp.run(['ffmpeg','-v','error','-xerror','-i',report/'North-animatic-PREVIEW.mp4','-f','null','-'],check=True)
for key in ('UPDATE-3.2.0.txt','CHANGELOG.md','MIGRATION.md','DIRECTOR-GUIDE.md'):assert (root/key).stat().st_size>300
for row in (root/'SHA256SUMS.txt').read_text().splitlines():
    digest,rel=row.split('  ',1)
    assert hashlib.file_digest((root/rel).open('rb'),'sha256').hexdigest()==digest
print('3.2.0 + A2 B3 C3. Source clock, archive checks, motion, camera and props OK')
