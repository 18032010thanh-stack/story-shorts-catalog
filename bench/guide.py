from catalog import MODELS,inventory,COUNTRIES
from cast340 import CAST
from pathlib import Path
from collections import defaultdict
models=defaultdict(list)
for model,(dept,variants) in MODELS.items():
    models[dept].append((model,sorted(set(variants.values()))))
titles=dict(tech='Công nghệ',country='Dấu hiệu quốc gia',daily='Đời sống',economy='Kinh tế',jobs='Nghề nghiệp',military='Quân sự')
rows=['# Danh mục sản xuất 3.4.0','',
'Chọn đạo cụ theo chức năng của câu thoại. Ví dụ, chiếc điện thoại báo cuộc gọi và máy quét mã biến nhầm lẫn thành trò đùa. Cắt bỏ vật nếu nó làm người xem bỏ lỡ câu chốt.','',
'## 26 loại đạo cụ và 60 mã biến thể','',
'Ghép tên và biến thể bằng dấu gạch chéo, ví dụ `phone/USA`. Viết đúng chữ hoa và chữ thường. Nhiều biến thể dùng chung hình cơ sở với nhãn hoặc chuyển động riêng.','',
'| Nhóm | Tên | Biến thể |','|---|---|---|']
for dept,items in sorted(models.items()):
    for model,variants in items:rows.append(f'| {titles[dept]} | `{model}` | '+', '.join(f'`{v}`' for v in variants)+' |')
rows+=['','Có thể lọc theo quốc gia đã gán nhãn. Các vật còn lại dùng chung giữa nhiều vai.','']
for country in sorted({c for cs in COUNTRIES.values() for c in cs}):
    rows.append('- **'+country+'** · '+', '.join(inventory(country=country)))
rows+=['','## 13 vai của EP01','',
'Đây là lựa chọn diễn xuất cho các vai hư cấu của phim. Nhịp nhấn có thể thay đổi theo dấu câu, tiếng thì thầm và sự kiện. Độ trễ thực tế được rút ngắn đối với câu ngắn.','',
'| Vai | Mã | Nét mặt | Nhấn | Nghe | Trễ (giây) |','|---|---|---|---|---|---:|']
for code,(role,face,lead,listen,delay) in CAST.items():
    rows.append(f'| {role} | {code} | {face} | {lead} | {listen} | {delay:.2f} |')
rows+=['','## Từ kịch bản đến dự án','',
'Giải nén ZIP, giữ thư mục ẩn .agents và chạy lệnh sau ở thư mục gốc của bản giải nén.','',
'```sh','python NightDesk/new_episode.py Script.md EP02','```','',
'Kịch bản dùng tiêu đề chương bắt đầu bằng `## ` và từng dòng dạng `Canada: [quietly] Where is it?`. Xem [hướng dẫn](../kit/UPDATE-3.4.0.txt). Công cụ dừng nếu thư mục đã tồn tại hoặc vai chưa có hồ sơ. Giọng, bố cục và các sự kiện lãnh thổ phải được duyệt riêng.']
Path('bench/CATALOG.md').write_text('\n'.join(rows)+'\n')
