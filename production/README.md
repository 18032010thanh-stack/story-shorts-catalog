# Map Panic Club · Quy trình phim dài từ EP02

Mỗi tập tối thiểu **8 phút**. Nếu các câu chuyện ngắn đã duyệt hợp nhau, ghép thành một tập theo thứ tự đã chọn. Tập hiện tại dùng [ba kịch bản](../series/README.md).

**Một lượt sản xuất.** Rà mã trước khi dựng. Dùng Countryballs Studio và máy GitHub Actions công khai cho mọi tác vụ nặng. Tập này dùng Kokoro ONNX INT8 trên CPU với am_puck, en-us. Đọc cột “Lời hiện chữ” trong series/takes.csv và lưu WAV theo ID để khi sửa lời chỉ tạo lại câu thay đổi. Dựng lần lượt từng phần rồi giao một preview toàn tập.

**Hình và chữ.** Giữ A2, B3, C3, bản đồ thống nhất, diễn xuất có lấy đà và phản ứng, đạo cụ có vai trò trong câu chuyện. Dùng cắt thẳng khi đổi nước, hạn chế lia và zoom. Ghép xong hình và tiếng mới thêm phụ đề màu theo vai cùng SRT từ mốc giọng. Không chỉnh bố cục để né chữ che mặt.

**Bàn giao.** Kiểm tra tự động thứ tự, thời lượng, âm thanh, phụ đề và khả năng phát. Giao một preview đầy đủ, chỉ chờ duyệt trước FINAL 1080p. Không tạo Shorts hoặc đăng kênh. Nếu bị chặn bởi chi phí hay lỗi dịch vụ, nêu đúng điều cần giải quyết. Khi máy chạy, làm phần tiếp theo đã duyệt và hạn chế kiểm tra GitHub.

[Workflow công khai](../.github/workflows/series.yml) · [Tài liệu gốc lưu trong lịch sử](https://github.com/18032010thanh-stack/story-shorts-catalog/tree/a3f8eab18c13629364c55f936692c03c51b5ed8e/production)

[Hướng dẫn sửa, chạy và xử lý lỗi Map Panic Club](../kit/QUY-TRINH-MAP-PANIC.md)

Phiên bản thư viện của cả phim dài và demo lấy từ [kit/studio-runtime.json](../kit/studio-runtime.json). Cập nhật ghim sau khi workflow thư viện đã qua kiểm tra. Chỉ đổi series/start hoặc series/demo/start khi cần xuất một preview mới.

Với EP02–EP04, luồng ghép lại từ đồng hồ đã ghim chạy khi thay series/timing/start. Luồng này giữ nguyên bản phối đã có và chỉ dựng hình mới. Khi thư viện trên Actions hết hạn, dựng lại từ ZIP gốc 3.6.1 có checksum trong kit/runtime rồi áp dụng code đóng gói hiện hành.
