# Countryballs Studio 3.6.0

Các công cụ dựng cũ của 3.5.0 tiếp tục nằm trong NightDesk. Thư mục Film thêm camera theo ID và trình kiểm tra xuất preview dùng chung. Không cần sửa mã để chọn góc cho từng câu.

## Chọn góc trong direction.csv

Điền cột camera theo ID dạng C01L001. Cột trống giữ cách dựng mặc định. Các bảng dùng “Mã câu” và “Góc máy” vẫn đọc được. Trình dựng báo thiếu ID, ID trùng, tên góc lạ và lựa chọn cần hai vai khi cảnh chỉ có một vai.

| Giá trị | Cách dùng |
|---|---|
| establish | Toàn cảnh để giới thiệu nơi chốn hoặc cho cú đùa có khoảng thở. |
| medium, close | Trung cảnh giữ thoại hoặc cận khi cần thấy phản ứng. |
| two, reaction | Khung hai vai hoặc cắt sang người đang nghe. |
| insert | Cận đạo cụ để khán giả thấy bằng chứng trước câu chốt. |

Thêm một chuyển động sau dấu cộng. Ví dụ establish+pull hoặc medium+whip. Dùng push để tiến nhẹ, pull để mở rộng, follow để lia trong khung hai vai, whip để lia nhanh, shock để nhấn cú va chạm và dip để tối ngắn qua điểm cắt. Dùng cắt thẳng khi đổi địa điểm bình thường. Dùng chuyển động thưa, giữ vật và nhân vật cùng tọa độ trong một cú máy.

## Xuất bản thử 1080p

- Dựng gốc ở 1920×1080 với STUDIO_WIDTH=1920. Trong luồng Map Panic Club, chọn dòng đầu kokoro-preview-1080 trong series/start. Mặc định kokoro-preview vẫn dựng 960×540.
- Dùng Film/export_preview.py chung cho nguồn MP4 đã ghép, bộ lọc phụ đề, số khung dự kiến và tùy chọn âm thanh. Công cụ kiểm tra độ phân giải nguồn, 30 FPS, số khung, độ dài luồng hình và tiếng rồi giải mã đầu ra. Nó không đổi kích thước.
- Demo Film/demo gồm direction.csv và bản thoại mẫu 31 câu, dài đúng 180 giây. GitHub Actions dựng và đóng phụ đề từ nội dung này mà không tạo giọng.
- Bản 1080p ở bước này là PREVIEW. Chờ duyệt trước FINAL. Không đăng lên kênh từ workflow.
