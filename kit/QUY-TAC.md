# Quy tắc sản xuất phim dài • Countryballs Studio 3.3.0

## Trước khi tốn tiền thu giọng

1. Viết logline, cú mở, ba lần leo thang và câu chốt. Dùng lời mới, nhạc có quyền sử dụng và giọng được phép. Không lấy giọng từ video tham chiếu. Đọc phân vai, kiểm tra từng câu có thay đổi tình thế hoặc giúp người xem hiểu nhân vật.
2. Chép PHIEU-CANH.csv cho tập mới. Mỗi cảnh phải có mục tiêu, điểm đảo, người phản ứng, trạng thái bản đồ trước và sau. Vẽ ba khung quan trọng trước khi thêm chi tiết. Chốt kịch bản, mã vai, mẫu giọng và dự toán trước khi gọi dịch vụ tính phí. Chỉ thu lại đoạn thay đổi, lưu âm thanh cùng alignment và voice_segments. Chỉ dẫn cảm xúc dùng trong lời thu, loại khỏi chữ trên hình.
3. Tách dữ liệu từng tập. Đặt mã sự kiện theo ý nghĩa (vd RECEIPT_PRINT), nối với câu thoại và độ trễ. Khi sửa lời, dịch sự kiện theo mốc giọng. Không sao chép các số dòng, mốc giây hay tên nước của EP01 sang tập khác.

## Diễn xuất và hình ảnh

- A2 hướng tới cảm giác mạnh hơn tham chiếu 20–30% ở nhịp nhấn. Dựng thử hai mức, so bằng mắt. Dùng lấy đà, bật theo hai trục, xoay, nén, hồi và dừng. Cho người nghe phản ứng trễ. Mỹ nhìn lên Canada, Canada nhìn xuống Mỹ. Kiểm tra cả hai tay ở cận cảnh và khi đội mũ, nhất là cảnh cầm vật.
- B3 dùng một bản đồ, tọa độ cố định, chỉ gọi vai cần thiết. Thay đổi chủ quyền theo sự kiện, giữ trạng thái qua lần cắt tiếp theo. Cắt thẳng giữa nước xa. Lia khi hành trình quan trọng. Chỉ chia đôi khi cần nhìn hai phản ứng đồng thời. Xen toàn, trung, cận, góc nhìn nhân vật, cận vật, dừng hình hoặc rung ngang ngắn. Tránh zoom lặp theo từng câu. Sau cú nhấn phải có khoảng nghỉ.
- C3 cho đạo cụ một chức năng. Gài, biến đổi, rồi trả miếng. Ví dụ nhầm mã hàng với mái hiên, sau đó với áo sọc. Vật lặp phải có lý do hoặc đổi trạng thái. Kiểm tra tay, điểm nhìn, kích thước và hướng chuyển động qua hai lần cắt. Câu chuyện phụ phải tắt khi người xem cần nghe thông tin mới.
- Phụ đề ngắn theo cụm nghĩa, màu theo vai, viền rõ, đi cùng âm tiết nhấn. Ưu tiên đọc được trên điện thoại. Chồng nhẹ lên mặt vài khung có thể chấp nhận. Xem lại cụm dưới 0,35 giây hoặc trên 24 ký tự/giây, ghép với cụm cùng vai nếu cần. Đồng bộ lại cả SRT lẫn chữ trên hình từ cùng nguồn.

## Duyệt và xuất

1. Dùng GitHub Actions công khai cho mọi render và xử lý nặng. Chỉ dùng tài sản được phép công khai. Giữ khóa trong Actions Secrets, không đưa vào mã, log hoặc gói tải. Kiểm tra giới hạn dịch vụ trước khi thu. Dùng [listen] để nghe mix trước, rà giọng, lỗi đọc, khoảng nghỉ, tiếng động và nhạc lấn lời.
2. Thử hình ở ba nhịp của đạo cụ và lúc đổi bản đồ. Xem bảng ảnh từng cảnh. Sửa nguồn lỗi trước khi mở nhiều job. Khi chờ, chuẩn bị các phần đã duyệt, hạn chế hỏi trạng thái liên tục.
3. Xem preview liền mạch, kiểm tra cả tai nghe và loa nhỏ. Ghi mốc lỗi, mức ảnh hưởng và cách kiểm chứng. Lưu commit, mã run, mã băm score, mix, SRT và cấu hình hình ảnh của bản duyệt. Thay đổi ảnh hưởng nội dung phải cho xem lại. Chờ duyệt FINAL riêng cho từng tập.
4. FINAL dùng chung mã hình với preview, chỉ nâng độ phân giải và chất lượng nén. Kiểm tra đúng thứ tự cảnh, số khung, thời lượng sai dưới một khung, giải mã toàn phim, xem hai phía mọi điểm ghép, tìm đen hình bất thường, rà phụ đề và đối chiếu âm thanh. Mục tiêu mix khoảng −16 LUFS, true peak tối đa −1 dBTP. Ghi rõ đoạn tối chủ ý. Phân biệt kiểm tra tự động với xem và nghe thủ công.
5. Chỉ giao MP4, SRT và báo cáo sau kiểm tra. Không tạo Shorts, đăng kênh hoặc phát hành nếu chưa được yêu cầu. Lưu bản gốc trước khi artifact hết hạn. Ghi số cảnh dựng lại, phút máy và lỗi lọt qua preview để so sánh các tập.

## 3.4.0 • Rà đạo diễn
- Chạy new_episode.py trước khi chia việc cho tập mới. Giữ mã câu ổn định sau khi đã gắn đạo cụ. Gán vai theo cast340 và ghi mọi ngoại lệ trong direction.csv.
- Rà repeated_camera khi ba câu liền có cùng bố cục mẫu. Rà static_pose khi chuyển động thân và nét mặt hầu như không đổi từ 2,4 giây. Rà missing_reaction khi vai nghe xuất hiện ít nhất 0,8 giây mà không đổi tư thế hoặc biểu cảm. Rà same_prop khi hai câu liền có cùng biến thể đạo cụ. Giữ các khoảng lặng hài có chủ ý.
- Khi chỉ đổi một vật, sửa JSON chương và kiểm tra đúng số chương dựng lại. Chỉ so sánh các lượt cùng nguồn thoại, kích thước, số khung và cấu hình. Tách thời gian chờ thực tế khỏi tổng số giây các job chạy song song.

## 3.5.0 • Dựng thử từng chương
- Thay đổi riêng hình của một chương thì dùng quick350.yml với bản phối đã kiểm tra. Xem hai phía điểm ghép, thời lượng, phụ đề cục bộ và các gợi ý ở motion.json. Không dùng kết quả một chương để xác nhận chất lượng toàn tập.
- Khi thay thoại, soát lại vai, chỉ dẫn cảm xúc, nhịp chữ và nhạc sau khi phối lại. Chỉ dùng đoạn thu còn khớp nguồn. Thay kịch bản hoặc mã ảnh hưởng nhiều chương thì chạy preview đầy đủ.
- Đo từ lúc tạo lần chạy đến khi artifact sẵn sàng. Báo riêng phạm vi và thời lượng video. Mục tiêu 60–120 giây áp dụng cho một chương, không phải toàn phim.
