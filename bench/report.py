"""Write a readable production report after compare.py has verified a pair."""
import json
from pathlib import Path
root=Path(__file__).parent
d=json.loads((root/'measurement.json').read_text())
a,b=d['first'],d['second']
p=d['savings_pct']
def duration(n):return f'{n//60}:{n%60:02}'
rows=['# Countryballs Studio 3.4.0 • Kết quả hai lượt preview EP01','',
f'[Lượt đầu]({a["url"]}) · [Lượt sửa]({b["url"]}) · [Cách đo](README.md) · [Dữ liệu](measurement.json) · [Phiếu rà](director.csv) · [Thư viện đạo cụ và diễn xuất](CATALOG.md)','',
'Đổi duy nhất áo sọc của Pháp ở 04:49,33 thuộc chương 8, câu 95. Giảm cỡ 10% và xoay thêm −8°. Hai lượt cùng mã hình, âm thanh, phụ đề và máy GitHub-hosted Ubuntu 24.04. Thời gian theo phút và giây. Số âm ở cột giảm có nghĩa là mất thêm thời gian.','',
'| Chỉ số | Dựng đủ | Sửa áo | Giảm |','|---|---:|---:|---:|']
for k,label in [('elapsed','Chờ từ khi tạo run đến khi xong'),('job_seconds','Tổng thời gian máy của 13 job'),('chapter_jobs','Tổng thời gian máy cho 11 job chương')]:
    rows.append(f'| {label} | {duration(a[k])} | {duration(b[k])} | {p[k]:.1f}% |')
n,m=len(a['rendered']),len(b['rendered'])
rows+= [f'| Chương phải dựng | {n} | {m} | {(1-m/n)*100:.1f}% |','',
'## Kiểm tra đầu ra','',
'Đã giải mã cả hai MP4 960 × 540, 30 fps. Mỗi bản dài 428,5 giây, 12.855 khung hình, 139 câu và 451 đoạn chữ. Đã so sánh mã SHA-256 của luồng âm thanh, score, phụ đề và 11 phần hình. Chỉ chương 8 có mã hình khác.','',
'| Công việc | Giây lượt 1 | Giây lượt 2 | Trạng thái lượt 2 |','|---|---:|---:|---|']
for j in ['smoke']+[f'film ({i})' for i in range(11)]+['preview']:
    name={'smoke':'Thử hình','preview':'Ghép và kiểm tra'}.get(j)
    status='Chạy lại'
    if not name:
        index=int(j[6:-1])
        name=f'Chương {index+1}'
        status='Dựng' if index in b['rendered'] else 'Dùng lại'
    rows.append(f"| {name} | {a['per_job'][j]} | {b['per_job'][j]} | {status} |")
rows+=['','## Ý nghĩa','',
'Các chương chạy song song. Thời gian chờ phụ thuộc vào chương lâu nhất, hàng đợi và các bước tuần tự. Mỗi lần vẫn phải khởi tạo máy, tải đầu vào, thử hình và ghép, kiểm tra toàn phim. Không suy ra chi phí tài chính từ giây máy.','',
'Trong lần tối ưu kế tiếp, nên thử kiểm tra riêng chương thay đổi và hai mép nối khi sửa cục bộ. Duyệt toàn bộ trước FINAL. Nên đo ít nhất ba cặp khi cần lập lịch sản xuất.','',
'## Ghi chú biên tập','',
'Sau khi gộp các câu qua ranh giới chương, còn 28 gợi ý xem lại tư thế, hai gợi ý kiểm tra phản ứng của Hàn Quốc (03:25,80) và Đức (04:50,80), một lần dùng lại bánh kẹp (00:35,23). Không có chuỗi ba bố cục trùng nhau theo ngưỡng hiện tại. Các cảnh báo dựa trên dữ liệu dàn cảnh, cần đối chiếu bằng mắt. Không thay đổi bản FINAL EP01.']
(root/'RESULTS.md').write_text('\n'.join(rows)+'\n')
