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

## Tránh lặp lại lỗi đạo cụ

- Viết từ khóa, trạng thái trước và sau khi lộ, và trạng thái cần giữ ở lần cắt tiếp theo. Camera phản ứng vẫn phải giữ vật nếu cú đùa phụ thuộc vào vật. Hiệu ứng tiếng cũng phải đợi cùng mốc.
- Chạy check-preview.sh để khớp ID, thứ tự thoại, từ khóa và các trường hợp từng sai. Bước thử hình gọi trình dựng ở hai phía của từ khóa và điểm cắt. Khi nghi ngờ độ trễ thực tế, chỉ xem đoạn cần kiểm sau khi đã kiểm tra code và mốc phụ đề.
- Khi sửa lỗi có khả năng lặp lại, thêm một ca kiểm tra có thể thất bại nếu lỗi quay lại. Ví dụ răng khóa trên bản đồ chỉ được hiện sau từ “unzipping”. Ở thoại thường, tránh đưa nhảy mạnh trở lại khi chỉ có dấu hỏi hoặc dấu chấm than.
- Giữ nguồn WAV theo ID và không tái tạo giọng khi chỉ sửa camera hay đạo cụ. Không đánh đồng bài thử ít khung hình hoặc gói thư viện với một preview mới đã duyệt.

## Theo dõi GitHub Actions theo nhu cầu

1. Sau khi đẩy commit, ghi commit và run ID đúng workflow. Theo dõi run đó, không dùng run mới nhất của cả nhánh để kết luận.
2. Trong lúc máy chạy, làm phần khác hoặc dùng `bash series/github-run.sh RUN_ID --wait`. Chế độ chờ kiểm cách nhau 90 giây. Khi chỉ cần một lần cập nhật, gọi lệnh không có `--wait`.
3. Nếu thất bại, xem tên bước và ID job từ lệnh, rồi mở `gh run view RUN_ID --job JOB_ID --log-failed`. Sửa nguyên nhân ở nguồn và chỉ chạy lại phần cần thiết. Không lặp lại lần dựng đang chạy. Nếu dùng artifact lại, đối chiếu phiên bản, commit và checksum trước.
4. Nếu thành công, đọc summary, lấy link artifact và kiểm tra tệp giao. Với MP4 mở trực tiếp trong trình duyệt, thử yêu cầu Range ở giữa tệp và xác nhận HTTP 206 cùng Content-Range.
5. Cập nhật thư viện, quy tắc hoặc tài liệu qua workflow bảo trì riêng. Chỉ đổi series/start khi cần một preview phim mới. FINAL luôn đợi duyệt.

[Phiên bản bảo trì 3.6.1](UPDATE-3.6.1.md)

## Luật từ 3.6.2

Chỉ dùng lại cùng mẫu khi vật là đồ dùng chung hoặc được chuyền tay trong kịch bản. Đồ riêng cần mã vật, người sở hữu và biến thể nhận ra bằng dáng. Đồ nền có thể dùng lại. Các trạng thái quan trọng có mốc lộ và giữ qua cảnh cắt. Khi đổi lời, cập nhật cả takes.csv và kịch bản, kiểm lại đạo cụ, hiệu ứng và góc máy của cue đó.

Lượt dựng lại dùng bản phối và mốc đã ghim, chia theo khối hai chương và dùng lại khối có cùng checksum. Các bước nặng chạy trên GitHub Actions công khai. Kiểm tra code và các khung quanh điểm cắt trước, rồi chờ workflow theo đúng run ID. Đọc [ghi chú 3.6.2](UPDATE-3.6.2.md) để biết quy tắc và giới hạn.

Nếu GitHub báo lỗi workflow và không có job, kiểm tra phạm vi biểu thức trước khi sửa code dựng. runner.environment đặt ở bước cần dùng, tránh env cấp job. check-preview.sh bắt lỗi này ở các workflow hiện hành.
