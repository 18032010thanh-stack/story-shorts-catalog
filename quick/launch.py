"""Resolve a single changed chapter using git, then invoke the installed Studio."""
import os,subprocess as sp,re,shutil
from pathlib import Path
before=os.environ['BEFORE']
if not re.fullmatch('[0-9a-f]{40}',before):raise ValueError('Bad base commit')
changed=sp.check_output(['git','diff','--name-only',before,'HEAD','--','quick/chapters'],text=True).splitlines()
if len(changed)!=1:raise ValueError('One changed chapter required for quick preview')
p=Path(changed[0])
if not re.fullmatch(r'(10|[0-9])\.json',p.name):raise ValueError('Use scenes 0 through 10')
for scene in Path('quick/chapters').glob('*.json'):
    shutil.copy(scene,Path('NightDesk/scenes')/scene.name)
os.environ['CHAPTER']=str(int(p.stem)+1)
print('Selected chapter',os.environ['CHAPTER'],flush=True)
sp.run(['bash','NightDesk/fast350.sh'],check=True)
