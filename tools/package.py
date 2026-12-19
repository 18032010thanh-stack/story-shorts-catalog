import hashlib,zipfile,subprocess as sp,sys,re,json
from pathlib import Path
S=Path('.agents/skills/countryballs-shorts')
movie=S/'assets/ep01/Canada-V4-Royalty-FINAL.mp4'
sha='3dc8a8376fc154e95b67d81d53f2fea9b6e22593bce422354bb8e08d9ab4dc83'
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
tracked=sp.check_output(['git','ls-files','-z']).decode().split('\0')
files=[Path(f) for f in tracked if f and (f.startswith(str(S.as_posix())+'/') or f in ['00-BAT-DAU.md','.gitignore','.github/workflows/shorts.yml'])]
for p in files:
 assert p.suffix in ['.py','.txt','.md','.svg','.png','.json','.yml'] or p.name=='.gitignore',p
 assert not re.search(rb'(sk_[A-Za-z0-9_-]{18,}|gh[pousr]_[a-zA-Z0-9]{25,}|github_pat_[A-Za-z0-9_]{30,}|-----BEGIN .*PRIVATE KEY)',p.read_bytes()),p
 if p.suffix=='.py':compile(p.read_bytes(),str(p),'exec')
assert all(p in files for p in (S/'SKILL.md',S/'assets/studio/map.json',S/'assets/ep01/render.py',S/'scripts/render.py',Path('.github/workflows/shorts.yml')))
print('Checked',len(files),'files')
if '--check' in sys.argv:sys.exit()
assert digest(movie)==sha
files.extend([movie,S/'assets/art/EP01.png'])
manifest=''.join(digest(f)+'  '+f.as_posix()+'\n' for f in sorted(files))
out=Path('Countryballs-Shorts-Studio-v1.0.1.zip')
with zipfile.ZipFile(out,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for f in sorted(files):z.write(f,'Countryballs-Shorts/'+f.as_posix(),compress_type=zipfile.ZIP_STORED if f.suffix in ['.png','.mp4'] else zipfile.ZIP_DEFLATED)
 z.writestr('Countryballs-Shorts/SHA256SUMS.txt',manifest)
with zipfile.ZipFile(out) as z:
 assert z.testzip() is None
 z.extractall('test')
Path('SHA256SUMS.txt').write_text(digest(out)+'  '+out.name+'\n')
print(out,out.stat().st_size,digest(out))
