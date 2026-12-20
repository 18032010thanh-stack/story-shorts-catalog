# Map Panic Club từ EP02

Đọc trang này và [quy trình hiện hành](../production/README.md) khi bắt đầu. Các tài liệu nâng cấp Studio theo phiên bản giải thích lịch sử thư viện. Những ví dụ NightDesk hoặc EP01 không điều khiển luồng này.

| Việc cần làm | Nguồn hoặc lệnh |
|---|---|
| Chỉnh lời đọc | Cột “Lời hiện chữ” trong series/takes.csv. Giữ ô Tập và Câu. WAV lưu theo cặp Tập/Câu. |
| Chỉnh diễn xuất, đạo cụ, camera | series/EP02.txt đến EP04.txt và các mô-đun dựng trong series. Khi đổi cấu trúc cảnh, cập nhật cả direction.csv. |
| Soát code trước khi đẩy | Chạy bash series/check-preview.sh từ gốc kho. Lệnh chỉ kiểm tra dữ liệu và mã. |
| Đưa bản dựng lên Actions | Thay nội dung series/start theo commit cần dựng, bắt đầu bằng dòng kokoro-preview. Dựng trên nhánh production/ep02-04. |
| Kiểm tra kết quả | Mở lượt chạy theo commit và đọc phần tóm tắt. Nếu lỗi, mở log của bước thất bại. |

Kokoro giữ WAV của từng ID khi lời không đổi. Giữ phiên bản cache trừ khi thay model, giọng hoặc cách sinh mẫu. Sau khi WAV thay đổi, tính lại thời gian của các cảnh phía sau và đóng phụ đề sau khi ghép hình. Giao một preview toàn tập cùng SRT. Chờ duyệt trước FINAL.

## Lỗi đã gặp và cách tránh

| Lỗi từ các lượt trước | Thay đổi đã áp dụng |
|---|---|
| Phải sửa bộ ghép vì đọc nhầm tên kịch bản. Các đoạn PCM không khớp độ dài hình. | Dùng tên phần cố định và đối chiếu số mẫu ở từng đoạn trước khi ghép. Kiểm tra đủ 291 ID, độ dài hai luồng và giải mã toàn bộ MP4. |
| Đạo cụ kéo khóa dùng màu chưa khai báo. Lỗi chỉ lộ khi dựng tới cảnh đó. | Một lệnh rà tên dùng chung, số đối số vẽ, đạo cụ trong kịch bản và thứ tự ID trước khi chạy máy dựng. Các kiểm tra tĩnh này có phạm vi giới hạn. |
| Thay mũ Mexico ở một cảnh làm lộ bản sao ở cảnh chen. | Khi chạm đạo cụ có trạng thái, xem cả lần cắt trước và sau. Chỉ áp dụng kiểm tra này cho đoạn thay đổi. |
| Đọc API nhiều lần vì số dư cập nhật trễ, thu và ghép qua nhiều lượt. | Luồng hiện hành tạo giọng trên CPU, lưu WAV theo ID và giao video qua một lượt Actions. Bản thu cũ có đường dẫn riêng trong series/README.md. |
| Tốn lượt chat khi sàng nhiều log và báo cáo phụ. | Đọc hướng dẫn ngắn này và phần tóm tắt của lượt chạy. Chỉ mở tệp liên quan và log bước lỗi. Trả một đường dẫn preview khi đã kiểm tra. |

Các mục trên dựa trên commit và nhật ký chạy. Chưa đo mức tiết kiệm token.

## Chuyển động khi nói

Khi đối thoại, giữ thân gần mặt đất. Nghiêng nhẹ theo người nghe, nén thân ít khi nhấn từ và cho người nghe gật chậm hơn. Nhảy cao dành cho hoảng hốt, phấn khích và thông báo bất ngờ. Dấu hỏi hoặc dấu chấm than đơn lẻ không điều khiển cú nhảy.

Demo [The World Put Tuesday in a Parcel](../series/demo/EP05.txt) chạy bằng workflow motion-demo.yml. Bản demo 3 phút dùng phụ đề và mốc hình đặt sẵn để duyệt chuyển động. Workflow không cần tạo giọng.
