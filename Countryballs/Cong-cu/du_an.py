"""Countryballs portable project helper. Python 3.11+, no media rendering."""
from pathlib import Path
import argparse,csv,json,sys,subprocess as sp,zipfile,hashlib,tempfile,shutil,os
ROOT=Path(__file__).resolve().parents[1]
SKILL=ROOT/'.agents/skills/countryballs-github'
INDEX={x['slug']:x for x in json.loads((ROOT/'Phim/index.json').read_text(encoding='utf-8'))}
def digest(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def loadcsv(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def need(condition,msg):
 if not condition:raise SystemExit(msg)
def restore(name,out):
 source=ROOT/'Luu-tru'/name
 need(not out.exists(),'Chon thu muc dich chua ton tai')
 out.mkdir(parents=True)
 if name=='border-break':
  with zipfile.ZipFile(source/'Border-Break-Studio.zip') as z:
   need(z.testzip() is None,'Invalid legacy ZIP')
   for path in z.namelist():
    need((out/path).resolve().is_relative_to(out.resolve()),'Unsafe legacy file')
    if path.startswith('border-break/'):z.extract(path,out)
  return out/'border-break/studio'
 studio=out/'studio';studio.mkdir()
 for file in source.iterdir():
  if file.name not in ('shared.json','workflow-original.yml'):shutil.copy2(file,studio/file.name)
 for fn,expected in json.loads((source/'shared.json').read_text()).items():
  p=SKILL/'assets/studio'/fn
  need(digest(p)==expected,'Asset checksum: '+fn)
  shutil.copy2(p,studio/fn)
 shutil.copytree(ROOT/'Phim'/name,out/'edit')
 return studio
def fmt(frame):
 ms=round(frame*1000/24);return f'{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}'
def rows(name):
 c=loadcsv(ROOT/'Phim'/name/'Full.csv')
 need(len(c)==INDEX[name]['cues'],name+' cue count')
 last=0
 for i,r in enumerate(c,1):
  a,b=int(r['in_frame']),int(r['out_frame'])
  need(r['clip_id']==f'L{i:03}' and last<=a<b<=11520 and r['text'].strip(),name+' '+r['clip_id'])
  need(float(r['seconds'])>0 and abs(float(r['seconds'])-(b-a)/24)<.001,name+' duration')
  last=b
 return c
def check():
 need(sys.version_info>=(3,11),'Python 3.11+ required')
 if (ROOT/'SHA256SUMS.txt').exists():
  for line in (ROOT/'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():
   h,n=line.split('  ',1)
   need(digest(ROOT/n)==h,'Changed file: '+n)
 total=0
 for name in INDEX:
  c=rows(name);total+=len(c)
  recording=loadcsv(ROOT/'Phim'/name/'Thu-am.csv')
  need(sorted((r['clip_id'],r['text'],r['speaker'],r['filename']) for r in recording)==[(r['clip_id'],r['text'],r['speaker'],r['clip_id']+'.wav') for r in c],name+' recording sheet')
  with tempfile.TemporaryDirectory() as td:
   s=restore(name,Path(td)/'original')
   for f in s.glob('*.py'):compile(f.read_bytes(),str(f),'exec')
   sp.run([sys.executable,'-B','-X','utf8','timeline.py'],cwd=s,check=True,stdout=sp.PIPE)
   need(loadcsv(s.parent/'edit/Full.csv')==c,name+' mismatched original timeline')
  print(name,len(c),'OK')
 print('Verified',len(INDEX),'films,',total,'cues')
def main():
 p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest='op',required=True)
 s.add_parser('check')
 for op in ['restore','srt','voices','video']:
  sub=s.add_parser(op);sub.add_argument('name',choices=INDEX);sub.add_argument('path',type=Path)
 args=p.parse_args()
 if args.op=='check':return check()
 n=args.name;out=args.path.resolve()
 if args.op=='restore':print(restore(n,out));return
 if args.op=='video':
  need(digest(out)==INDEX[n]['sha256'],'Different file. Check version before using cues.');print('Exact release file');return
 c=rows(n)
 if args.op=='srt':
  with out.open('x',encoding='utf-8',newline='\n') as f:
   for i,r in enumerate(c,1):
    f.write(f"{i}\n{fmt(int(r['in_frame']))} --> {fmt(int(r['out_frame']))}\n{r['text']}\n\n")
  print('Timing draft only:',out);return
 need(out.is_dir(),'Missing voice directory')
 wanted={r['clip_id'] for r in c};seen={}
 for f in out.iterdir():
  if f.is_file() and f.suffix.lower() in ('.wav','.mp3') and f.stat().st_size>0:
   seen.setdefault(f.stem,[]).append(f.name)
 missing=sorted(wanted-seen.keys());extra=sorted(seen.keys()-wanted);duplicate=sorted(k for k,x in seen.items() if len(x)>1)
 print('Missing',missing,'Extra',extra,'Duplicate',duplicate)
 if missing or extra or duplicate:raise SystemExit(1)
 print('Voice filenames OK. Check audio content and timing separately.')
if __name__=='__main__':main()
