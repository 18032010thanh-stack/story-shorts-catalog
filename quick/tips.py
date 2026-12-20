"""Build the editor review sheet from the reports of a full preview."""
from pathlib import Path
import csv,sys,json
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'kit'))
from motion350 import suggestions
from director340 import review
base=Path(sys.argv[1])
data=json.loads((base/'report.json').read_text())
shots=[row for i in range(len(data['chapters'])) for row in json.loads((base/f'track{i}.json').read_text())]
notes=review(shots)
moves=suggestions(shots,notes)
with Path('quick/EP01-motion.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f)
    w.writerow(['Câu','Vai','Mốc nhấn gợi ý','Lý do rà','Động tác','Lựa chọn khác','Hướng nhìn'])
    for x in moves:
        t=x['absolute_peak']
        w.writerow([x['cue'],x['role'],f'{int(t//60):02}:{t%60:06.3f}',
           'Tư thế kéo dài' if x['reason']=='static_pose' else 'Thiếu phản ứng',
           x['primary'],x['alternative'],'Về phía người nói' if x['direction']=='toward speaker' else 'Về phía người nghe hoặc vật'])
print(len(moves),'motion suggestions')
