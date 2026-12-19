import sys,subprocess,os,runpy,csv,json,shutil
from pathlib import Path
from PIL import Image
import film as m
part=int(sys.argv[1])
rows=list(csv.DictReader(open('../Shots.csv',encoding='utf-8-sig')))
assert len(rows)==len(m.scenes)
os.makedirs('../build',exist_ok=True)
chosen=[i for i,r in enumerate(rows) if (int(r['chapter'])-1)//2==part]
assert chosen==list(range(min(chosen),max(chosen)+1))
def getshot(i):
 q=m.scenes[i]['shots'][0]
 assert (q['start'],q['stop'])==(int(rows[i]['in_frame']),int(rows[i]['out_exclusive']))
 return q
cached={}
def atlas(i):
 pair=m.scenes[i]['pair']
 phase=str(sum(getshot(i)['start']/24>=t for t in (162.8,258.25,355.95)))
 os.environ['MAP_PHASE']=phase
 tag=pair+phase
 if tag not in cached:
  sys.argv=['atlas.py',str(i)]
  runpy.run_path('atlas.py')
  cached[tag]=Path('layout.json').read_bytes()
  if Path('both'+phase+'.png').exists():Path('both'+phase+'.png').rename('both'+phase+pair+'.png')
 else:Path('layout.json').write_bytes(cached[tag])
 m.geo_layout.cache_clear()
# Exercise every shot before encoding the part.
sheet=Image.new('RGB',(4*320,180*((len(chosen)+3)//4)),'#172039')
for j,i in enumerate(chosen):
 atlas(i)
 q=getshot(i)
 img=m.render(round(q['start']*.55+q['stop']*.45),q).makeImageSnapshot()
 sheet.paste(Image.fromarray(img.toarray(colorType=m.s.ColorType.kRGBA_8888_ColorType)).resize((320,180)),(j%4*320,j//4*180))
sheet.save('../build/board-%02d.jpg'%part,quality=90)
cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','960x540','-r','24','-i','-','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-threads','3','-preset','veryfast','-crf','21','-g','48','../build/%02d.mp4'%part]
count=0
with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
 for i in chosen:
  atlas(i)
  for surf in m.frames(i,False):
   proc.stdin.write(surf.makeImageSnapshot().tobytes());count+=1
 proc.stdin.close();assert proc.wait()==0
assert count==getshot(chosen[-1])['stop']-getshot(chosen[0])['start']
print(part,count,'preview frames')
