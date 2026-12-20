# Bàn giao kỹ thuật cho người dựng và Codex

## Tạo dự án tiền kỳ

Dùng Countryballs Studio 3.5.0 cho phim dài. Bộ quy trình này tách riêng khỏi engine. [Tải gói Studio 3.5.0](https://github.com/18032010thanh-stack/story-shorts-catalog/actions/runs/50634967587/artifacts/17369677377) nếu cần dựng. Nếu artifact hết hạn, dùng mã nguồn ở [nhánh thư viện](https://github.com/18032010thanh-stack/story-shorts-catalog/tree/library/studio-3.5.0) và workflow đóng gói library350 để tái tạo. Bảo quản bản ZIP gốc.

Để lập hồ sơ mà chưa cần render, dùng bộ mẫu đã giải nén và Python 3.11 trở lên. Chạy từ thư mục chứa README.md. Mẫu sáu câu tạo thư mục Demo độc lập. Chỉ dùng lệnh thứ hai sau khi có tệp Script.md của tập thật.

```bash
python start.py example/Script.md Demo
python start.py Script.md EP02
```

Khi làm việc trực tiếp trong kho nguồn, chạy từ thư mục production. Công cụ chỉ đọc văn bản và tạo tệp tiền kỳ. Không gọi mạng, không tạo giọng, không render. Tên vai phải khớp hồ sơ đang hỗ trợ và lời mỗi vai nằm trên một dòng. Đặt tiêu đề chương bằng hai dấu thăng. Nếu có vai mới, chuẩn bị hình, tọa độ, màu chữ, diễn xuất và giọng của vai đó trước.

Trong thư mục mới có dữ liệu chương, mã câu, hồ sơ vai, lời thoại, bảng đạo diễn theo từng câu, danh mục đạo cụ, kế hoạch giọng, tệp cấu hình chương và các mẫu theo dõi. Các tệp kế hoạch chưa phải bản thu. Không sửa chồng dự án cũ. Sau khi chốt mã câu, giữ một bảng đối chiếu nếu thay thứ tự.

## Bước còn phải làm trước khi dựng tập khác

Công cụ 3.5.0 tạo khung dự án mới. Trình dựng NightDesk, bộ kiểm tra, mẫu quick350 và workflow FINAL cũ còn gắn với EP01. Không chỉ đổi tên tập rồi chạy. Người dựng chịu trách nhiệm chuyển các mục sau khi kịch bản mới được chọn.

| Thành phần | Cách chuyển và tiêu chí đạt |
|---|---|
| Kịch bản và giọng | Lấy số chương, vai và câu từ project.json, cast.json và lines.json. Thay kiểm tra cố định 11 chương, 139 câu, 13 vai bằng số thật. Giữ kiểm tra đúng vai, đúng chữ và thời gian tăng dần. |
| Hình | Nối mã câu với direction.csv, biểu cảm, hướng nhìn, hai tay, góc máy và mã vật. Thay các ánh xạ BY_LINE, số dòng, tag, từ khóa, Texas, PACIFIC và câu kết của EP01 bằng sự kiện tập mới. Thử đầu, giữa, cuối mỗi đạo cụ mới. |
| Bản đồ | Lưu trạng thái ban đầu, thời điểm thay đổi, người sở hữu và trạng thái sau mỗi lần cắt. Xóa các sự kiện đổi lãnh thổ mặc định nếu không thuộc tập này. |
| Âm thanh và chữ | Nối alignment và voice_segments thật vào timeline. Đổi mốc giữ nhịp, cue nhạc và hiệu ứng. Dùng cùng dữ liệu thời gian cho chữ trên hình và SRT. Đổi tên tệp, khóa nguồn và đường dẫn thư mục theo tập. |
| GitHub Actions | Tách nhánh, cache, ma trận chương, đường dẫn, tên artifact và mã run theo tập. Không dùng run ID của EP01. Chỉ chạy nặng trên máy GitHub-hosted của kho công khai. Khóa dịch vụ chỉ lấy từ Secrets trong công việc được phép. |
| Xác nhận chuyển tập | Tạo bản thử với thoại tạm tại hai chương có số câu khác EP01. Kiểm tra vật, chữ, bản đồ, âm thanh, mép nối, xuất đoạn và ghép thử. Chỉ chuyển sang thu thật khi thử đạt. |
| FINAL | Chuẩn bị workflow riêng của tập mới, nhận đúng commit và đầu vào đã duyệt. Không cho push thông thường tự xuất FINAL. Không có bước đăng kênh hoặc phát hành. |

## Xử lý khi gặp lỗi

- Nếu thiếu nguồn hoặc mix không còn khớp, tạo lại từ nguồn đúng. Không bỏ qua xác minh hoặc lấy bản gần nhất chỉ vì tên giống.
- Khi sửa một câu, giữ bản gốc và tệp thay thế, kiểm tra đúng voice ID, lời và mốc. Không đưa mã khóa, nội dung nhạy cảm hay số liệu kênh chưa công khai vào GitHub công khai.
- Khi thất bại do hạ tầng, chạy lại job lỗi. Khi lỗi do mã, sửa đúng nguồn và thử cảnh gây lỗi trước. Sau cùng đối chiếu các chương dùng lại và giải mã toàn bộ bản ghép.
- Các ví dụ hiệu suất 50–61 giây thuộc hai chương EP01 dài khoảng 34–35 giây với mix sẵn. Dùng để tham khảo khi lập lịch. Chi phí và thời gian EP02 phải đo lại.

## Lệnh giao việc có thể dùng lại

> Bắt đầu [mã tập] của Map Panic Club theo quy trình A–Z trong production/README.md. Chủ đề hoặc kịch bản là [đề bài]. Dùng Countryballs Studio cho phim dài, A2/B3/C3. Đưa các lựa chọn sáng tạo cho tôi duyệt, kiểm tra khả năng dựng tập mới trước khi thu, trình dự toán và dùng đúng phạm vi đã duyệt. Render và xử lý nặng trên GitHub Actions công khai. Khi chờ, làm tiếp các phần đã duyệt. Luôn gửi preview toàn tập và chờ tôi duyệt riêng trước FINAL. Không tự đăng hoặc làm Shorts.
