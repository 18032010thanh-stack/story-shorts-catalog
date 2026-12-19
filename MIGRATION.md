# Dùng bản cập nhật mà vẫn phục hồi được phim cũ

Giữ nguyên gói gốc, giải nén bản mở rộng bên cạnh. Quy trình check đối chiếu SHA-256 và tái tạo các bảng thoại cũ. Khi sửa nội dung, kiểm tra gói sạch trước rồi làm việc trên bản sao. Chỉnh sửa sau đóng gói khiến mã kiểm tra thay đổi.

## Tập USA

- Thư mục Huong-dan/Cinematic là dự án mẫu. Mỗi hàng ngoài tiêu đề trong shots.txt ứng với một chuỗi trong lines.json. Dấu | chia cụm phụ đề. Mốc trong times.json tính bằng mili giây. Ví dụ 8-0.32 có nghĩa là lấy mục thứ tám và lùi 0,32 giây.
- Đặt audio đã được phép sử dụng ở gốc công việc trên GitHub Actions. Mẫu kiểm tra khóa đúng hàm băm AAC của dự án này.
- Bản điều khiển chính là direction.json trong thư mục studio. Các mốc ghi theo giây tuyệt đối từ đầu tiếng gốc. Tránh cộng dồn sai số sau từng cú cắt.
- Với tác phẩm khác, thay dữ liệu lời, cảnh, nhận dạng và hướng dẫn. Đặt tên dự án khác USA-Day-Off trong project.json để bỏ các phân đoạn viết riêng. Sửa thông tin kiểm thử tương ứng với nguồn mới trước khi dùng trình ghép của ví dụ USA. Đừng tái sử dụng các mốc đổi biên giới của tập này cho tập khác.
- Khi thay câu thoại, sửa cả văn bản và thời gian. Kiểm tra lại mốc cuối và các nhịp cắt phản ứng. Nếu bỏ words.json, hệ thống đánh dấu các điểm chia suy ra từ độ dài cụm.
- Mã cũ của các tập lưu trữ vẫn có thể được phục hồi từ Luu-tru. Phần mở rộng dùng tài nguyên chung và không ghi vào lịch sử các tập.
