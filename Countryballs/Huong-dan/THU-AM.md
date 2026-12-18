# Chọn giọng và sắp tệp

1. Tạo bản sao của `Giong-nhan-vat.csv` bên ngoài thư mục dự án. Điền tên hoặc ID giọng bạn có quyền dùng. Bảng chứa 16 vai có lời trong 9 phim. Không điền khóa API. Cột `lines` là tổng số lượt, không phải chi phí.
2. Chọn `Phim/<tập>/Thu-am.csv`. Các câu đã gom theo vai. Chỉ gửi phần `text` để đọc. Cột `max_seconds` là thời lượng tối đa dự kiến. Chọn một câu ngắn, một câu dài và một câu chốt để nghe thử trước khi thu hàng loạt.
3. Lưu giọng theo tên cột `filename`, chẳng hạn `Giong/toast-economy/L001.wav`. MP3 cũng được. Không dùng cả hai định dạng cho một mã. Tách thư mục từng tập để tránh trùng mã.
4. Dùng `Full.csv` để ghép theo dòng thời gian. Không lấy thứ tự trong `Thu-am.csv` làm thứ tự phát. Trong bản phim sạch, nhạc và hiệu ứng đã được phối với nhau. Không có giọng thu sẵn hoặc các lớp nhạc và hiệu ứng riêng đã xuất.
5. Ghép bằng prompt ở gốc. Nếu cần kiểm tra phiên bản, xem lệnh trong `00-BAT-DAU.md`. Tập cá mập dùng bản sửa v2. Tập Border Break có phần mở đầu 10 giây riêng trong mã timeline.

Gợi ý diễn xuất ban đầu cho những vai chính

| Vai | Nhịp và chất giọng |
|---|---|
| USA | Sáng, nhanh, tự tin, chậm lại một nhịp khi nhận ra sai lầm |
| Canada | Ấm và điềm tĩnh, chốt câu hài nhẹ |
| China | Rõ số liệu, lý trí, đôi khi trêu khẽ |
| Russia | Trầm, bình thản, để khoảng ngừng nhỏ trước câu chốt |
| Britain | Châm biếm kín đáo, phát âm gọn |
| Germany | Dứt khoát, chia ý kỹ thuật thành nhịp rõ |
| Japan | Nhẹ, tập trung, nói rõ thuật ngữ |
| Italy | Sinh động, thay đổi nhịp theo phản ứng |

Đây là gợi ý diễn xuất, có thể thay đổi tự do. Dùng giọng nguyên bản có quyền sử dụng.
