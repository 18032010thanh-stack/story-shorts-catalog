# B3 · Máy quay

Bốn giá trị camera trong presets.json điều khiển biến thiên ống kính, biên độ rung ngang theo pixel trên nền 1920, góc xoay theo độ và hệ số bám chuyển động. Danh sách accents dùng mốc tuyệt đối. Một cú nhấn tự giảm. Đừng đặt một vòng lặp đều đặn cho mọi câu.

- Hold giữ điểm nhìn cho câu giả vờ vô tội. Punch tiến nhẹ kèm rung ngang giảm dần. Snap nhấn lúc nhận ra điều bất thường.
- Dùng reveal để mở rộng khung hình. Track và drift theo cử động của người nói. Dutch dành cho khoảnh khắc đảo lộn.
- Bảng north chứa một danh sách điểm điều khiển cho từng cú máy. Mỗi điểm gồm giây, tâm X, tâm Y và độ phóng. Đổi danh sách để cắt. Thêm điểm cùng danh sách để lia. Giữ vị trí Canada trên Mỹ, Mexico dưới Mỹ.
- Đối chiếu North1 và North2. Nếu máy kéo mắt khỏi vai đang diễn, giảm biên độ hoặc bỏ nhịp máy đó. Kiểm tra lộ mép bản đồ sau khi nghiêng.
- world.py định vị nhân vật bằng HOME và chọn người trong khung bằng frame_plan. Cắt thẳng giữa các vùng xa. Phối hợp vệt tốc độ và rung giảm dần ở mốc 227,16 giây.
- Phụ đề được vẽ sau khi trả về hệ tọa độ màn hình.

Góc bản đồ giữ 0,68 giây mỗi phía của mốc đổi chủ. So sánh đường biên ở cùng tọa độ qua Europe3, Korea3 và Paris3. Hình vương miện chỉ xuất hiện sau khi các vùng đất đã đổi màu.
