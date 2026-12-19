# Đo thời gian xem trước EP01 trên Countryballs Studio 3.4.0

## Điều kiện thử

Dùng hai lần chạy riêng trên cùng nhánh công khai. Bài thử đo khâu dựng sau khi khóa thoại, nhạc và phụ đề. Cả hai dùng cùng mã dựng và cùng đầu vào từ lần [đóng gói](https://github.com/18032010thanh-stack/story-shorts-catalog/actions/runs/50543548729). Công đoạn dựng gồm thử hình, 11 job chương chạy song song, khôi phục hoặc dựng từng chương, ghép, giải mã toàn video, xuất báo cáo và tải artifact. Không tính thời gian tạo giọng, phối âm, kiểm lời bằng Whisper, đóng gói thư viện hoặc thời gian người xem duyệt.

Lần khởi động [thiếu libEGL](https://github.com/18032010thanh-stack/story-shorts-catalog/actions/runs/50543813978) dừng trước khi có chương nào được dựng. Đã cập nhật cả hai workflow, giữ nguyên mã hình. [Gói giao cho người dùng](https://github.com/18032010thanh-stack/story-shorts-catalog/actions/runs/50544317405) có bước cài libEGL trong mẫu preview. Sau khi xem báo cáo lượt một, đã sửa bộ rà đạo diễn để gộp câu kéo qua biên chương. Script notes.py áp dụng bản sửa trên các tệp track của cả hai lượt. Báo cáo thô trong ZIP preview vẫn có thêm bốn cảnh báo lặp vật ở các điểm ghép. Bản sửa không thay mã vẽ hoặc âm thanh.

## Đo lại

1. `generate.py` nhận mã lần đóng gói thành công và tạo workflow thử nghiệm từ các bước của `kit/preview.yml`. Bản thử dùng score, SRT và mix cố định. Bản thử bỏ cache pip để tách cơ chế tái sử dụng chương khỏi cache gói Python.
2. Dùng cùng nhánh, cùng phiên bản, cùng tệp workflow và cùng loại máy GitHub-hosted. Tạo lượt đầu với `bench/7.json` chứa `{}` và khóa cache chương mới. Lượt sau chỉ đổi tệp đó. Không chạy chồng hai lượt.
3. Tải và giải nén EP01-review-boards từ mỗi lượt vào hai thư mục. Dùng `python bench/compare.py ID1 thu_muc_1 ID2 thu_muc_2` trong kho đã đăng nhập gh. Công cụ đối chiếu danh sách chương dựng trên GitHub với trạng thái cache và SHA-256 của từng chương. Dùng `python bench/notes.py thu_muc_2 notes.csv` để lập phiếu rà.
4. Thời gian chờ tính từ lúc GitHub tạo run đến job cuối hoàn tất. Tổng giây máy là tổng thời gian chạy từng job, gồm cài đặt và truyền tệp. Chỉ số này không phải số giây CPU hoặc hóa đơn. Tỷ lệ giảm bằng 100 × (1 − lượt 2 / lượt 1).
5. Hai lần chạy là một cặp thử, chưa đo được độ biến động giữa nhiều máy. Sửa kịch bản làm đổi score, sửa engine hoặc sửa mã dùng chung có thể buộc dựng lại toàn bộ. Nếu tệp nguồn hết hạn, chạy lại quy trình thư viện để tạo cặp đầu vào mới.
