# Danh mục sản xuất 3.4.0

Chọn đạo cụ theo chức năng của câu thoại. Ví dụ, chiếc điện thoại báo cuộc gọi và máy quét mã biến nhầm lẫn thành trò đùa. Cắt bỏ vật nếu nó làm người xem bỏ lỡ câu chốt.

## 26 loại đạo cụ và 60 mã biến thể

Ghép tên và biến thể bằng dấu gạch chéo, ví dụ `phone/USA`. Viết đúng chữ hoa và chữ thường. Nhiều biến thể dùng chung hình cơ sở với nhãn hoặc chuyển động riêng.

| Nhóm | Tên | Biến thể |
|---|---|---|
| Dấu hiệu quốc gia | `leaf` | `Canada` |
| Dấu hiệu quốc gia | `beret` | `France` |
| Dấu hiệu quốc gia | `medal` | `gold` |
| Dấu hiệu quốc gia | `sombrero` | `Mexico` |
| Đời sống | `sandwich` | `barcode`, `lunch` |
| Đời sống | `clock` | `4pm`, `day`, `deadline`, `zones` |
| Đời sống | `garage` | `open` |
| Đời sống | `photo` | `drop`, `home` |
| Đời sống | `shirt` | `striped` |
| Đời sống | `music` | `notes` |
| Đời sống | `lid` | `pop` |
| Kinh tế | `bank_card` | `checkout`, `deposit`, `province`, `shipping` |
| Kinh tế | `parcel` | `Poland`, `Texas`, `sing` |
| Kinh tế | `receipt` | `Texas`, `barcode`, `help` |
| Nghề nghiệp | `clipboard` | `mini`, `plan`, `register`, `ticket` |
| Nghề nghiệp | `document` | `blank`, `flip`, `resign`, `returns`, `signed` |
| Nghề nghiệp | `microphone` | `left`, `right`, `small` |
| Nghề nghiệp | `truck` | `Texas` |
| Nghề nghiệp | `awning` | `cafe` |
| Nghề nghiệp | `globe` | `world` |
| Nghề nghiệp | `pencil` | `write` |
| Nghề nghiệp | `ruler` | `measure` |
| Quân sự | `submarine` | `dive` |
| Công nghệ | `phone` | `Poland`, `USA`, `line2`, `missed`, `wake` |
| Công nghệ | `console` | `accept`, `admin`, `close`, `error`, `hold`, `land`, `reject`, `type`, `undo`, `vote` |
| Công nghệ | `scanner` | `laser` |

Có thể lọc theo quốc gia đã gán nhãn. Các vật còn lại dùng chung giữa nhiều vai.

- **Canada** · leaf/Canada
- **France** · beret/France, shirt/striped
- **Mexico** · sombrero/Mexico
- **Poland** · parcel/Poland
- **USA** · parcel/Texas, phone/USA, receipt/Texas, truck/Texas

## 13 vai của EP01

Đây là lựa chọn diễn xuất cho các vai hư cấu của phim. Nhịp nhấn có thể thay đổi theo dấu câu, tiếng thì thầm và sự kiện. Độ trễ thực tế được rút ngắn đối với câu ngắn.

| Vai | Mã | Nét mặt | Nhấn | Nghe | Trễ (giây) |
|---|---|---|---|---|---:|
| USA | U | smile | power | recoil | 0.39 |
| Canada | C | innocent | bounce | nod | 0.56 |
| Mexico | M | knowing | hop | lean | 0.35 |
| UK | B | dry | nod | lean | 0.68 |
| France | F | smile | snap | reply | 0.45 |
| Germany | G | dry | reply | nod | 0.49 |
| Poland | P | knowing | hop | snap | 0.32 |
| Russia | R | stern | lean | nod | 0.71 |
| Belarus | Y | nervous | reply | recoil | 0.52 |
| China | X | dry | snap | lean | 0.59 |
| North Korea | K | stern | slam | recoil | 0.31 |
| South Korea | D | nervous | bounce | reply | 0.41 |
| Japan | J | smile | reply | hop | 0.38 |

## Từ kịch bản đến dự án

Giải nén ZIP, giữ thư mục ẩn .agents và chạy lệnh sau ở thư mục gốc của bản giải nén.

```sh
python NightDesk/new_episode.py Script.md EP02
```

Kịch bản dùng tiêu đề chương bắt đầu bằng `## ` và từng dòng dạng `Canada: [quietly] Where is it?`. Xem [hướng dẫn](../kit/UPDATE-3.4.0.txt). Công cụ dừng nếu thư mục đã tồn tại hoặc vai chưa có hồ sơ. Giọng, bố cục và các sự kiện lãnh thổ phải được duyệt riêng.
