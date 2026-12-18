"""Check cut timing, separate dialogue sheets and the four downloaded masters."""
from timeline import *

def check_sheets():
 full={}
 for i,tag in [(-1,'Full')]+shorts:
  offset=40*F*max(0,i)
  entries=list(csv.DictReader(open('../edit/'+tag+'.csv',encoding='utf-8-sig')))
  last=0
  for row in entries:
   a,b=int(row['in_frame']),int(row['out_frame'])
   assert last<=a<b<=F*((40*len(scenes)) if i<0 else 40)
   assert stamp(a)==row['in'] and stamp(b)==row['out']
   last=b
   val=(a+offset,b+offset,row['speaker'],row['text'])
   idx=row['clip_id']
   if i<0:assert idx not in full;full[idx]=val
   else:assert full[idx]==val
  assert len(entries)==sum(1 for a,b,c,txt in full.values() if i<0 or offset<=a<offset+40*F)
  print(tag,len(entries),'cues verified')
 for i,sc in enumerate(scenes):
  assert sc['shots'][0]['start']==F*(40*i)
  assert sc['shots'][-1]['stop']==F*(40*i+40)
  assert all(q['actor'] in names or (q['actor']=='.' and not q['text']) for q in sc['shots'])
if __name__=='__main__':
 import sys
 check_sheets()
 if '--sheets' not in sys.argv:
  from finish import verify,run
  for i,tag in [(-1,config['slug'])]+shorts:
   target='../video/'+tag+'.mp4'
   verify(target,(40*len(scenes)) if i<0 else 40,i>=0)
   run('ffmpeg','-v','error','-xerror','-i',target,'-f','null','-')
