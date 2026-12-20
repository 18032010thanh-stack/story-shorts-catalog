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

# Recording sheet only. The acting tags belong in the script, never on screen.
with (folder/'takes.csv').open('w',encoding='utf-8-sig',newline='') as out:
    w=csv.writer(out,lineterminator='\n')
    w.writerow(['Tập','Câu','Vai','Giọng đề xuất','Lời có thẻ','Số ký tự','Lời hiện chữ','Mẫu dự kiến','Trạng thái'])
    for ep in ['EP02','EP03','EP04']:
        script=parse(folder/(ep+'.txt'))
        cues=list(csv.reader((folder/ep/'direction.csv').open(encoding='utf-8-sig')))[1:]
        assert len(cues)==len(script['rows'])
        test=0
        for cue,row in zip(cues,script['rows']):
            code=row['cast'][0]
            assert cue[1]==CAST[code][0] and cue[-1]==row['text'] and cue[5]==row['prop']
            pilot=(ep=='EP02' and row['id'] in (2,3,8,9))
            if pilot:test+=len(row['raw'])
            w.writerow([ep,cue[0],cue[1],names[code],row['raw'],len(row['raw']),row['text'],'Thử Mỹ và Canada' if pilot else '','Chưa thu'])
        if test:print(ep,'pilot characters',test)
