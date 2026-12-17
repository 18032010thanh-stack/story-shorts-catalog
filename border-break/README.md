# Border Break

**Phim hoạt hình Countryballs 8 phút và 3 Shorts dọc 40 giây.** Mỹ định nghỉ đúng một ngày. Canada xóa đường biên. Hóa ra đường biên cũng muốn được đi nghỉ.

[Bản tải công khai](https://github.com/18032010thanh-stack/story-shorts-catalog/releases/tag/border-break-v1) · [Lần dựng trên GitHub Actions](https://github.com/18032010thanh-stack/story-shorts-catalog/actions/runs/50174003455) · [Prompt hậu kỳ](edit/Prompt-VI.md) · [Gợi ý tiêu đề và chương](edit/YouTube.md)

Các MP4 có nhạc và hiệu ứng riêng. Chưa có giọng, phụ đề hay logo. Nhân vật dùng chuyển động miệng minh họa, chưa khớp âm vị ElevenLabs. Bản đồ và hành động chính trị đều là hư cấu hài hước. Dữ liệu địa lý từ [Natural Earth](https://www.naturalearthdata.com/), public domain, đã được giản lược và tô màu cho phim.

## Chọn gói

- **Border-Break-Studio.zip** chứa mã dựng, nền bản đồ, kịch bản, bảng thoại, prompt và quy trình Actions. Các MP4 tải riêng từ cùng trang phát hành.
- **Border-Break-Editor.zip** dành cho khâu lồng tiếng. Trong đó có hướng dẫn tiếng Việt, bảng thoại theo khung hình và đề xuất đăng YouTube.
- Khung ngang 1920 × 1080 và khung dọc 1080 × 1920 cùng dùng 24 hình/giây. Âm thanh stereo 48 kHz. Shorts dùng cùng thời gian hành động và nhạc với bản dài, có bố cục dựng lại theo chiều dọc.

## Dùng phim đã dựng

1. Tải các MP4 cùng gói Editor. Mở Full.csv để chọn giọng cho từng vai và xem cột seconds. L001–L006 là đoạn 10 giây mở màn.
2. Sau khi có giọng, đặt tên tệp theo clip_id. L040 luôn là một câu duy nhất dù xuất hiện ở phút 2 của phim dài hay đầu Short thứ hai.
3. Gửi video, CSV tương ứng, giọng và nội dung [Prompt-VI.md](edit/Prompt-VI.md) cho công cụ hậu kỳ. Khoảng trống giữa các dòng CSV dành cho diễn hoạt. Không cần thu thêm lời dẫn.
4. Nếu cần bản nền âm thanh riêng, chạy `python studio/soundtrack.py`. Bản WAV stereo được ghi vào `studio/build/bed.wav`.

## Dựng lại trên GitHub

Cấu trúc kho gồm thư mục `border-break` và tệp `.github/workflows/border-break-render.yml` ở gốc. Nếu dùng ZIP Studio, giải nén cả hai vào gốc kho. Trong một kho riêng, có thể đặt quy trình trên nhánh mặc định và chọn **Actions → Border Break → Run workflow**. Trong kho hiện tại, quy trình chạy khi đẩy thay đổi mã hình hoặc kịch bản lên nhánh `render/countryballs-border-break`. Nếu chỉ sửa nhạc hoặc timeline, hãy sửa thêm cấu hình workflow, chẳng hạn thêm tên tệp đó vào bộ lọc paths để chạy lại.

Mỗi lần chạy tạo 12 phần ngang và 3 phần dọc, tối đa 5 tác vụ đồng thời. Mỗi phần phải có đúng 960 hình. Tác vụ master ghép các phần bằng FFmpeg, tạo nhạc và đóng MP4. Tải **Border-Break-Masters** ở cuối trang lần chạy trong 14 ngày. Việc dựng lại không tự đăng lên YouTube hay cập nhật bản phát hành công khai.

## Dựng cục bộ khi cần

Yêu cầu Python 3.12 và FFmpeg có libx264, ffprobe. Ubuntu cần libegl1, libgl1 và libfontconfig1. Từ thư mục `border-break`, chạy các lệnh dưới đây trong môi trường ảo.

```bash
python -m pip install -r studio/requirements.txt
python studio/timeline.py
python studio/verify.py --sheets
python studio/film.py grid
python studio/film.py 0 1 2 3 4 5 6 7 8 9 10 11 0v 3v 6v
python studio/soundtrack.py
python studio/finish.py
python studio/verify.py
```

Chỉ dựng một cảnh bằng `python studio/film.py 3 3v` cho hai tỉ lệ của cảnh Anh. Tệp trung gian ở `studio/build`, các bản MP4 cuối ở `video`. Lệnh grid tạo bảng khung hình đại diện cho từng cảnh để duyệt trước khi dựng.

## Sửa một tập hoặc phát triển tập mới

Cấu trúc hiện tại được thiết kế cho 12 chương × 40 giây. Mười giây đầu chương đầu dùng hoạt hình riêng trong hàm pilot và pilotport. Tệp env.npy chỉ lưu biên độ miệng của đoạn mở đầu, không chứa tiếng người. Các cảnh khác được lập lịch từ story.txt.

- Dòng mở đầu mỗi chương có địa điểm, tên chương và cặp nhân vật. Chữ U, C, M, B, F, S, J, A tương ứng USA, Canada, Mexico, Britain, France, Switzerland, Japan, Australia.
- Mỗi dòng tiếp theo có trọng số thời lượng, mã nhân vật và cảm xúc, kiểu góc máy, đạo cụ rồi lời thoại. Chẳng hạn `3 C+ solo pencil This one's a pencil.` cho Canada cầm bút chì và nói với giọng vui. Dấu + là vui, - là tỉnh bơ, ? là thắc mắc, ! là sửng sốt. Mã .~ dành cho đoạn thuần hành động.
- Chọn cách dàn cảnh solo, pair, duo, item hoặc chase. Dùng tên đạo cụ có sẵn trong story.txt và hàm obj. Thêm hình ảnh mới trong film.py nếu cần đạo cụ khác. Một số chuyển cảnh phụ thuộc vào thứ tự chương. Đổi địa điểm hay cấu trúc tập cần cập nhật hàm render, âm nhạc, các mốc Shorts và kiểm tra thời lượng.
- Sau khi sửa, chạy lại timeline.py để đồng bộ các CSV, kiểm tra bằng verify.py --sheets rồi xem bảng hình. Khóa API, file giọng và dữ liệu riêng nên giữ ngoài kho công khai.
