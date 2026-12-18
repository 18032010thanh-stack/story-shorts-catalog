# Countryballs Studio 3.1.1 • Bộ dự án để làm tiếp

**Cập nhật từ 3.1.** Tập 08 và các bản dựng mới chỉ dùng hiệu ứng. Không tạo nhạc nền bằng code. Các tệp và mã phục hồi phim cũ được giữ nguyên. Xem [thay đổi và cách dùng đạo cụ](Huong-dan/Tap-08.md). Giải nén toàn bộ ZIP vào một thư mục mới. Mở thư mục `Countryballs` chứa tệp này. Giữ cả thư mục ẩn `.agents`. Không cần tải lại phim. Gói này chứa mã, tài nguyên, kịch bản và dữ liệu hậu kỳ. Không kèm MP4, giọng ElevenLabs, khóa API hay tệp cài Python.

## Tôi muốn làm gì?

- **Ghép giọng, âm thanh hoặc phụ đề** → Chọn mã tập trong bảng. Gửi AI bản phim bạn có, `Phim/<mã tập>/Full.csv` và nội dung [PROMPT-HAU-KY.md](PROMPT-HAU-KY.md). Khi chưa có giọng, xem [hướng dẫn thu âm](Huong-dan/THU-AM.md) và `Thu-am.csv` của tập. Không phải cài Python nếu chỉ dùng prompt.
- **Làm tập mới với Codex** → Mở cả thư mục dự án, dán [PROMPT-TIEP-TUC.md](PROMPT-TIEP-TUC.md). Bản nháp Panama cũ được giữ ở Huong-dan để tham khảo. Chưa có yêu cầu triển khai tập tiếp.
- **Chỉnh một tập cũ** → Chép cặp `.txt` và `.md` trong `Kich-ban` sang tên mới trước khi sửa. Dùng lệnh `restore` bên dưới để lấy đúng phiên bản mã dựng cũ. Không dùng lại nhãn phát hành cũ.

## Chọn đúng tập

| Mã thư mục | Nội dung | Lượt thoại |
|---|---|---:|
| toast-economy | Nga, Mỹ, Trung Quốc, APEC Thâm Quyến và G20 Miami | 139 |
| santa-offline | Đêm Noel mất kết nối | 137 |
| shark-alibi | Cá mập và cáp biển, bản sửa v2 | 132 |
| pizza-press | Lạm phát và phiếu pizza | 140 |
| mug-duty | Thuế nhập khẩu và cốc lưu niệm | 142 |
| lost-garage | GPS đưa gara ra biển | 135 |
| tiny-chip | Làm chip trước bữa sáng | 136 |
| war-twice-sfx | Tập 08 · Thế chiến III giả tưởng, chỉ có hiệu ứng | 137 |
| midnight-glitch | Đếm ngược năm mới | 124 |
| border-break | Biên giới Mỹ và Canada | 127 |

Tổng cộng 1.349 lượt thoại. Mỗi phim dài 8 phút, 1920 × 1080, 24 fps. Mỗi thư mục chứa bảng thời gian, bảng thu theo vai, ảnh tham chiếu, prompt gốc và mô tả. Ưu tiên prompt hậu kỳ mới ở thư mục gốc. Ba bảng thoại dọc của Border Break được lưu để tham khảo lịch sử. Quy trình hiện tại chỉ tạo phim dài.

## Công cụ tùy chọn

Dùng Python 3.12, tối thiểu 3.11. Trên Windows có thể thay `python` bằng `py -3.12`. Chạy từ thư mục có tệp này. Các lệnh bên dưới chỉ xử lý tệp và dữ liệu thời gian.

```bash
python Cong-cu/du_an.py check
python Cong-cu/du_an.py restore toast-economy Ban-khoi-phuc
python Cong-cu/du_an.py voices toast-economy Giong/toast-economy
python Cong-cu/du_an.py srt toast-economy toast-economy.draft.en.srt
python Cong-cu/du_an.py video toast-economy "D:/Phim/toast-economy.mp4"
```

