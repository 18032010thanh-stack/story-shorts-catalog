import sys,os,json,shutil,hashlib,subprocess as sp
from pathlib import Path
assert os.environ['RUNNER_ENVIRONMENT']=='github-hosted'
assert Path('kit321/VERSION').read_text().strip()=='3.2.1'
assert hashlib.sha256(Path('kit321/SHA256SUMS.txt').read_bytes()).hexdigest()=='2d5fcb93d62f5cb76802ae159cbc97704a8a0241951f400f47f547fc5df82473'
sp.run(['sha256sum','-c','--quiet','SHA256SUMS.txt'],cwd='kit321',check=True)
assert hashlib.sha256(Path('timed/score.json').read_bytes()).hexdigest()=='b3ab8188e52944cabef834fc560d6cd8715de3c3ecfc6f5e59d60ee139e2510e'
print('Validated original 3.2.1 manifest and score',flush=True)
shutil.copytree('kit321/.agents/skills/countryballs-github/assets/studio','studio')
shutil.copy('timed/score.json','studio')
for f in ['build','checks']:Path(f).mkdir()
os.chdir('studio')
sys.path.insert(0,os.getcwd())
p=Path('cinema.py')
p.write_text(p.read_text().replace('-preset veryfast -crf 17','-preset fast -crf 16'))
src=Path('../kit321/NightDesk/desk_film.py').read_text()
assert src.count('lo,hi,960,3,review')==1
src=src.replace('lo,hi,960,3,review','lo,hi,1920,3,review').replace('[2,4,6,8,10]','range(1,11)')
src=src.replace('def draw(frame,level,width):',Path('../master/props_hd.py').read_text()+'\n'+'def draw(frame,level,width):')
exec(compile(src,'desk_film.py','exec'),{})
