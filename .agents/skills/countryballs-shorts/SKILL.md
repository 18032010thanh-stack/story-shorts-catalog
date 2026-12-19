---
name: countryballs-shorts
description: Sản xuất, sửa hoặc kiểm tra Countryballs Shorts 9:16 theo mẫu Canada V4, có thoại tiếng Anh, ElevenLabs, phụ đề, SFX, nhạc và GitHub Actions. Dùng cho EP02 và các tập ngắn sau. Video dài tiếp tục dùng Countryballs Studio 3.1.1.
---

# Countryballs Shorts Studio 1.0.1

Bản Canada V4 đã duyệt là mẫu về giọng, phong cách và quy trình sản xuất. Mở [hồ sơ EP01](references/canada.md) khi cần xem mẫu hoặc khôi phục tập. Dùng [quy trình sản xuất](references/production.md) khi làm tập mới.

## Quyền sáng tạo của EP02

Chủ kênh chấm hành động EP01 **8/10**. Có đoạn thiếu nhịp, đoạn thừa và chuyển động chưa tự nhiên. Đây là đánh giá tạm. AI tự chọn hành động, trình tự, thời lượng, khoảng dừng, cách di chuyển, góc máy và cách kết cho từng cảnh của EP02. Không lấy timeline, số cú đánh, tốc độ puck, mốc biến hình, cấu trúc phản công hoặc loop của Canada làm mặc định. Chưa có bộ quy tắc hành động cố định. Đợi phản hồi sau EP02 rồi mới đề xuất bổ sung nếu lỗi lặp lại.

Khi người dùng chỉ yêu cầu đóng gói, thảo luận hoặc review, dừng ở phạm vi đó. Không tự sản xuất tập tiếp theo. Giữ nguyên hệ thống video dài và bản đã duyệt.

## Những gì nên giữ

- Trao đổi tiếng Việt ngắn gọn. Nội dung trên phim dùng tiếng Anh, có thể xen câu địa phương nếu phù hợp. Mỗi tập có câu chuyện riêng. Tầm 25–35 giây là gợi ý, thời lượng theo lời và diễn xuất.
- Viết đủ câu trước, gồm cả lời dẫn khi cần bối cảnh. Tách giọng nữ kể chuyện khỏi các nhân vật. Chọn cách nói theo tình huống, nhất là lúc nhân vật bình thản, phản công hoặc cầu xin. Dùng ElevenLabs cho thoại kể cả tiếng meme nếu được yêu cầu. Tận dụng take đã có, không gọi lại vì thay hình.
- Đo bản thu thật, giữ tốc độ đọc tự nhiên, chia phụ đề theo cụm từ nghe được. Căn nhạc và hiệu ứng quanh giọng. Để khoảng lặng có chủ ý, không kéo dài vật đang bay chỉ để chờ hết câu.
- Quả bóng không miệng, diễn bằng mắt, thân, hai tay tròn khi cần. Nền bản đồ dịu, đường biên rõ, cờ đúng. Xác định vị trí xuất phát từ lãnh thổ. Khi đi xa thể hiện đường đi hợp lý. Đạo cụ đọc được bằng hình dáng, phối màu và ánh sáng nhất quán. Ưu tiên SVG riêng cho thiết kế phức tạp. Tránh lạm dụng quốc kỳ làm nhãn.
- Kiểm tra ý nghĩa cảnh, nhân vật phản ứng, điểm cầm và tiếp xúc, tính liên tục, khả năng đọc trên điện thoại, nhạc có át thoại hay không. Đó là câu hỏi đánh giá kết quả, AI tự quyết định cách diễn.

## Thư viện đạo cụ

Tra [ảnh EP01](assets/art/EP01.png) và [danh mục](assets/art/props.json) trước khi vẽ lại. Trong scene.py dùng `import props`, gọi `props.draw("glasses", x, y, scale=0.7, angle=-4)`. Tên khác gồm helm, stick, puck, maple, syrup, saw, top, cakes và penalty. Mốc tọa độ của SVG là origin trong danh mục. Với khung phạt có thể truyền clock. Tự chọn điểm cầm, góc, cách sử dụng, không nhập timeline từ EP01. Khi thêm mẫu đã duyệt cho tập sau, giữ bản cũ và cập nhật danh mục dùng chung.

## Trong lúc GitHub render

Theo dõi run hiện tại với khoảng kiểm tra hợp lý. Trong thời gian chờ, chủ động chuẩn bị các tập tiếp theo ở phạm vi người dùng cho phép. Nếu đang chọn ý tưởng, phát triển danh sách đề xuất, hook, cú chốt, khán giả và đạo cụ có thể dùng lại. Nếu đã duyệt đề tài và giao sản xuất, có thể chuẩn bị thoại, tài nguyên, kế hoạch âm thanh ở khu vực riêng. Không tự chọn đề tài thay người dùng, không phát sinh phí hoặc xuất bản ngoài phạm vi được giao. Ưu tiên thị trường nói tiếng Anh, Mỹ, Anh, Canada, Úc. Kiểm tra Analytics thực tế trước khi kết luận về RPM.

## Vận hành

Chạy tác vụ nặng, render và kiểm tra media trên GitHub-hosted runner public theo yêu cầu chủ kênh. Chỉ đưa mã, asset được phép công khai và dữ liệu riêng đã mã hóa đúng cách vào repo. Không commit khóa, MP3 rời, thư mục tải về hay file môi trường. Quyền gọi API, push, xuất bản theo yêu cầu hiện tại.

Gửi preview **toàn bộ phim** và ảnh kiểm tra trước. Chờ duyệt đúng bản rồi mới xuất FINAL. Giữ nguyên chuyển động, subtitle và stream âm thanh đã duyệt khi nâng độ phân giải. Không đăng YouTube nếu chưa được yêu cầu. Gom sửa lỗi, hạn chế polling và báo cáo dài. Phân biệt kiểm tra bằng máy với xem, nghe trực tiếp.
