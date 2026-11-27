# Đào data — cách đếm và kết quả

> Điền ở guide bước 1.2. Ôn lại: ngày 2, ngày 6 · lab ngày 2, lab ngày 6.
> Người khác chạy lại theo các link và công thức dưới đây phải ra cùng số.

## 1. Cách đếm — viết TRƯỚC khi chạy

- Data dùng: hai lớp.
  - **(a) Số liệu + bài viết công khai có nguồn** (tìm qua web, xem ngày 27/11/2026, link ở mục 4) — đã có, dùng làm bằng chứng bối cảnh.
  - **(b) KẾ HOẠCH gắn nhãn review Google Play (nhóm tự chạy):** 30 review mới nhất của app ShopeeFood trên Google Play, mọi mức sao, tiếng Việt, từ 01/09/2026 đến 27/11/2026. Ai gắn nhãn thì ghi tên ở mục 3.
- Đếm gì: review có nhắc (1) thiếu món/sai món, (2) khiếu nại nhiều lượt/mệt, (3) ràng buộc ăn uống chay/dị ứng không được hỗ trợ lúc đặt, (4) khác/không liên quan — mỗi review gán MỘT nhãn chính theo định nghĩa trên.
- **Mẫu số là gì:** tổng số review đã đọc và gắn nhãn (kể cả review không liên quan), dự kiến N = 30.
- Script / công thức: bảng Sheets cột `nguồn · ngày · số sao · trích ≤2 câu · nhãn`, đếm bằng `COUNTIF(cột nhãn, nhãn_i)`. Chép bảng đã ẩn danh vào `evidence/survey/` hoặc file đếm ở đây.

## 2. Đọc trước, đếm sau

Đã đọc các nguồn công khai ở mục 4 (bài viết, trang trợ giúp, thảo luận nhóm công khai). Các kiểu hành vi thấy được trước khi định nghĩa nhãn:
- Khách phát hiện thiếu/sai món **sau khi nhận** rồi mới khiếu nại qua app (luồng trä giúp ShopeeFood: trong 12 tiếng).
- Quán bị hậu quả: khiếu nại nhiều → giảm rating, có nguy cơ bị khóa app; quán không sửa được đánh giá 1 sao.
- Người ăn chay phải dùng app chuyên biệt nước ngoài thay vì app giao đồ ăn phổ thông; tư vấn nhà hàng khuyến nghị ghi rõ dị ứng trên menu online — tức khoảng trống này bị thừa nhận là có thật.

## 3. Kết quả

| Đếm gì | x / N | % | Ghi chú |
|---|---|---|---|
| Chi tiêu giao đồ ăn VN 2025 (GMV) | 2,1 tỷ USD | +19% so 2024 | Momentum Works, dẫn lại theo VnExpress, xem 27/11/2026 |
| Người Việt dùng dịch vụ giao đồ ăn | 83% (2022) | — | Khảo sát Q&Me 2022, dẫn lại theo báo cáo tổng hợp thị trường |
| Gắn nhãn 30 review Google Play — thiếu/sai món | __ / 30 | __ | nhóm tự chạy theo mục 1 |
| Gắn nhãn — ràng buộc chay/dị ứng | __ / 30 | __ | nhóm tự chạy |

Ghi dạng "x/N (y%)". "Nhiều bạn…" không phải số.

## 4. ≥5 ví dụ cụ thể (nguồn công khai, xem 27/11/2026, không ghi tên người viết)

1. Trang trợ giúp ShopeeFood *"Làm thế nào khi đơn hàng bị thiếu/sai món?"* — chỉ tiếp nhận khiếu nại trong vòng 12 tiếng kể từ khi đơn hoàn tất → khách phải tự phát hiện và tự báo: https://help.cs.shopeefood.vn/portal/102/article/76251
2. Thảo luận nhóm tài xế ShopeeFood (công khai): *"Bị khách báo giao thiếu đồ ăn thì phải làm sao để không bị khóa app?"* — quán thiếu món → khiếu nại → nguy cơ khóa app: https://www.facebook.com/groups/1009458512867274/posts/1966446267168489
3. Thảo luận nhóm người bán online (công khai): khách đánh 1 sao vì thiếu bánh tráng, quán hỏi cách xóa đánh giá vì sửa không được: https://www.facebook.com/groups/881621835206943/posts/24348578494751280
4. Bài chia sẻ của người mua: khiếu nại shop giao thiếu bánh bao trên ShopeeFood, sau khiếu nại mới được bồi thường — luồng đi qua trợ lý: https://www.facebook.com/khanhlp0209/posts/24176483861935857
5. Vietcetera *"4 ứng dụng cho người ăn thuần chay"* — người ăn chay VN phải dùng app chuyên biệt nước ngoài (lọc chay, dị ứng) vì app đặt đồ ăn phổ thông chưa có mục lọc này: https://vietcetera.com/vn/4-ung-dung-cho-nguoi-an-thuan-chay
6. Dreamer Marketing *"Đặt món online cho nhà hàng: 12 điều cần biết"* — tư vấn nhà hàng nên ghi rõ thông tin dị ứng và độ cay trên menu online, xác nhận menu online thường thiếu thông tin này: https://dreamermarketingusa.com/dat-mon-online-cho-nha-hang
7. 24h.com.vn *"Cách lấy lại tiền khi shipper GrabFood giao sai, thiếu đồ ăn"* — phải chụp ảnh, báo cáo từng bước trên app → luồng khiếu nại thủ công nhiều bước: https://www.24h.com.vn/cong-nghe-thong-tin/cach-lay-lai-tien-khi-shipper-giao-thieu-do-an-dat-qua-grabfood-c55a1158472.html
8. Trang trợ giúp Grab *"Đơn hàng GrabMart bị thiếu món hoặc sai món"* — quy trình báo cáo sau khi nhận hàng: https://help.grab.com/passenger/vi-vn/4406943245081

## 5. Giới hạn của data

- **ĐÃ LOẠI cố tình:** tài liệu Scribd *"QM - Lư Thị Mỹ Hạ"* (~200 khiếu nại/tháng, trong đó 57 thiếu/sai món) và các luận văn trên Studocu — đó là dữ liệu **GIẢ LẬP** của sinh viên, luật đề cấm dùng dữ liệu giả lập làm bằng chứng.
- Kết quả tìm web không phải mẫu ngẫu nhiên đại diện; người viết review/bài chia sẻ thường là người đang bực → nghiêng về phàn nàn; số thị trường (GMV 2,1 tỷ USD) là chi tiêu, không nói được có bao nhiêu lần đặt nhóm có ràng buộc.
- Data cho biết người ta **làm gì** (khiếu nại sau khi sai), không cho biết **vì sao chưa có gì hỗ trợ lúc đặt**.
→ Kiểm lại bằng: **khảo sát ≥20 bạn trong lớp (nguồn chính)** và **phỏng vấn 3 người hay đặt hộ (nguồn kiểm)** — xem `evidence/survey/questions.md`, `evidence/interviews/cau-hoi-phong-van.md`.
