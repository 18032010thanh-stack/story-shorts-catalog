"""Offline integration test, run against the extracted package on GitHub."""
from pathlib import Path
import json,subprocess as sp,sys,shutil,os
assert os.getenv("RUNNER_ENVIRONMENT")=="github-hosted"
s=Path('.agents/skills/countryballs-shorts');ep=Path('episode');ep.mkdir()
p=Path('private');p.mkdir()
(p/'test.json').write_text(json.dumps({'alignment':{'characters':list('Map test'),'character_start_times_seconds':[i/10 for i in range(8)],'character_end_times_seconds':[(i+1)/10 for i in range(8)]}}))
sp.run(['ffmpeg','-v','error','-f','lavfi','-i','sine=f=330:d=1','private/test.mp3'],check=True)
(ep/'project.json').write_text(json.dumps({'lines':[{'id':'test','speaker':'N','text':'Map test','captions':['Map','test']}]}))
(ep/'scene.py').write_text("""import film
def draw(canvas,t,cues,assets):
 assert cues['test']['captions'][1][0]==.4
 film.push(270,480,.9)
 film.body('C')
 film.end()
""")
for mode in ['preview','final']:
 (ep/'run.json').write_text(json.dumps({'mode':mode}))
 sp.run([sys.executable,str(s/'scripts/render.py')],check=True)
 assert (Path('review')/(mode+'.mp4')).stat().st_size>1000
 if mode=='preview':Path('review').rename('approved')
print('Independent episode pipeline passed')

