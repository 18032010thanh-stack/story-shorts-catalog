"""Prepare a readable dialogue script, direction worksheet and estimate. Text only."""
import csv,sys,math
from pathlib import Path
from story import parse,summary,CAST,LIB
ep=sys.argv[1];folder=Path('series')
src=folder/(ep+'.txt');book=parse(src);stats=summary(src)
dest=folder/ep;dest.mkdir(exist_ok=True)
script=['# '+book['title']]
with (dest/'direction.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f,lineterminator="\n")
    w.writerow(['Mã câu','Vai nói','Vai nghe trong hình','Góc máy','Diễn xuất nền','Đạo cụ','Nhịp nhấn','Lời đọc thử'])
    for c,title in enumerate(book['chapters'],1):
        script.extend(['','## '+title,''])
        for j,r in enumerate([q for q in book['rows'] if q['chapter']==c],1):
            who=r['cast'];role=CAST[who[0]]
            script.extend([role[0]+': '+r['raw'],''])
            camera='Hai vai' if len(who)>1 else ('Cận vật' if r['fx']=='click' else 'Một vai')
            w.writerow([f'C{c:02}L{j:03}',role[0],CAST[who[1]][0] if len(who)>1 else '',camera,role[2],r['prop'],r['fx'],r['text']])
(dest/'Script.md').write_text('\n'.join(script).rstrip()+'\n')
print(ep,stats,'character allowance including 15% revisions',math.ceil(stats['characters']*1.15))
