# Map Panic Club · Duyệt EP02 đến EP04

**Mốc 2 trong [quy trình A–Z](../production/README.md)** · Đã dựng thử trọn ba kịch bản. Chờ chốt nội dung và phạm vi thu giọng chính thức. Chưa xuất FINAL hoặc đăng kênh.

Chọn tên tập để xem kịch bản, mốc từng câu, bảng hình và đề xuất diễn xuất. Đăng nhập GitHub khi tải ZIP. Mở thư mục `review/` để xem MP4 có chữ, SRT tiếng Anh và bản thoại. Thư mục `checks/` chứa kết quả kiểm tra. GitHub lưu các ZIP 60 ngày kể từ lúc tạo.

| Tập | Tải bản thử | Độ dài | Câu thoại | Cụm chữ | LUFS | Đỉnh dBTP |
|---|---|---:|---:|---:|---:|---:|
| [EP02 · The World Got One Remote](EP02/README.md) | [ZIP 94 MB](https://github.com/18032010thanh-stack/story-shorts-catalog/actions/runs/50639244220/artifacts/17371731364) | 05:56 | 103 | 321 | -16.02 | -1.35 |
| [EP03 · Every Country Swapped Weather](EP03/README.md) | [ZIP 101 MB](https://github.com/18032010thanh-stack/story-shorts-catalog/actions/runs/50641043656/artifacts/17371764878) | 05:31 | 96 | 316 | -16.10 | -1.44 |
| [EP04 · The Border Is Wet Paint](EP04/README.md) | [ZIP 77 MB](https://github.com/18032010thanh-stack/story-shorts-catalog/actions/runs/50640219970/artifacts/17372007178) | 04:40 | 92 | 268 | -16.05 | -1.46 |

## Các cảnh nên xem trước

- **EP02** · [00:07](EP02/part0.jpg) Canada nhìn xuống sau khi Nhật tắt tiếng Mỹ. [01:34](EP02/part1.jpg) Hồ sơ của Đức quay lại. [04:11](EP02/part2.jpg) Cảnh báo đứng yên của Đức trùng với lúc bấm tạm dừng. Giữ nét đứng hình và kiểm tra phản ứng lúc Đức gọi Ba Lan ở 04:21. [05:52](EP02/part3.jpg) Con cá và viên pin.
- **EP03** · [00:19](EP03/part0.jpg) Mexico lật mũ xúc tuyết. [01:50](EP03/part1.jpg) Ba Lan mang sương mù trên người. [03:31](EP03/part2.jpg) Mũ thành cúp. [05:13](EP03/part3.jpg) Canada thú nhận về người bạn. Chừa khoảng lặng cho câu trả lời.
- **EP04** · [00:00](EP04/part0.jpg) Đường sơn đi theo Pháp. [02:15](EP04/part2.jpg) Giọt nước làm lộ mặt bàn. [03:25](EP04/part3.jpg) Câu chuyện chiếc ghế. [04:36](EP04/part3.jpg) Ba Lan kéo khóa địa cầu.

Các liên kết thời gian mở bảng hình lấy mẫu từng câu. Để nghe thoại và xem chuyển động liên tục, dùng mốc tương ứng trong MP4.

## Giới hạn của lượt thử

- Countryballs Studio 3.5.0, 960 × 540, 30 hình/giây. [Quy trình GitHub Actions](../.github/workflows/series.yml) kiểm mã và câu chuyện trước khi dựng, thử ba khung mỗi câu, sau đó ghép và giải mã toàn bộ MP4. Bản dựng thử dùng nhạc và hiệu ứng tạo bằng [mã của dự án](scoreboard.py).
- Đã kiểm số khung, đầu và cuối hai luồng, thứ tự câu, phạm vi và độ chồng thời gian phụ đề. Đã xem bảng hình và nghe mẫu ở đầu phim, chương 4, chương 7 và 6 giây cuối mỗi tập. Vẫn cần xem liền mạch để đánh giá nhịp diễn và thời điểm gây cười.
- [Kokoro](https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0) đọc thử để ước lượng thời gian. Không dùng giọng này cho FINAL. Thời điểm đổi cụm chữ được ước lượng trong mỗi câu. Khi thu chính thức cần căn lại chữ, chuyển động và nhạc theo lời thực.
- [Dàn giọng và dự toán](VOICES.md) · [Số ký tự theo chương](recording-plan.csv). Chưa dùng credit ElevenLabs. Xác minh model, đơn giá và ngân sách trước khi thu EP02. Duyệt riêng preview có giọng chính thức trước khi xuất FINAL từng tập.
