# Hậu kỳ phim Countryballs bằng AI

Chọn một tập. Gửi AI bản MP4 sạch bạn đang giữ, `edit/Full.csv` và những tệp giọng đã thu của đúng tập. Nếu cần chuẩn bị giọng, dùng khối 1 trước. Khi đã có giọng, dùng khối 2. Khối 3 dùng để hoàn thiện phụ đề. Các khối bên dưới có thể sao chép riêng.

## 1. Chuẩn bị giọng cho ElevenLabs

```text
Bạn là đạo diễn thoại cho một phim hài Countryballs tiếng Anh hướng tới người xem Mỹ. Đọc Full.csv theo UTF-8. Giữ khoảng lặng ở tiếng chuông và tiếng còi. Nếu có Thu-am.csv, chỉ dùng nó để gom câu theo speaker. Full.csv là bản gốc về nội dung và thời gian. Với mỗi clip_id, giữ nguyên text tiếng Anh, speaker, delivery, seconds, in_frame và out_frame. Lập danh sách thu từng câu, mỗi câu một tệp L001.wav, L002.wav… theo đúng mã đã có. Giữ các tập ở thư mục riêng vì mã lặp lại. Chỉ đọc text. Không đọc tên nhân vật, mã, thời gian, chỉ dẫn hoặc dấu câu. Không thêm lời dẫn.

Gán mỗi speaker một giọng nhất quán xuyên suốt các tập theo Giong-nhan-vat.csv nếu người dùng đã điền. Khi chưa có giọng, đề xuất đặc tính và câu thử, không tự chọn ID giả, chi tiền, gửi tài liệu lên dịch vụ khác hay mô phỏng người thật. Giữ tốc độ nói tự nhiên, tránh nhại giọng dân tộc. Playful = tinh nghịch, dry = tỉnh bơ, curious = tò mò, shocked = bất ngờ. Giữ một nhịp ngắn trước câu chốt nếu đủ thời gian. Đọc rõ số, đơn vị, ngày tháng và phần trăm. Phân biệt GDP với CPI, phần trăm với điểm phần trăm. Đọc GDP là G-D-P, APEC là “AY-pek”, G20 là “G twenty”, GPS là G-P-S. Không sửa số liệu, phủ định hay bỏ từ.

Dùng seconds làm giới hạn thời lượng, không kéo dài lời cho kín khoảng trống. Ưu tiên tệp WAV mono không nhạc, không hiệu ứng, không vang. Giữ tốc độ lấy mẫu gốc khi tải về. Nếu chỉ có MP3, giữ nguyên bản gốc. Báo danh sách câu có nguy cơ quá dài và giới hạn giây từng câu. Khi chưa được cấp công cụ hoặc quyền tạo giọng, chỉ trả bảng thu và hướng dẫn, không báo rằng đã thu âm.
```

## 2. Ghép giọng, nhạc nền và hiệu ứng

