from pathlib import Path
import json, csv, os
os.chdir(Path(__file__).resolve().parent)
F=24
shorts=[(0,'01-The-Runaway-Border'),(3,'02-The-Infinite-Queue'),(6,'03-The-Six-Foot-Train')]
names=dict(U='USA',C='Canada',M='Mexico',B='Britain',F='France',S='Switzerland',J='Japan',A='Australia')
moods={'+':'playful','-':'dry','?':'curious','!':'shocked','~':'action'}
scenes=[]
for line in open('story.txt'):
 if not line.strip():continue
 if line.startswith('#'):
  loc,title,pair=map(str.strip,line[1:].split('|'))
  scenes.append(dict(loc=loc,title=title,pair=pair,shots=[]))
 else:
  n,actor,view,prop,*words=line.strip().split()
  scenes[-1]['shots'].append(dict(weight=float(n),actor=actor[0],mood=actor[1],view=view,prop=prop,text=' '.join(words)))
for i,sc in enumerate(scenes):
 start=F*(40*i+(10 if i==0 else 0)); dur=F*40*(i+1)-start
 weights=sum(q['weight'] for q in sc['shots']);count=0
 for k,q in enumerate(sc['shots']):
  q['start']=start+round(count*dur/weights);count+=q['weight']
  q['stop']=start+round(count*dur/weights);q['k']=k;q['scene']=i
def stamp(f):
 t=round(f*1000/F);return f'{t//60000:02d}:{t//1000%60:02d}.{t%1000:03d}'
def cues():
 for a,b,c,e,msg in [(0.06,1.42,'U','+',"I'm taking one day off!"),(1.65,3.03,'U','+',"Canada, you're in charge!"),(3.31,4.02,'C','+','Oh, cool!'),(4.23,5.4,'C','+','I fixed the border.'),(6.9,8.10,'U','!','You erased it?!'),(8.56,9.48,'C','+',"You're welcome!")]:
  yield round(a*F),round(b*F),c,e,msg
 for sc in scenes:
  for q in sc['shots']:
   if q['text']:yield q['start']+3,q['stop']-5,q['actor'],q['mood'],q['text']
if __name__=='__main__':
 Path('../edit').mkdir(exist_ok=True)
 lines=list(cues())
 for i,tag in [(-1,'Full')]+shorts:
  base=max(0,i)*F*40
  with open('../edit/'+tag+'.csv','w',encoding='utf-8-sig') as f:
   w=csv.writer(f);w.writerow(['clip_id','in','out','in_frame','out_frame','seconds','speaker','delivery','text'])
   for j,(a,b,c,e,msg) in enumerate(lines):
    if i>=0 and not base<=a<base+40*F:continue
    w.writerow([f'L{j+1:03d}',stamp(a-base),stamp(b-base),a-base,b-base,round((b-a)/F,3),names[c],moods[e],msg])
    if i==-1 and len(msg.split())*F/(b-a)>3.55:print(j+1,round((b-a)/F,2),msg)
 print(len(lines),sum(len(q[-1].split()) for q in lines))
