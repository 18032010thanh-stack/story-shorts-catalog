from pathlib import Path
import json,re,csv
def plan():
 times=json.load(open('times.json'))
 lib=json.load(open('studio/library.json'))
 props={p for g in lib.values() if isinstance(g,str) for p in g.split()}
 rows=[];titles=[]
 for row in open('shots.txt'):
  if row.startswith('#'):
   titles.append(row[2:].strip());continue
  cue,pair,who,view,n=row.split()
  a,off=re.fullmatch(r'(\d+)([+\-][\d.]+)?',cue).groups()
  st=round((times[int(a)-1]/1000+float(off or 0))*24)
  assert len(pair)==2 and len(set(pair))==2 and who[0] in pair and who[1] in '+-?!' and set(pair)<=lib['characters'].keys(),row
  assert view in ('solo','duo','pair') and n.split('@')[0] in props,row
  rows.append((st,len(titles)-1,pair,who,view,n,cue))
 assert len(titles)==12 and rows[0][0]==0
 frames=round(495.699592*24)
 out=[];story=[]
 for i,(st,chapter,pair,who,view,n,cue) in enumerate(rows):
  en=rows[i+1][0] if i+1<len(rows) else frames
  assert en-st>=12,(i,en-st,cue)
  story.extend([f'# Home | {titles[chapter]} | {pair}',f'{en-st} {who} {view} {n} Cue {cue}'])
  out.append([i+1,chapter+1,titles[chapter],st,en,round(st/24,3),lib['characters'][who[0]],who[1],pair,view,n,cue])
 Path('studio/story.txt').write_text('\n'.join(story)+'\n')
 with open('Shots.csv','w',encoding='utf-8-sig') as f:
  w=csv.writer(f);w.writerow('shot chapter title in_frame out_exclusive seconds speaker mood pair view prop srt'.split());w.writerows(out)
 print(len(rows),'shots',frames,'frames',len(set(r[2] for r in rows)),'layouts')
if __name__=='__main__':plan()
