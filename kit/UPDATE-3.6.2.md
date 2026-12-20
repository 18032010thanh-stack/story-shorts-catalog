# Countryballs Studio 3.6.2

- Các vật hay lên hình có mã và chủ sở hữu riêng. Điện thoại, đồng hồ và bảng cầm tay có biến thể nhận ra bằng dáng và chi tiết. Đồ được chuyền tay giữ nguyên mẫu, trạng thái và vị trí trên bản đồ qua lần cắt.
- Cảnh bảng yêu cầu xem hàng đợi, TV tắt và đoàn xe Canada dùng đúng đạo cụ. Số trên hàng đợi đổi sau cụm thoại liên quan. Cắt toàn cảnh, cận vật, mở khung và tối ngắn được đặt theo các điểm trong từng tập.
- Bộ kiểm tra đối chiếu nguyên văn cả 291 câu, vai, hiệu ứng, đạo cụ và ID trước khi ghép. Kiểm tra các khung quanh từ khóa và hai phía điểm cắt trên GitHub Actions công khai.
- Preview giữ đồng hồ và bản phối của bản 14:13, không tạo giọng mới. Tách SRT thành cụm có tối thiểu 0,35 giây và tối đa 24 ký tự mỗi giây. Các từ khóa vẫn dùng mốc ước tính từ SRT cũ.
- Film/reuse_timing.py giữ tệp nguồn có checksum để kiểm lại các cue. Máy dựng cache từng khối hai chương theo điểm thời gian, phiên bản và mã vẽ. Lần đầu của gói mới cần dựng đủ.
- Gói nền 3.6.1 có bản lưu cùng checksum trong kit/runtime của repo. Gói mới có thể đóng lại bằng workflow bảo trì khi artifact hết hạn.

File xuất là PREVIEW. Chờ người dùng duyệt trước khi FINAL.
