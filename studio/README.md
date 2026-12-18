# Dark Cartoon Studio · quầy cầm đồ

Bắt đầu từ kịch bản và giọng đọc tiếng Anh. Chốt nhịp theo lời thu rồi thay các cảnh trong [episode.json](episode.json). Mỗi cảnh có một câu phụ đề tiếng Anh. `frames` là độ dài cảnh ở 30 fps. `hits`, `switchAt` và `reactAt` tính từ 0 tại đầu mỗi cảnh. Tập 60 giây cần đúng 1.800 khung. Mẫu mặc định là bài thử 360 khung.

## Tìm trước khi vẽ

1. Xem [library.ts](library.ts). Dùng nguyên mã tài nguyên hợp lệ. `broker`, `clerk`, `collector` dùng chung chuyển động tay và mặt. `shadow`, `memory`, `time`, `empty` dùng chung vỏ lọ. Góc máy gồm `counter`, `portrait`, `jar`.
2. Tìm tên trong inventory.json. Nhóm presets dùng trực tiếp được. Nhóm source_exports liệt kê đường dẫn và tên export của engine gốc. Kiểm tra chữ ký, tỉ lệ và điểm gắn trước khi nối vào cảnh. Có thể chạy lệnh tìm từ thư mục code đã giải nén như ví dụ dưới.
3. Khi khác màu hoặc trang phục, thêm biến thể ở modifiers. `midnight` kế thừa broker, `ember` kế thừa memory. Mã thiếu sẽ dừng kiểm tra với đúng tên. Nếu cần hình mới, mở rộng bộ phận gần nhất trong actors, objects hoặc room. Dùng lại khớp tay, điểm cầm và các mốc âm thanh.
4. Chỉ tạo bộ phận độc lập khi không có nền phù hợp. Thêm vào danh mục, kiểm tra chuyển động và chỉ duyệt hình mới hoặc điểm bị cảnh báo.

## Chạy từ gốc kho

Dùng Node 22, Python 3, unzip, FFmpeg và FFprobe. Bản gốc nằm trong catalog-source.zip. Không cần sửa ZIP.

```bash
bash studio/run.sh check
cd studio/build/story-shorts-studio/code
python3 ../../../inventory.py clock
```

Chế độ check tự kiểm tra kiểu dữ liệu, mốc cảnh, mã tài nguyên, giới hạn camera, tay, âm thanh và lệnh vẽ. Xuất thư viện tóm tắt, chỉ mục và SRT trong thư mục out. Có thể gắn tệp voice.wav đã căn thời gian tại thư mục studio trên máy dựng. Tệp này được bỏ qua khi commit. Nếu cần giọng trên GitHub phải cấp riêng track cho runner. Không đặt bản thu riêng tư vào kho công khai.

## Render tiết kiệm

Nhánh studio/pawn-lighting-v1 tự chạy kiểm tra nhẹ khi mã studio đổi. Để dựng video, cập nhật revision và mode trong [request.json](request.json) ở commit cuối. Chọn preview cho 540 × 960 hoặc hd cho 1080 × 1920. Một commit yêu cầu cho một lần dựng. Workflow giữ tệp 14 ngày. Đọc kết quả ở cuối lượt, tối đa một lần mỗi 3 phút khi theo dõi video. Ảnh mới chỉ dựng trên Cloud khi cần, theo dõi mỗi phút. Bản đầu trong thư mục pawn là mẫu lưu trữ, dùng studio cho tập mới.

FFmpeg giải mã video để kiểm tra lỗi codec, thời lượng, số khung, đồng bộ đầu cuối, đen hình, đứng hình, mất tiếng, âm lượng và đỉnh âm. Dữ liệu thất bại nằm trong diagnostics. Nếu chủ đích nghệ thuật có cảnh tối, tĩnh hoặc im lặng dài, kiểm tra đúng mốc báo lỗi. Rà lại diễn xuất, khớp tay và sức thuyết phục của câu chuyện bằng mắt trước khi phát hành. Kiểm tra tọa độ chỉ bao phủ các điểm chính, chưa kiểm tra mọi va chạm hoặc che khuất.