- `check` dùng trên bản mới giải nén. Nó kiểm tra mã SHA-256 và tái tạo bảng thời gian tạm của 10 phim. Sau khi chỉnh sửa, tệp đã thay đổi sẽ bị báo khác bản gốc. Giữ một bản ZIP nguyên vẹn để đối chiếu.
- `restore` ghép mã đúng phiên bản và các bản đồ dùng chung vào thư mục mới, không ghi đè. Bản Border Break có mã mở đầu riêng, khôi phục từ ZIP Studio gốc. Các workflow cũ chỉ để tra cứu, có thể chứa ID bản dựng hết hạn. Dùng workflow trong skill cho phim mới.
- `voices` chỉ kiểm tra tên, mã trùng, thiếu và tệp rỗng. `srt` tạo bản phụ đề nháp tiếng Anh theo khung thoại, chưa căn theo giọng thật. Chỉ chạy khi cần. `video` so khớp mã SHA-256, không tải lên. Thay đường dẫn ví dụ bằng đường dẫn thực. Bản đã chuyển mã hoặc thêm giọng sẽ có mã khác.

## Quy trình sản xuất

Chỉ cần Git và GitHub CLI khi gửi dựng. GitHub Actions đảm nhiệm dựng ảnh, hoạt hình Skia, hiệu ứng, FFmpeg và kiểm tra giải mã. Danh sách phụ thuộc nằm trong `.agents/skills/countryballs-github/assets/studio/requirements.txt`. Không chạy công việc dựng nặng trên máy cá nhân hoặc máy Cloud.

1. Kiểm tra gói, đọc [skill](.agents/skills/countryballs-github/SKILL.md), [thư viện](.agents/skills/countryballs-github/assets/studio/library.json) và [nhật ký](.agents/skills/countryballs-github/references/lessons.md). Dùng `Kich-ban/war-twice-sfx.txt` làm mẫu. Lệnh mẫu an toàn để kiểm tra một kịch bản hiện có là `python .agents/skills/countryballs-github/scripts/studio.py plan Kich-ban/war-twice-sfx.txt`.
2. Tạo cặp kịch bản và nội dung công khai có cùng tên mới, ví dụ `Kich-ban/ten-moi.txt` và `Kich-ban/ten-moi.md`. Chỉ dùng chữ thường không dấu, số và dấu gạch ngang cho mã tập. Mỗi dòng thoại có trọng số, mã nhân vật kèm cảm xúc, bố cục, đạo cụ, rồi đến lời. Mỗi chương tự chia đủ 40 giây. Sửa mọi câu quá nhanh mà `plan` báo.
3. Kho mặc định là `18032010thanh-stack/story-shorts-catalog`, công khai. Nếu chuyển sang kho khác, đặt biến môi trường `COUNTRYBALLS_REPO` thành `chu-kho/ten-kho` cho cả phiên. Kiểm tra bằng `gh auth status`, `gh repo view chu-kho/ten-kho` và cấu hình Git qua `gh auth setup-git` khi cần. Tài khoản cần có quyền đẩy nhánh, workflow và tạo release. Không đặt bí mật vào tệp. Kiểm tra mọi tệp trong danh sách `public-files.txt` trước khi gửi.
4. Chỉ khi muốn sản xuất, dùng các lệnh sau. Thay tên mẫu và mã kế hoạch. Bước `submit` đẩy nhánh mới `studio/ten-moi` và tự phát hành trên GitHub sau khi kiểm tra. Không đăng lên YouTube.

```bash
python .agents/skills/countryballs-github/scripts/studio.py plan Kich-ban/ten-moi.txt
python .agents/skills/countryballs-github/scripts/studio.py submit Kich-ban/ten-moi.txt --approved-plan MA_TU_PLAN
python .agents/skills/countryballs-github/scripts/studio.py wait ten-moi
```

5. Trong lúc chờ chỉ viết tập tiếp khi người dùng yêu cầu. Lệnh `wait` tải thành phẩm về `Ket-qua/ten-moi`, kiểm tra mã băm và ghi thống kê. Xem ảnh mẫu và thêm bài học vào nhật ký. Nếu lệnh chờ hết thời gian, kiểm tra lần dựng hiện có trước khi gọi lại `wait`. Không gửi trùng tập. Các thư mục `Phim` và `Luu-tru` là bản lưu cố định của 10 phim khi đóng gói.

Tài nguyên bản đồ được giản lược từ Natural Earth. Các nhân vật và tình huống mang tính hư cấu. Nguồn cho từng chủ đề nằm trong `YouTube.md`. Bản 08 chỉ có hiệu ứng. Giọng và nhạc nền để ghép sau. Chuyển động miệng minh họa, chưa khớp từng âm vị.
