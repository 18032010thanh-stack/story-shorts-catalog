"""Summarize already rendered Actions assets. This script copies the original boards and reads timing JSON."""
import json,sys,csv,shutil
from pathlib import Path
base=Path(__file__).parent
ep=sys.argv[1]
directory=Path(sys.argv[2])
qa=json.loads((directory/'qa.json').read_text())
def stamp(t):
    return f'{int(t//60):02}:{int(t%60):02}'
folder=base/ep
items=[];subs=[];t=0;rows=[]
for i in range(4):
    shutil.copyfile(directory/f'part{i}.jpg',folder/f'part{i}.jpg')
    timing=json.loads((directory/f'score{i}.json').read_text())
    acting=json.loads((directory/f'acting{i}.json').read_text())
    for a,b,c,g,*_ in timing['captions']:
        if b-a<.35 or len(g)/(b-a)>24:
            subs.append((stamp(t+a),g,round(b-a,2),round(len(g)/(b-a),1)))
    for n in acting['moves']:
        items.append([stamp(n['absolute_peak']+t),n['cue'],n['role'],n['reason'],n['primary'],n['alternative']])
    for r in timing['rows']:
        rows.append((r['id'],r['chapter'],round(t+r['a'],3),round(t+r['b'],3),r['prop'],r['text']))
    t+=timing['duration']
assert abs(t-float(qa['video']))<.002 and len(rows)==qa['lines']
with (folder/'timing.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['Câu','Chương','Bắt đầu (s)','Kết thúc (s)','Đạo cụ dự kiến','Thoại thử'])
    w.writerows(rows)
with (folder/'motion.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['Điểm xem lại','Câu','Vai','Cảnh báo','Gợi ý','Phương án khác'])
    w.writerows(items)
text=['# '+ep+' · '+qa['title'],'','[Kịch bản](Script.md) · [Bảng cảnh](direction.csv) · [Mốc thoại](timing.csv) · [Diễn xuất](motion.csv) · [Ý đồ](BRIEF.md)','',
      f"Bản thử {stamp(t)} · 960 × 540 · 30 fps · {qa['frames']} khung hình · {qa['captions']} cụm chữ trên hình và SRT. Thời lượng hình {qa['video']} giây và tiếng {qa['audio']} giây. Giọng Kokoro thử nhịp. Mốc có thể thay đổi sau khi thu thật.",
      '','## Mốc chương','']
text+=[' · '.join(f'[Hình chương {i*2+1}–{i*2+2}](part{i}.jpg)' for i in range(4)),'']
for at,name in qa['timeline']:text.append('- '+stamp(at)+' '+name)
text+=['','## Cụm chữ cần kiểm tra trên điện thoại','']
for at,g,d,cps in subs:text.append(f'- {at} · “{g}” · {d} giây · {cps} ký tự/giây')
if not subs:text.append('Không có cụm dưới 0,35 giây hoặc vượt 24 ký tự mỗi giây trong bản đọc thử.')
text+=['','## Ghi chú kỹ thuật','',f'Có {len(items)} gợi ý chuyển động. Các mốc được tính từ dữ liệu dàn cảnh. Giữ khoảng lặng khi có dụng ý hài.','',
    'Mã SHA-256 của video trong ZIP','',"`"+qa['sha256']+"`"]
(folder/'README.md').write_text('\n'.join(text)+'\n')
print(ep,qa['frames'],len(subs),len(items))
