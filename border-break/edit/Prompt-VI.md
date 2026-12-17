# Ghép giọng ElevenLabs và phụ đề sau khi duyệt phim

Chọn đúng tệp CSV cho video. Chép khối lệnh bên dưới cho AI có khả năng dựng video, kèm MP4, CSV và các tệp giọng khi đã có. Chỉ cần thu 127 câu cho cả bốn video vì mỗi Short dùng lại mã câu của phim dài. Không cần gửi khóa API cho AI.

| Video | Bảng thoại | Đoạn gốc | Số câu |
|---|---|---|---|
| Border-Break.mp4 | Full.csv | 00:00–08:00 | 127 |
| 01-The-Runaway-Border.mp4 | 01-The-Runaway-Border.csv | 00:00–00:40 | 17 |
| 02-The-Infinite-Queue.mp4 | 02-The-Infinite-Queue.csv | 02:00–02:40 | 11 |
| 03-The-Six-Foot-Train.mp4 | 03-The-Six-Foot-Train.csv | 04:00–04:40 | 11 |

## Prompt dùng trực tiếp

```text
Bạn là biên tập viên hậu kỳ phim hoạt hình Border Break. Hãy làm việc trên một bản sao của MP4 được gửi kèm và đọc tệp CSV tương ứng, định dạng UTF-8. Giữ nguyên khung hình, tốc độ 24 fps, độ phân giải, thời lượng và toàn bộ diễn biến hình ảnh. Chỉ làm những bước tôi chọn trong số ghép giọng, tạo phụ đề rời hoặc xuất bản có chữ.

1. Mỗi dòng CSV là một lượt thoại tiếng Anh. Cột clip_id trùng tên tệp ElevenLabs, ví dụ L001.wav hoặc L001.mp3. Chỉ đọc lời trong cột text. Không đọc tên, mã, thời gian, chỉ dẫn hay dấu câu. Không thêm lời kể, không cho đường biên nói. Nếu tôi chưa gửi giọng thì chỉ chuẩn bị danh sách tệp còn thiếu và đề xuất cách đặt chúng, không tự dùng dịch vụ trả phí.

2. Dùng mốc in_frame đến trước out_frame ở 24 fps, tính từ đầu MP4 hiện tại. Cột in và out là phút:giây.mili giây. Bảng Short đã quy về 00:00, không cộng mốc phim dài. Đặt đầu âm tiết vào in_frame. Cắt khoảng im dư ở hai đầu trước khi canh. Để câu ngắn dứt tự nhiên, giữ im lặng đến lượt sau. Với câu quá dài, chỉ tăng tốc tối đa 8% và giữ cao độ. Nếu vẫn quá dài, ghi lại mã câu và số giây cần thu lại. Không cắt chữ, không chồng tiếng, không làm lệch nhịp cảnh sau. Những khoảng không có dòng CSV là khoảng dành cho hành động, nhạc và hiệu ứng.

3. Dùng một giọng nhất quán cho mỗi nhân vật từ đầu đến cuối và giữa cả bốn video. Đọc delivery theo sắc thái playful = tinh nghịch, dry = tỉnh bơ, curious = tò mò, shocked = bất ngờ. Giữ tiếng tẩy ở giây 5,4–6,5. Giữ khoảng ngừng trước các câu chốt. Ưu tiên giọng rõ, giữ nhạc và tiếng động gốc. Nếu bị lấn giọng thì giảm nền 3–5 dB đúng lúc thoại. Giới hạn đỉnh bản phối ở -1 dBTP.

4. Chỉ khi được yêu cầu làm phụ đề, hãy nghe bản giọng đã ghép để căn từng từ trong cửa sổ thời gian tương ứng. Chia theo cụm nghĩa khoảng 2–5 từ, không quá hai dòng, không hiện trước câu đùa. Dùng tiếng Anh như CSV nếu tôi không yêu cầu dịch. Xuất SRT UTF-8 theo giờ:phút:giây,mili giây. Giữ riêng một bản phim sạch. Chỉ chèn cứng khi tôi yêu cầu. Với chữ chèn cứng, dùng phông tròn đậm, viền đen. Phim ngang căn giữa ở khoảng 85% chiều cao. Short đặt tâm chữ khoảng 72% chiều cao, tránh cột nút bên phải 16% và vùng dưới 21%. Nếu che mắt, miệng hoặc đạo cụ thì chuyển lên khoảng trống phía trên. Có thể dùng cam cho Mỹ, xanh ngọc cho Canada và trắng cho nhân vật khác.

5. Kiểm tra lại không có câu trùng, thiếu, vượt thời lượng hoặc phần chữ sót sang cảnh sau. Cho tôi xem danh sách mã câu cần sửa và xuất theo đúng chế độ tôi đã chọn. Không tự đăng lên nền tảng nào.
```

## Chọn giọng trong ElevenLabs

| Nhân vật | Hướng diễn tiếng Anh |
|---|---|
| USA | Energetic adult voice. Big confidence, quick cracks of panic. Soften on the beach. |
| Canada | Bright and helpful. Sound genuinely pleased even when the solution is absurd. |
| Mexico | Warm, steady and dry. Let the moustache jokes land with a pause. |
| Britain | Precise, measured diction. Treat the queue as a completely serious matter. |
| France | An art critic who is delighted by increasingly ridiculous discoveries. |
| Switzerland | Calm and exact. Lose composure for one line when the clock spins. |
| Japan | A composed station announcer. Leave a beat before each very short answer. |
| Australia | Relaxed, friendly and unhurried. Let the beach scene feel like a real rest. |

Hãy dùng giọng mà bạn có quyền sử dụng. Nếu cần thử trước, chọn L001 đến L006 cho đoạn mở màn. Nhịp miệng là hoạt hình ước lượng. Khi lời mới có trọng âm khác, hãy ưu tiên âm tiết đầu và cuối cùng của khung thoại.
