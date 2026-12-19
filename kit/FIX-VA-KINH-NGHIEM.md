# Sổ xử lý lỗi và kinh nghiệm dựng phim · 3.2.1

## Xác định bước cần chạy lại

| Dấu hiệu | Cách xử lý | Cách xác nhận |
|---|---|---|
| Actions báo lỗi ngay, không có job | Đặt runner.environment trong bước run hoặc env của bước. Ngữ cảnh runner chưa có ở cấp job. | Workflow hiển thị mix và các bước cài đặt. |
| Whisper báo metadata_errors khi mở M4A | Dùng FFmpeg giải mã thành PCM float32 mono 16 kHz. Truyền mảng NumPy cho Whisper như trong preview.yml. | Có speech.json. Dùng [listen] để bỏ qua dựng hình. |
| Sai vai hoặc lệch lời | So bản thoại với character_start_index và character_end_index trong alignment. Kiểm tra voice_id ổn định bằng validate_v4.py. Sửa riêng cảnh sai. | Mỗi đoạn ứng với đúng một dòng. Nghe chuyển vai đầu và cuối cảnh. |
| Phụ đề hiện [whispers] | Giữ thẻ trong lời gửi v4. Che bằng khoảng trắng cùng độ dài trước khi tính vị trí từ. Tách lời hiển thị sau đó. | SRT không có thẻ và chữ tiếp theo vẫn theo giọng. |
| Lời quá nhỏ hoặc nhạc che chữ | Kiểm tra tệp trống, mức tiếng từng cảnh và đường giảm nhạc theo giọng trong desk_audio.py. | Nghe trên loa điện thoại, nhất là câu thì thầm cuối. |
| Mất nhân vật trong khung đầu | Khôi phục canvas của cảnh trong finally sau khi tạo ô bản đồ trong world.py. | So từng điểm ảnh khi vẽ lần đầu và khi đã có bộ nhớ đệm. |
| Nhân vật không có tay | Trong stage.actor chỉ dùng minimal để ẩn mũ. Vẽ tay bên ngoài điều kiện đó. | Kiểm tra Mỹ và Canada cùng khung tại đoạn bàn giao. |
| Đổi chủ nhưng đường biên cũ vẫn còn | Hợp nhất đa giác theo chủ mới, đưa giai đoạn bản đồ vào khóa bộ nhớ đệm, tra theo đồng hồ toàn phim. | Xem hai phía của mốc và sau khi chuyển phần dựng. |
| Phụ đề thiếu sau ghép | Kiểm tra tổng khung, hợp các tập chỉ số caption của sáu phần, so thời lượng AAC và hình. | desk_join.py giải mã hết phim và dừng nếu chênh trên 70 ms. |
| Kiểm tra checksum báo Changed file | Đối chiếu bản giải nén sạch, giữ .agents, tách tệp đã chỉnh. | Chạy check trên bản gốc. Không tự ghi đè bảng băm chỉ để vượt kiểm tra. |

## Kinh nghiệm đạo diễn

1. Mở phim bằng một sự cố dễ hiểu. Hóa đơn Texas giúp khán giả có lý do chờ lời giải. Để đồ vật trở lại ở cuối với tác dụng khác.
2. Giữ vị trí địa lý và hướng mắt. Cắt thẳng giữa hai nước xa nhau. Dành cú lia nhanh kèm rung cho chữ PACIFIC. Đừng đặt vòng lặp zoom lên từng lượt thoại.
3. Cho vai phụ phản ứng trễ một nhịp. Xem tắt tiếng trước khi đánh giá. Kiểm tra nhân vật có đọc được ở màn hình nhỏ, cho phép chữ che thoáng qua.
4. Dùng một giọng nhất quán cho mỗi vai. Mẫu v4 dùng thẻ ngắn như [sighs], [laughs], [whispers]. Tránh SSML break. Dành khoảng nghỉ để hình kể nốt câu đùa.
5. Lấy đồng hồ từ bản thu thực. Nhạc chờ ba nốt gắn với tổng đài. Cắt nhạc ở câu chốt và để âm báo máy quét có khoảng riêng.

## Dữ liệu đối chiếu EP01

Bản Night Desk đã duyệt kỹ thuật ở mức preview có 11 cảnh, 139 lượt thoại, 13 vai, 451 cụm chữ, 12.855 hình ở 30 fps và dài 428,5 giây. Mốc 01:13 là đoạn bàn giao, 03:07 là PACIFIC, 06:34 là lúc trả bản đồ. Các mốc này thay đổi theo bản thu. Điểm tương đồng văn bản 98,2% của lượt thử trước phản ánh so chuỗi từ. Whisper từng nghe nhầm scanner và đổi twelve thành 12. Luôn nghe lại chỗ nghi ngờ trước khi thu lại.

## Nhật ký cho mỗi lần sửa

Ghi tập, commit, thời điểm, hiện tượng, nguyên nhân, tệp sửa, bài thử, kết quả và vấn đề còn mở. Nếu đổi lời, cập nhật cả voice, phụ đề, nhạc, mốc đạo cụ và cảnh kết. Khi chỉ sửa tài liệu, chạy kiểm tra gói. Không tự gọi ElevenLabs, tạo FINAL hoặc phát hành.

## An toàn và phạm vi

Giữ khóa ngoài mã nguồn, artifact và log. Chỉ dùng giọng, nhạc, tài nguyên có quyền sử dụng. Kho công khai làm lộ mọi tệp đã commit kể cả khi xóa ở lần sau. Gói này tái sử dụng bản thu có sẵn, không kèm khóa hoặc tính năng tự mua giọng. Tình huống bản đồ là hư cấu, dữ liệu địa lý từ Natural Earth.
