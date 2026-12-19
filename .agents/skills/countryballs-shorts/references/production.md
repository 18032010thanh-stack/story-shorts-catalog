# Sản xuất một tập mới

Làm việc từ gốc giải nén có cả .agents và .github. Giữ thư mục skill theo cấu trúc này trong repo render. Dùng branch riêng cho mỗi tập. Không cần đọc mã Canada khi bắt đầu. Quy ước dưới đây là giao diện kỹ thuật, không ấn định thời điểm diễn hành động.

## Lời và phối âm

Viết episode/project.json của tập mới. Mỗi câu có id duy nhất, speaker, text nguyên câu có thể có audio tag, captions là các cụm tương ứng theo thứ tự từ. Dùng ID ASCII thường. Ví dụ về định dạng một câu:

```json
{
  "lines": [
    {"id":"intro","speaker":"N","text":"[curious] Who took the key?","captions":["Who took","the key?"]}
  ]
}
```

N, C, U, B lần lượt là Laura kể chuyện, Roger, Liam và George. Đổi hoặc thêm giọng bằng `voices` ánh xạ mã vai sang voice_id. Tùy chọn `gap` sau câu, `start` tính bằng giây, `gain` tuyến tính. Không có start thì nối theo thời lượng thực. Có thể đặt `duration` cho thời lượng tối thiểu nếu cần hình sau lời. Không ép giọng vào mốc cố định. Nếu số từ không khớp, xem alignment của take, nhất là số, từ viết tắt và dấu câu.

- `sounds` là danh sách SFX, mỗi mục có id, prompt tiếng Anh, duration, start, gain. Ví dụ `{"id":"bell","prompt":"One bright desk bell ding","duration":0.7,"start":1.2,"gain":0.35}`. Đặt thời điểm riêng cho tập. Đưa hiệu ứng vào đúng nguồn gây âm. Có thể tự thiết kế SFX bằng assets/studio/soundtrack.py.
- `music` tùy chọn gồm `offset` là giây bắt đầu trong music.mp3 và `envelope` là danh sách [giây phim, gain] tăng dần theo thời gian. Chọn đoạn đủ dài và có quyền sử dụng. Đặt độ lớn dựa trên giọng, cân nhắc hạ nhạc khi thoại. Các bài từng thử là Royalty Funk và Fearless Funk. Không buộc dùng lại.
- Lưu âm thanh ở thư mục PRIVATE nằm ngoài Git. Khi có quyền dùng API, cung cấp ELEVENLABS_API_KEY qua môi trường tiến trình, không in ra. Chạy từ gốc dự án, thay PRIVATE và OWNER/REPO bằng giá trị thực. Thư mục riêng có dấu cách phải đặt trong dấu nháy.
```text
python .agents/skills/countryballs-shorts/scripts/voice.py episode/project.json PRIVATE
python .agents/skills/countryballs-shorts/scripts/session.py episode/project.json PRIVATE OWNER/REPO
```
Lệnh đầu tạo take còn thiếu qua ElevenLabs v3 và SFX. Tái dùng take trùng, đổi ID khi đổi lời hoặc cách đọc. Có thể tự cung cấp các cặp id.mp3 và id.json với trường alignment gồm characters, character_start_times_seconds và character_end_times_seconds, bỏ qua lệnh gọi API. SFX tự cung cấp đi kèm JSON rỗng. Không nhét khóa vào JSON. Lệnh sau dùng gh và OpenSSL, chỉ lấy các take đã khai báo và music.mp3 nếu dùng, tạo episode/session.enc và đặt secret tạm COUNTRYBALLS_SHORTS_SESSION. Mỗi repo chỉ chạy một phiên mã hóa cùng lúc. Gỡ secret khi đã nhận preview. Đóng lại phiên trước lần render preview tiếp theo. Không cần secret khi xuất FINAL.

## Hình

Viết episode/scene.py, tự chọn kịch bản hành động. Hàm `draw(canvas, t, cues, assets)` nhận canvas Skia hệ 540 × 960, giây phim, dữ liệu thoại và đường dẫn thư mục assets. Hàm tự vẽ hình và phụ đề, dùng cùng logic ở cả hai độ phân giải. Dùng thời gian tuyệt đối, seed cố định nếu có ngẫu nhiên. `cues[id]` chứa start, end, speaker, words và captions. Mỗi phần tử words hoặc captions là [giây bắt đầu, giây kết thúc, chữ] theo đồng hồ phim. Ví dụ chọn chữ đang nói:

```python
active = [text for q in cues.values() for a,b,text in q['captions'] if a <= t < b]
```

Có thể import film và dùng film.body, film.push, film.end, film.path, film.paint, film.shadow. Nhân vật mặc định lấy từ assets/studio/library.json, kiểm tra hình cờ trong paintbody. Dùng Natural Earth map.json, xác định vị trí trước khi chiếu. Đường dẫn file mới lấy từ Path(__file__).parent vì thư mục làm việc của renderer là assets/studio. Tạo SVG mới cho vai và đạo cụ khi cần. AI tự chọn diễn xuất theo tình huống. Không nhập hàm sport, lens hoặc bảng thời gian EP01 làm luật cho các tập sau.

## GitHub

Dùng repo đã được chủ kênh cho phép. ZIP có .github/workflows/shorts.yml. Không commit cả thư mục giải nén. Chỉ stage workflow này, scripts, assets/studio, assets/art và các file episode đã kiểm duyệt, không stage MP4 mẫu, private, file key hoặc .env. Để tên nhánh riêng. Nếu repo mới, dùng git init và đặt remote theo yêu cầu của người dùng.

Đặt episode/run.json thành `{"mode":"preview","revision":1}`. Tăng revision ở mỗi lần muốn chạy. Push có thay đổi file này kích hoạt render. Kiểm tra preview.mp4, review.jpg và edit.json của artifact preview. Sửa lỗi theo nhóm. Khi người dùng duyệt chính bản đó, chỉ thay run.json thành `{"mode":"final","approved":true,"run":123456789}` với ID run thật rồi push. Phải còn artifact preview. Renderer so nguồn, dùng lại timing và sao chép AAC, xuất 1080×1920. Workflow không tự phát hành. Nếu artifact hết hạn, dùng bản đã tải và xác minh nguồn hoặc gửi preview mới để duyệt.

Để thử lại khi đổi âm thanh mà hình không đổi, có thể dùng FFmpeg trên runner với video stream copy. Kiểm tra khớp phụ đề nếu có đổi lời. Chỉ phát hành khi đã được yêu cầu.
