# Countryballs Studio 3.6.1

Bản bảo trì dành cho camera, đạo cụ và bàn giao preview. Giữ quy trình dựng 1080p và góc máy theo ID của [3.6.0](UPDATE-3.6.0.md).

- Giữ các đạo cụ đã sửa trong EP02–EP04 theo từ khóa và qua lần cắt. Loại bỏ răng khóa từng hiện trên bản đồ ở cảnh Ba Lan trước khi câu kết bắt đầu.
- Kiểm thử hồi quy thứ tự lộ đạo cụ, trạng thái lọ mở, biển được nhấc, các lớp của cảnh vẽ ghế và thời điểm lộ khóa. Một lượt dựng thử khung hình 480p dùng đồng hồ giả để bắt lỗi code trước khi dựng cả tập. Chạy trên GitHub Actions với đúng gói thư viện, không tạo giọng hay MP4 trong bài thử này.
- Film/serve-preview.cjs hỗ trợ trả từng đoạn MP4 để trình duyệt tua. Mặc định chỉ mở trên localhost. Với Cloud, dùng cổng preview riêng có xác thực.
- Hướng dẫn kiểm tra theo đúng run ID và dừng đọc log khi đủ thông tin nằm trong [quy trình sản xuất](QUY-TRINH-MAP-PANIC.md).

Mốc từ khóa của phim thật được ước lượng từ WAV và cùng nguồn với phụ đề. Bài thử code xác nhận thứ tự và việc nối trạng thái. Nó không đo chính xác âm tiết hoặc thay cho lượt duyệt preview.
