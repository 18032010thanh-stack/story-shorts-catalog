"""Compile a 12-chapter script, dispatch to GitHub, download verified release."""
from pathlib import Path
import csv,json,zipfile,io,hashlib,shutil,sys,subprocess as sp,os,tempfile,time,re
ROOT=Path(__file__).resolve().parents[1]
REPO=os.getenv('COUNTRYBALLS_REPO','18032010thanh-stack/story-shorts-catalog')
if not re.fullmatch(r'[a-zA-Z0-9_.-]+/[a-zA-Z0-9_.-]+',REPO):raise SystemExit('Expected owner/repo')
if not __debug__:raise SystemExit('Run without -O')
if not sys.flags.utf8_mode and os.name=='nt':
 os.environ['PYTHONUTF8']='1'
 os.execv(sys.executable,[sys.executable,'-X','utf8',*sys.argv])
def run(*args,wd=ROOT,show=False):
 return sp.run(args,cwd=wd,check=True,stdout=None if show else sp.PIPE,text=True).stdout
def sha(file):
 with open(file,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def stage(src,wd):
 slug=src.stem
 if not re.fullmatch('[a-z][a-z0-9-]{2,52}',slug):raise ValueError(slug)
 dest=wd/'.agents/skills'/ROOT.name
 # Publish only the runtime and its public reference files.
 allow=set((ROOT/'public-files.txt').read_text(encoding='utf-8').splitlines())
 for rel in sorted(allow):
  f=ROOT/rel
  if not f.resolve().is_relative_to(ROOT) or f.is_symlink():raise ValueError(rel)
  destfile=dest/rel
  destfile.parent.mkdir(parents=True,exist_ok=True)
  shutil.copyfile(f,destfile)
 assets=dest/'assets';studio=assets/'studio'
 meta=src.with_suffix('.md')
 edit=assets/'edit'
 if edit.exists():shutil.rmtree(edit)
 edit.mkdir()
 shutil.copyfile(assets/'Prompt-VI.md',edit/'Prompt-VI.md')
 shutil.copyfile(meta,edit/'YouTube.md')
 shutil.copyfile(src,studio/'story.txt')
 (studio/'episode.json').write_text(json.dumps(dict(slug=slug,cuts=[])))
 lib=json.loads((studio/'library.json').read_text())
 props={v for group in lib.values() if isinstance(group,str) for v in group.split()}
 heads=[]
 for j,l in enumerate(src.read_text().splitlines(),1):
  if not l.strip():continue
  if l.startswith('#'):
   loc,title,pair=map(str.strip,l[1:].split('|'))
   assert loc in lib['maps'] or loc in 'North Home Merged Britain Sydney Tokyo'.split(),loc
   assert len(pair)==2 and set(pair)<=lib['characters'].keys()
   assert pair[0]!=pair[1]
   heads.append('%02d:%02d %s'%(*divmod(len(heads)*40,60),title))
  else:
   w,who,v,n,*rest=l.split()
   n,_,hand=n.partition('@')
   assert not hand or (v!='item' and hand in ('rifle','lowergun')),(j,l)
   assert who[0]=='.' or who[0] in pair,(j,l)
   assert float(w)>0 and who[1] in '+-!?~' and n in props,(j,l)
   assert (v=='item' and who=='.~' and not rest) or (v in ('solo','duo','pair') and who[0] in lib['characters'] and rest),(j,l)
 assert len(heads)==12
 (edit/'Chapters.txt').write_text('\n'.join(heads)+'\n')
 for f in studio.glob('*.py'):compile(f.read_bytes(),str(f),'exec')
 print(run(sys.executable,'-X','utf8','-B','timeline.py',wd=studio).strip())
 run(sys.executable,'-X','utf8','-B','verify.py','--sheets',wd=studio)
 wf=wd/'.github/workflows/studio.yml';wf.parent.mkdir(parents=True)
 wf.write_text((assets/'studio.yml').read_text().replace('EPISODE_SLUG',slug))
 digest=hashlib.sha256()
 for f in sorted(wd.rglob('*')):
  if f.is_file():digest.update((f.relative_to(wd).as_posix()+sha(f)).encode())
 return digest.hexdigest()[:16]
def wait(slug):
 out=(ROOT.parents[2]/'Ket-qua'/slug)
 out.mkdir(parents=True,exist_ok=True)
 for _ in range(27):
  rows=json.loads(run('gh','run','list','-R',REPO,'--branch','studio/'+slug,'--limit','1','--json','status,url,conclusion'))
  if rows and rows[0]['status']=='completed':
   if rows[0]['conclusion']!='success':raise RuntimeError(rows)
   break
  time.sleep(90)
 else:raise TimeoutError(slug)
 run('gh','release','download',slug,'-R',REPO,'--skip-existing','-D',out)
 sums=(out/'SHA256SUMS.txt').read_text().splitlines()
 assert {slug+'.mp4','Editor.zip','Preview.jpg','Thumbnail.jpg'}=={x.split()[1] for x in sums}
 for x in sums:
  val,name=x.split()
  assert sha(out/name)==val,name
 review(slug,out)
def review(slug,out):
 with zipfile.ZipFile(out/'Editor.zip') as z:
  assert set(v for v in z.namelist() if not v.endswith('/'))=={'edit/'+n for n in ('Chapters.txt','Full.csv','Prompt-VI.md','YouTube.md')}
  cues=list(csv.DictReader(io.StringIO(z.read('edit/Full.csv').decode('utf-8-sig'))))
  assert len(z.read('edit/Chapters.txt').splitlines())==12
  assert cues and int(cues[-1]['out_frame'])<=11520
  words=sum(len(row['text'].split()) for row in cues)
  rate=max(len(row['text'].split())/float(row['seconds']) for row in cues)
  mb=(out/(slug+'.mp4')).stat().st_size//1048576
  log=ROOT/'references/lessons.md'
  if not any(x.startswith(slug+' |') for x in log.read_text().splitlines()):
   with log.open('a') as f:f.write(f'{slug} | {len(cues)} cues, {words} words, peak {rate:.1f} words/s, {mb} MiB. Decode, package and hashes passed.\n')
 print(slug,'verified',out)
if __name__=='__main__':
 op,name,*opts=sys.argv[1:]
 if op=='wait':wait(name);sys.exit()
 assert op in ['plan','submit']
 src=Path(name).resolve();slug=src.stem
 with tempfile.TemporaryDirectory() as tmp:
  wd=Path(tmp);code=stage(src,wd);print('Plan',code)
  if op=='submit':
   assert opts==['--approved-plan',code]
   branch='studio/'+slug;url='https://github.com/'+REPO+'.git'
   assert not run('git','ls-remote',url,'refs/heads/'+branch,'refs/tags/'+slug),'Already submitted'
   run('git','init','-q','-b',branch,wd=wd)
   run('git','add','-f','.agents','.github',wd=wd)
   run('git','-c','user.name=Countryballs Studio','-c','user.email=studio@users.noreply.github.com','commit','-qm','Produce '+slug,wd=wd)
   run('git','push',url,'HEAD:refs/heads/'+branch,wd=wd,show=True)