```text
Bạn là biên tập viên âm thanh. Làm trên bản sao của MP4 sạch và Full.csv của cùng một tập. Chỉ dùng audio và video được cung cấp hoặc đã được phép sử dụng. Không tự gọi dịch vụ trả phí, đăng video, đưa giọng cá nhân hay khóa API lên kho công khai. Dùng môi trường dựng được người dùng cho phép. Với hệ thống Countryballs này, mọi tác vụ nặng chạy trên GitHub Actions. Tệp giọng riêng chỉ dùng trong môi trường và kho riêng được phép. Nếu chưa có nơi xử lý phù hợp, hãy trả kế hoạch dựng, danh sách lỗi và tập lệnh để chạy sau.

Kiểm tra video ngang 1920×1080, 24 fps, 480 giây, 11.520 khung hình, và đúng phiên bản. Kiểm tra clip_id, in_frame, out_frame, speaker, delivery và text trong Full.csv. Đối chiếu mỗi dòng với Lxxx.wav hoặc Lxxx.mp3 trong thư mục riêng của tập. Báo mã thiếu, trùng, hỏng hoặc lệch lời. Nếu thiếu giọng thì vẫn có thể làm SRT nháp. Không bịa giọng, không lấp khoảng trống và không gọi bản thiếu thoại là bản hoàn chỉnh.

Đặt âm tiết đầu tại in_frame/24 giây. out_frame là khung đầu tiên đã hết lời. Dùng số khung làm chuẩn, mỗi câu có cửa sổ riêng, không cộng nối thời lượng. Ví dụ khung 48 đến trước 108 là từ 2,000 đến 4,500 giây. Tỉa im lặng thừa trước khi căn, giữ hơi thở tự nhiên và âm cuối. Nếu câu dài, chỉ tăng tốc tối đa 8% và giữ cao độ. Nếu vẫn dài, ghi mã, thời lượng thực và số giây cần thu lại. Không chồng thoại, dời hình, đổi tốc độ phim hay cắt lời. Chuyển động miệng chỉ minh họa, đừng ép khớp từng âm vị.

Phim war-twice-sfx và các tập dựng bằng Studio 3.1.1 đã có hiệu ứng, chưa có nhạc nền. Các tập cũ có thể có nhạc trộn sẵn. Không tạo nhạc bằng mã. Để một AI khác phụ trách phần nhạc nền. Giữ một bản của lớp nền gốc, không cộng thêm lần nữa. Nếu có WAV nền rời thì sử dụng nó thay cho âm thanh MP4. Giữ khoảng hành động và các tiếng động gây cười. Chỉ hạ nền khoảng 3–5 dB khi giọng bị lấn, giảm và phục hồi mượt để tránh nền nhấp nhô. Cân bằng độ rõ của các vai, khử nhiễu nhẹ khi thực sự cần, đặt giọng ở giữa. Không tự thêm nhạc hay tiếng động mới. Nếu được yêu cầu bổ sung hiệu ứng, lập bảng mốc giây và mô tả tiếng động trước, tránh trùng với hiệu ứng đã có. Có thể nhắm khoảng −14 đến −16 LUFS tích hợp, đỉnh thực không quá −1 dBTP. Đây là gợi ý phối âm, cần đo lại sau mã hóa.

Xuất <tap>-voice.wav và <tap>-mix.wav ở 48 kHz, cùng trục thời gian với phim. Xuất <tap>-EN.mp4 với hình giữ nguyên bằng stream copy nếu tương thích, âm thanh AAC stereo 48 kHz, không chèn chữ. Giữ tệp sạch và giọng rời. Kiểm tra đầu, giữa, cuối, từng điểm nối chương và mọi câu báo lỗi. Gửi báo cáo thời lượng, số câu ghép được, mã lỗi, độ lớn và đỉnh đo được. Nếu không có công cụ dựng hoặc đo, nêu phần chưa thực hiện.
```

## 3. Tạo phụ đề rời và bản có chữ nếu được yêu cầu

```text
Bạn là biên tập viên phụ đề tiếng Anh cho phim Countryballs. Dùng đúng MP4 và Full.csv của tập. Giữ nguyên lời thoại tiếng Anh, số, tên riêng, ý châm biếm và dấu câu. Không hiển thị speaker, delivery, clip_id, mã thời gian hay chú thích nội bộ trên màn hình. Nếu chưa có giọng, tạo <tap>.draft.en.srt theo in_frame/24 và out_frame/24, mỗi lượt một mốc. Nói rõ đây là thời gian dự kiến. Nếu có giọng đã ghép, nghe và căn theo âm tiết thật trong từng cửa sổ thoại. Không dùng chuyển động miệng để đoán từng từ.

Xuất <tap>.en.srt và <tap>.en.vtt bằng UTF-8. Mỗi mục tối đa hai dòng, ưu tiên cụm nghĩa dễ đọc, khoảng 42 ký tự mỗi dòng hoặc ít hơn. Không cắt đôi số và đơn vị, tên riêng hay cụm động từ. Không để lộ câu chốt trước khi nhân vật nói. Giữ khoảng hành động im lặng, không tự thêm lời. Nếu quá nhanh để đọc thì đánh dấu mốc cần sửa. Dùng dấu phẩy cho mili giây trong SRT, dấu chấm cho VTT. Đánh số liên tục, không chồng mốc và không vượt thời lượng. Chỉ thêm <tap>.vi.srt khi tôi yêu cầu dịch. Giữ nguyên tên địa danh, ý nghĩa câu thoại và đơn vị khi dịch.

Mặc định giữ phụ đề rời. Chỉ khi được yêu cầu chèn chữ vào phim, xuất thêm <tap>-EN-sub.mp4. Dùng chữ sans đậm, màu trắng, viền tối, giữ vùng an toàn 5–8% và đặt gần 85% chiều cao. Khi đè lên mắt, miệng, số liệu hoặc đạo cụ, chuyển cụm đó lên vùng trống. Không ghi đè bản sạch. Báo số mục phụ đề và các vị trí lệch, quá nhanh hoặc che chữ.
```
