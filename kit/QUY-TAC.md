# Quy tắc mặc định cho phim dài

Áp dụng [quy trình từ EP02](../production/README.md). Bỏ các bước giọng thử, tận dụng voice, thử nhiều bản, duyệt từng công đoạn và kiểm tra chữ che nhân vật. Các mục dưới chỉ dùng để tra cứu kỹ thuật nếu phù hợp.

## Diễn xuất và hình ảnh

- A2 hướng tới cảm giác mạnh hơn tham chiếu 20–30% ở nhịp nhấn. Dùng lấy đà, bật theo hai trục, xoay, nén, hồi và dừng. Cho người nghe phản ứng trễ. Mỹ nhìn lên Canada, Canada nhìn xuống Mỹ. Kiểm tra cả hai tay ở cận cảnh và khi đội mũ, nhất là cảnh cầm vật.
- B3 dùng một bản đồ, tọa độ cố định, chỉ gọi vai cần thiết. Thay đổi chủ quyền theo sự kiện, giữ trạng thái qua lần cắt tiếp theo. Cắt thẳng giữa nước xa. Lia khi hành trình quan trọng. Chỉ chia đôi khi cần nhìn hai phản ứng đồng thời. Xen toàn, trung, cận, góc nhìn nhân vật, cận vật, dừng hình hoặc rung ngang ngắn. Tránh zoom lặp theo từng câu. Sau cú nhấn phải có khoảng nghỉ.
- C3 cho đạo cụ một chức năng. Gài, biến đổi, rồi trả miếng. Ví dụ nhầm mã hàng với mái hiên, sau đó với áo sọc. Vật lặp phải có lý do hoặc đổi trạng thái. Kiểm tra tay, điểm nhìn, kích thước và hướng chuyển động qua hai lần cắt. Câu chuyện phụ phải tắt khi người xem cần nghe thông tin mới.

## Kiểm tra trước khi dựng

- Mỗi đạo cụ có cú lộ hoặc thay đổi trạng thái cần từ khóa, trạng thái trước và sau, và quyết định giữ hay bỏ qua lần cắt. Kiểm tra hiệu ứng âm thanh ở cùng mốc.
- Chạy một lượt kiểm tra code, sau đó thử đúng các khung quanh từ khóa và lần cắt cần kiểm. Khi lỗi đã lộ trong code hoặc log, sửa tại nguồn.
- Theo dõi một run GitHub theo đúng commit. Ưu tiên summary và log của bước thất bại. Tách phát hành thư viện khỏi dựng phim.

## Phân biệt đạo cụ

Đồ riêng của các vai khác nhau có mẫu phù hợp chủ sở hữu. Đồ dùng chung giữ nguyên mã vật và trạng thái khi đổi người cầm. Cập nhật lời, cảnh, âm thanh, vật và chủ sở hữu cùng ID. Soát code và hai phía điểm nối trước khi render.
