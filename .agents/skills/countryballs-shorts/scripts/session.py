"""Seal approved audio inputs for one preview. Does not push to Git."""
from voice import take
import argparse,json,io,os,secrets,shutil,subprocess as sp,zipfile,re
from pathlib import Path
def seal(project,folder,repo):
 if not re.fullmatch(r'[\w.-]+/[\w.-]+',repo):raise ValueError('owner/repo')
 cfg=json.loads(project.read_text(encoding='utf8'))
 names=[take(q['id']) for q in cfg['lines']+cfg.get('sounds',[])]
 if len(names)!=len(set(names)) or 'music' in names:raise ValueError('Duplicate or reserved ID')
 buf=io.BytesIO()
 with zipfile.ZipFile(buf,'w') as z:
  for name in names:
   for ext in ('.mp3','.json'):z.write(folder/(name+ext),name+ext)
  if cfg.get('music'):z.write(folder/'music.mp3','music.mp3')
 key=secrets.token_hex(32);exe=shutil.which('openssl') or 'D:/PortableGit/usr/bin/openssl.exe'
 encrypted=sp.check_output([exe,'enc','-aes-256-cbc','-pbkdf2','-iter','120000','-salt','-pass','env:SESSION'],input=buf.getvalue(),env=dict(os.environ,SESSION=key))
 sp.run(['gh','secret','set','COUNTRYBALLS_SHORTS_SESSION','-R',repo],input=key.encode(),check=True)
 project.with_name('session.enc').write_bytes(encrypted)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('project',type=Path);p.add_argument('private',type=Path);p.add_argument('repo');a=p.parse_args()
 seal(a.project,a.private,a.repo)
