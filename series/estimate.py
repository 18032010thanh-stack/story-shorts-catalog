from story import *
from pathlib import Path
from collections import Counter
import csv
names=dict(U='Roger',C='Will',M='Callum',B='George',G='Daniel',P='Liam',F='Lily',J='Laura')
folder=Path('series')
with (folder/'recording-plan.csv').open('w',encoding='utf-8-sig',newline='') as dst:
    w=csv.writer(dst,lineterminator='\n')
    w.writerow(['Tập','Chương','Tên chương','Số câu','Số ký tự có thẻ','Vai','Giọng dự kiến','Trạng thái'])
    for ep in ['EP02','EP03','EP04']:
        file=folder/(ep+'.txt')
        script=parse(file)
        for i,title in enumerate(script['chapters'],1):
            rows=[r for r in script['rows'] if r['chapter']==i]
            codes=sorted({r['cast'][0] for r in rows})
            w.writerow([ep,i,title,len(rows),sum(len(q['raw']) for q in rows),', '.join(CAST[c][0] for c in codes),', '.join(names[c] for c in codes),'Chưa thu ElevenLabs'])
        print(ep,summary(file)['characters'])
