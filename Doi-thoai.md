# Countryballs Studio 3.1.1 · Đối thoại có phụ đề

Bản mở rộng cho phim ngang. Gói này không kèm âm thanh hay phim. Thư viện mới ở `.agents/skills/countryballs-github/assets/studio/`, gồm mục `dialogue` trong `library.json` và mô-đun `dialogue.py`. Bản phục hồi 10 phim cũ vẫn dùng mã lưu trữ.

## Cách dùng với một kịch bản mới

1. Đặt bản thoại đã căn theo tiếng ở `Kich-ban/<mã-tập>.captions.json` bên cạnh tệp TXT và MD. Tính thời gian bằng giây từ đầu phim. Chỉ dùng nội dung có thể đưa vào dự án công khai. Không kèm đường dẫn riêng tư hay thông tin tài khoản.
2. Mỗi dòng gồm giây bắt đầu, giây kết thúc, mã người nói, chữ trên màn hình và số 1 tùy chọn để nhấn. Dưới đây là ví dụ rút gọn, dùng giờ tương đối từ đầu đoạn.
   
```json
{"captions":[
 [0.18,1.0,"C","Famous last"],
 [1.0,1.78,"C","words, buddy!",1]
]}
```

3. Khi chạy `plan`, Studio kiểm tra tệp phụ đề và chép vào bản dựng dưới tên `captions.json`. Nếu thiếu tệp này, phim dùng chế độ sạch. Khi có tệp, Studio vẽ chữ sau khi trả camera về tọa độ màn hình, giữ cỡ cảnh ổn định và dùng hướng nhìn theo vị trí hai nước trên bản đồ chung. Tệp chữ không tự thêm giọng hay tự đoán thời gian. Cần căn lại nếu thay âm thanh.
4. Với tập dùng âm thanh có sẵn và thời lượng khác 8 phút, xem mẫu `Huong-dan/Dialogue/acting.py` và `north.json` dùng đồng hồ tiếng gốc. Mẫu dùng 67,4 đến 85,2 giây của nguồn. `export_srt` trừ mốc bắt đầu khi xuất một đoạn rời. Đường camera và danh sách nhân vật theo cảnh trong mẫu dành cho trình dựng mẫu, không tự áp vào phim khác.

## Nhịp kể và diễn xuất

Viết rõ điều mỗi nhân vật muốn người khác tin, điều họ đang giấu và hành động khiến bí mật lộ ra. Dùng các câu ngắn với điểm nhấn khác nhau. Cho nhân vật còn lại thời gian phản ứng. Ví dụ trong mẫu, Mỹ dặn đừng xê dịch biên giới. Canada vờ ngây thơ. Mexico cam đoan giữ im lặng. Đến chữ “Totally!”, khán giả thấy mặt Canada biến sắc. Dùng lại chi tiết biên giới khi Mỹ phát hiện Texas bị lệch để khép trò đùa.

- Đánh dấu người nói, người nghe và mục tiêu ánh mắt riêng. Cho mắt và miệng dịch cùng nhau. Giữ bóng dưới chân nhân vật khi nhấn âm. Tránh lặp lại một cú nhảy mỗi lần sang câu.
- Dùng chung một bản đồ để thấy quan hệ trên dưới. Giữ cỡ cảnh trong lời qua lại. Chờ hướng nhìn đổi rồi mới lia. Cắt cận khi phản ứng mang thông tin mới. Bản North1 giữ ống kính ổn định ở “Who, ME?!”. North2 và North3 nhấn nhẹ vào chữ “ME”.
- Chia chữ theo cụm nghĩa ngắn, thường 1–3 từ. Màu theo người nói ngay cả khi hình chuyển sang người nghe. Giữ từ gây cười đến đúng nhịp, hạn chế viết hoa cả đoạn. Đừng dựa vào thời điểm kết thúc của phụ đề tự động bị chồng lấn.
- Xem lại trên GitHub Actions ở cỡ nhỏ. Chữ phải rõ trên cả đất lẫn biển, ưu tiên giữ nét mặt ở nhịp chính, cho phép che thoáng qua. Kiểm tra đoạn chuyển người nói, lần chớp mắt và đầu cuối âm thanh. Với MP4 đã có chữ, tệp SRT rời để chỉnh sửa, không bật thêm lần nữa.

Chỉ dùng quy trình preview trên GitHub Actions cho đến khi có yêu cầu tiếp theo. Lệnh submit nguyên bản tạo bản phát hành, không dùng lệnh này để thử cảnh.
