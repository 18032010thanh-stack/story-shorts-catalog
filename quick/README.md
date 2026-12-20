# Countryballs Studio 3.5.0 · Thử từng chương

[Gói thư viện](https://github.com/18032010thanh-stack/story-shorts-catalog/actions/runs/50634967587/artifacts/17369677377) · [Hướng dẫn](../kit/UPDATE-3.5.0.txt) · [Quy tắc](../kit/QUY-TAC.md) · [Số liệu](timing.json) · [Gợi ý diễn xuất EP01](EP01-motion.csv)

## Kết quả GitHub Actions công khai

| Chỉ số | Chương 8 | Chương 6 |
|---|---:|---:|
| Thay đổi | Áo sọc Pháp, câu 95 | Kiện hàng, câu 72 |
| Từ lúc tạo run đến khi ZIP sẵn sàng | 60,7 giây | 50,4 giây |
| Từ lúc tạo run đến khi job hoàn tất | 62 giây | 52 giây |
| Số giây máy | 59 | 49 |
| Thời lượng MP4 | 35,43 giây | 33,70 giây |
| Khung hình | 1.063 | 1.011 |
| Cụm phụ đề | 37 | 38 |
| Khung thử trong chương | 24 | 22 |
| Khung thử tại hai điểm ghép | 4 | 4 |
| Gợi ý chuyển động | 6 | 3 |

- [Tải chương 8](https://github.com/18032010thanh-stack/story-shorts-catalog/actions/runs/50635198936/artifacts/17369662321) · [Nhật ký](https://github.com/18032010thanh-stack/story-shorts-catalog/actions/runs/50635198936)
- [Tải chương 6](https://github.com/18032010thanh-stack/story-shorts-catalog/actions/runs/50635218886/artifacts/17369707783) · [Nhật ký](https://github.com/18032010thanh-stack/story-shorts-catalog/actions/runs/50635218886)

Mỗi lượt chạy một job trên máy GitHub-hosted, gồm tải thư viện và mix, xác minh nguồn, cài môi trường, thử hình, dựng chương, cắt âm thanh, ghép, giải mã để kiểm tra và tải kết quả lên GitHub. Hai lượt có thời gian chạy chồng nhau trên hai máy. Thời gian chờ lấy từ createdAt đến dòng successfully finalized của artifact. Không tính thời gian tạo giọng, đóng gói thư viện và phối ban đầu.

Trung bình hai lượt là 55,6 giây. Trong [phép đo 3.4.0](../bench/RESULTS.md), chỉnh cùng áo sọc rồi xuất cả tập mất 200 giây đến khi job hoàn tất. Chỉ lấy chương 8 mất 62 giây theo cùng cách tính, giảm 69% thời gian chờ. Đây là hai phạm vi xuất khác nhau. Chưa đo mức tăng tốc khi xuất cả tập 3.5.0. Hai mẫu chưa đại diện cho chương dài hơn, tải hệ thống và các lần sửa thoại.

## Đối chiếu

Cả hai MP4 đều 960 × 540, 30 fps, âm thanh 48 kHz stereo. Đã kiểm tra thời lượng từng luồng trong ngưỡng 2 ms, số khung, danh sách phụ đề hiện trên hình và mốc SRT theo đồng hồ riêng của chương. Các ảnh cuts.jpg lấy mẫu hai bên điểm vào và ra. Cả hai lượt dùng cùng mã SHA-256 của bản phối nguồn. Khi xuất đoạn, âm thanh được cắt theo số mẫu và mã hóa lại AAC.

Bài thử kho giọng đọc lại đủ 139 câu từ cache. Sau khi cố ý bỏ một tệp cache của câu 95, hệ thống đọc lại 138 câu và khôi phục đúng một câu từ bản thu cũ. Đây là thử mất cache. Chưa thu lại lời mới hoặc gọi ElevenLabs. Các gợi ý của cả tập được tính từ dữ liệu dàn cảnh preview 3.4.0. Kiểm tra nhân vật có trong hình và khoảng dừng hài trước khi áp dụng. Bản FINAL cũ giữ nguyên.

## Lặp lại phép thử

Dùng python quick/workflow.py với mã lần đóng gói mới còn hiệu lực để tạo lại workflow trong nhánh thử. Mỗi push thử thay đúng một tệp quick/chapters/N.json, N tính từ 0. Tải và giải nén từng ZIP vào thư mục ../pID với ID là mã lần chạy. Dùng python quick/results.py ID1 ID2 để thu số liệu. Bản ZIP cho dự án riêng có workflow chọn chương trực tiếp, xem hướng dẫn ở đầu trang.
