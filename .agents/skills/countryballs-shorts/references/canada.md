# EP01 · Canada V4

Bản chuẩn là [Canada V4 FINAL](https://github.com/18032010thanh-stack/story-shorts-catalog/releases/download/canada-v4-final/Canada-V4-Royalty-FINAL.mp4). Video trong ZIP ở `assets/ep01/Canada-V4-Royalty-FINAL.mp4`. Nguồn preview a238ece6271063974db6b7ae118025793f534e02, nguồn FINAL 787b78e3dd9cc3f63e306a13f481895b3c479b74. Video 1080 × 1920, 30 fps, 913 frame, 30,433 giây. Phối Royalty Funk. Dữ liệu địa lý Natural Earth.

Mỹ giật siro, Anh muốn cưa cả cây, Canada nổi giận. Câu “Two minutes for slashing!” nối trò cưa cây với hình phạt hockey. Chỉ ở tập này, drop tại 14,395 giây, Mỹ rơi kính trước khi Anh rơi mũ, ba lần chạm puck rồi trở lại bữa sáng. Chủ kênh duyệt bản xuất nhưng chỉ chấm diễn xuất hành động 8/10. Đánh giá lại sau EP02, không suy thành công thức.

- `assets/ep01/story.txt` chứa 11 câu và cách chia phụ đề. Laura kể chuyện, Roger là Canada, Liam là Mỹ, George là Anh. Câu "No, no, no!" dùng chính giọng Mỹ.
- `locked.json` và `mix.py` lưu thời điểm của bản duyệt, kể cả khoảng cuối tệp âm thanh. Chỉ dùng khi dựng lại EP01. `original_mix.py` lưu công thức phối lịch sử, cần take gốc riêng nếu muốn thay đổi bản phối đó. Bản ZIP công khai dùng âm thanh hoàn chỉnh từ MP4, không cần API để dựng lại EP01.
- `render.py` dựng EP01 trên runner. `pilot.py` và `v2.py` cung cấp các hàm dùng lại. `assets/art` chứa mũ gạc nai, cây phong, chai siro, gậy, cưa, puck. `assets/studio` là bản sao phụ thuộc từ V3.1.1. Dữ liệu story, episode và timeline bên trong studio phục vụ import tương thích, không phải kịch bản tập mới.
- Từ thư mục gốc giải nén trên runner đã cài thư viện, chạy `python .agents/skills/countryballs-shorts/assets/ep01/render.py`. Kết quả ở thư mục review bên cạnh. Giữ nguyên MP4 gốc. Không cần artifact preview cũ hoặc secret cũ.
- Video dài nằm riêng tại [Studio V3.1.1](https://github.com/18032010thanh-stack/story-shorts-catalog/releases/tag/countryballs-studio-v3.1.1), commit 62036361f8ae998b9eaccef7e129ddf2daba1cf0. Không sửa branch đó khi làm Shorts.
