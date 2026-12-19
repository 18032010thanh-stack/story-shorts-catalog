"""Convert director cues into a short, human-readable edit list for each pass."""
from pathlib import Path
import sys,csv,json
from collections import Counter
rules={
'repeated_camera':'Xem lại góc máy ở câu thứ ba liên tiếp cùng bố cục',
'static_pose':'Xác định khoảng dừng có chủ ý hay cần thêm chuyển động',
'missing_reaction':'Kiểm tra phản ứng và hướng nhìn của vai nghe',
'same_prop':'Đổi trạng thái vật nếu câu thoại chưa tạo thêm ý mới'}
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'kit'))
from director340 import review
boards=Path(sys.argv[1])
count=len(json.loads((boards/'report.json').read_text())['chapters'])
issues=review([row for i in range(count) for row in json.loads((boards/f'track{i}.json').read_text())])
print(Counter(item['rule'] for item in issues))
with Path(sys.argv[2]).open('w',encoding='utf-8-sig',newline='') as f:
    writer=csv.writer(f)
    writer.writerow(['Đầu câu','Câu','Cảnh báo','Vai hoặc vật','Gợi ý'])
    for item in issues:
        t=item['seconds']
        writer.writerow([f'{int(t//60):02}:{t%60:05.2f}',item['line'],item['rule'],item['subject'],rules[item['rule']]])
