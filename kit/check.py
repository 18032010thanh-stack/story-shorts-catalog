import json,os,sys,hashlib,subprocess,zipfile,re,shutil
from pathlib import Path
assert os.environ['RUNNER_ENVIRONMENT']=='github-hosted'
root=Path('Countryballs');core=root/'.agents/skills/countryballs-github/assets/studio'
assert (root/'VERSION').read_text().strip()==json.load(open(core/'library.json'))['version']=='3.5.0'
night=root/'NightDesk'
subprocess.run([sys.executable,night/'test340.py'],check=True)
for f in [*night.glob('*.py'),*core.glob('*.py')]:compile(f.read_bytes(),str(f),'exec')
for f in root.rglob('*'):
 if f.is_file():
  assert f.suffix.lower() not in ['.m4a','.mp3','.mp4','.aac','.wav','.pyc','.env']
  assert not re.search(rb'sk_[a-zA-Z0-9]{28,}',f.read_bytes())
for f in (night/'audio350.py',night/'desk_audio.py',night/'original_music.py',night/'EP01.md',core/'dialogue.py'):shutil.copy(f,'.')
subprocess.run([sys.executable,night/'validate_v4.py'],check=True)
subprocess.run([sys.executable,'desk_audio.py'],check=True)
subprocess.run([sys.executable,night/'test350.py'],check=True)
b=json.load(open('timed/score.json'))
assert len(b['captions'])==451 and len(b['lines'])==139 and b['frames']==12855
assert all('[' not in g and ']' not in g for a,e,c,g,*_ in b['captions'])
subprocess.run([sys.executable,night/'production.py'],check=True)
for filename in ['art340.py','catalog.py','director340.py','cast340.py','production.py','smoke.py','desk_film.py']:shutil.copy(night/filename,'studio')
shutil.copytree(night/'scenes','studio/scenes')
shutil.copy('timed/score.json','studio')
subprocess.run([sys.executable,'smoke.py'],cwd='studio',check=True)
sys.path.insert(0,str(Path('studio').resolve()))
os.chdir('studio')
import cinema,runpy
cinema.movie=lambda *args:None
sys.argv=['desk_film.py','0']
runpy.run_path('../Countryballs/NightDesk/desk_film.py')
for t in (12.9,75,187.22,208.22,292.9,395.5):
 f=round(t*30)
 assert cinema.draw(f,3,640).tobytes()==cinema.draw(f,3,640).tobytes()
os.chdir('..')
print('EP01 validated. Generating portable archive.')
