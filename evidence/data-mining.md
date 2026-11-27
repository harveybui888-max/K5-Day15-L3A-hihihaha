# Đào data — cách đếm và kết quả

> Điền ở guide bước 1.2. Ôn lại: ngày 2, ngày 6 · lab ngày 2, lab ngày 6.
> Tài liệu tổng hợp bằng chứng từ việc đào dữ liệu đánh giá công khai (Public Review Data Mining) cho Track D (D2: Đặt đơn nhóm có ràng buộc ăn uống).
> Người khác có thể kiểm chứng lại toàn bộ kết quả bằng lệnh:
> `python evidence/count_reviews.py` hoặc `python scripts/process_reviews.py`

## 1. Cách đếm — viết TRƯỚC khi chạy (Tham chiếu: `evidence/sampling-methodology.md`)

- **Data dùng: kết hợp hai lớp dữ liệu.**
  1. **(a) Số liệu + bài viết công khai có nguồn** (tìm qua web, xem ngày 27/11/2026):
     - Báo cáo *Momentum Works 2025* (trích qua VnExpress): Thị trường giao đồ ăn Việt Nam đạt **2,1 tỷ USD** (tăng 19% so với 2024), trong đó **GrabFood chiếm 48%** và **ShopeeFood chiếm 48%** thị phần (song mã chiếm 96%).
     - Khảo sát Q&Me: 83% người dùng tại các đô thị sử dụng dịch vụ giao đồ ăn trực tuyến.
     - 8 bài viết, thảo luận nhóm tài xế/người bán công khai và trang trợ giúp của Grab, ShopeeFood (xem chi tiết mục 4b).
  2. **(b) Dữ liệu review công khai Google Play do nhóm cào thực tế:**
     - Review tiếng Việt trên Google Play Store tại Việt Nam (`country='vn'`, `lang='vi'`) của 3 ứng dụng: **Grab** (`com.grabtaxi.passenger`), **Shopee** (`com.shopee.vn`), và **ShopeeFood (Now)** (`com.deliverynow`).
     - Thu thập trong cửa sổ **26–27/11/2026** — review mới nhất trong mẫu có ngày 26/11/2026 nên lần cào không thể sớm hơn ngày đó; script không ghi mốc giờ chạy nên thời điểm hoàn tất chính xác không truy vết được (xem mục 5, điểm 4). Sắp xếp mới nhất (`Sort.NEWEST`), lấy phân bố tự nhiên 1–5 sao.
- **Quy mô mẫu & Mẫu số (N):**
  - Đã cào và **gán nhãn trọn vẹn TOÀN BỘ 300 review** (mỗi app đúng 100 review) lưu tại `evidence/reviews_cleaned.csv` và `evidence/reviews_sample.csv`.
  - Mẫu số: **$N = 300$** (Grab: 100, Shopee: 100, ShopeeFood: 100).
- **Đếm gì:**
  - `mentions_food_order`: Nhắc trực tiếp tới dịch vụ ăn uống, đặt món, quán ăn, giao thức ăn.
  - `is_group_order`: Nhắc tới đặt nhóm, đặt hộ, đặt cho bạn bè, đi chung, ghép đơn.
  - `has_dietary_or_allergy_issue`: Phản ánh ràng buộc ăn kiêng, ăn chay, dị ứng, kiêng cữ nguyên liệu.
  - `has_wrong_item_or_note_ignored`: Giao sai món, quán giao không đúng, shop tự hủy, không đọc ghi chú (note).
  - `has_fee_or_budget_issue`: Vướng phí ship, phụ phí, đội giá thanh toán, voucher ảo.
  - `has_core_pain`: Gặp ít nhất 1 trong 3 vấn đề cốt lõi (dị ứng/chay OR sai món/sót note OR phí ship/đội giá).
- **Script chạy lại:**
  ```bash
  python evidence/count_reviews.py
  ```

## 2. Đọc trước, đếm sau

Từ điển cột của `evidence/reviews_cleaned.csv`:
- `review_id`: Mã ẩn danh (`GP-GRAB-xxxx`, `GP-SHOPEE-xxxx`, `GP-NOW-xxxx`).
- `platform`: `Google Play`.
- `app_name`: Tên ứng dụng (`Grab`, `Shopee`, `ShopeeFood (Now)`).
- `rating`: Số sao đánh giá (`1`–`5`).
- `date`: Ngày đăng review (`YYYY-MM-DD`).
- `review_text`: Nội dung nguyên văn (đã ẩn danh toàn bộ tên người dùng).
- Các cột nhãn (`0`/`1`): `mentions_food_order`, `is_group_order`, `has_dietary_or_allergy_issue`, `has_wrong_item_or_note_ignored`, `has_fee_or_budget_issue`, `has_core_pain`.

Đã đọc các nguồn công khai và 20 dòng đầu của từng app trước khi tổng hợp số liệu. Các *kiểu* hành vi thấy được:
- Khách phát hiện thiếu/sai món **sau khi nhận** rồi mới khiếu nại qua app (luồng trợ giúp ShopeeFood: trong 12 tiếng).
- Quán bị hậu quả nặng: khiếu nại nhiều $\rightarrow$ giảm rating, nguy cơ bị khóa app; quán không sửa được đánh giá 1 sao.
- Người ăn chay phải dùng app chuyên biệt nước ngoài thay vì app giao đồ ăn phổ thông; tư vấn nhà hàng khuyến nghị ghi rõ dị ứng trên menu online.
- Trên Grab & ShopeeFood: Review phân cực (khen tài xế hoặc khiếu nại cước phí, chatbot hỗ trợ không giải quyết được, tài xế ghép nhiều đơn khiến đồ ăn nguội/chảy hộp nhựa, và phí ship tăng cao).
- Đặt nhóm và phí ship: Người dùng phản ánh app yêu cầu đơn hàng phải trên 100k mới cho mã freeship, gây khó khăn cho người ăn một mình hoặc nhóm ít người.

## 3. Kết quả

### 3a. Số liệu bối cảnh thị trường có nguồn xác thực

| Chỉ số thị trường | Giá trị | Ý nghĩa | Nguồn |
|---|---|---|---|
| Chi tiêu giao đồ ăn VN 2025 (GMV) | **2,1 tỷ USD** | Tăng +19% so với 2024 | Momentum Works (VnExpress, 2025) |
| Thị phần GrabFood & ShopeeFood | **96%** | Grab 48%, ShopeeFood 48% (thế song mã) | Momentum Works (VnExpress, 2025) |
| Tỷ lệ người Việt dùng giao đồ ăn | **83%** | Thói quen phổ biến tại đô thị | Khảo sát Q&Me |

### 3b. Phân bố số sao trên toàn bộ 300 review ($N = 300$)

| Mức đánh giá | Số lượng (x) | Tỷ lệ (%) | Phân tích |
|---|---|---|---|
| **1 sao (1★)** | 106 / 300 | **35.3%** | Tỷ lệ khiếu nại chất lượng dịch vụ, phí ship, hủy đơn |
| **2 sao (2★)** | 18 / 300 | **6.0%** | Khách hàng không hài lòng về chính sách giá, voucher |
| **3 sao (3★)** | 7 / 300 | **2.3%** | Trung tính, phản hồi về lỗi ứng dụng hoặc lag |
| **4 sao (4★)** | 13 / 300 | **4.3%** | Hài lòng cơ bản nhưng góp ý về tốc độ giao hàng |
| **5 sao (5★)** | 156 / 300 | **52.0%** | Đánh giá tốt về tài xế và sự tiện lợi |

### 3c. Kết quả đếm các biến nghiên cứu ($N = 300$)

| Biến nghiên cứu | x / N | % | Ghi chú |
|---|---|---|---|
| **Có đề cập trực tiếp đến đặt đồ ăn / quán ăn** | **18 / 300** | **6.0%** | Xuất hiện ở Grab (9%) và ShopeeFood (9%) |
| **Nhắc tới đặt nhóm / đặt nhiều người** | **5 / 300** | **1.7%** | Đặt cho bạn bè, đi chung, ghép đơn |
| **Ràng buộc dị ứng / ăn chay / kiêng cữ** | **0 / 300** | **0.0%** | Người dùng hiếm khi phản ánh ăn kiêng trên review app |
| **Giao sai món / shop giao không đúng / tự ý hủy** | **4 / 300** | **1.3%** | Giao nhầm hàng, shop hết món tự đổi, ép nhận |
| **Vướng phí ship / phụ phí / đội giá thanh toán** | **12 / 300** | **4.0%** | Phí giao đắt, giá đẩy cao, voucher không dùng được |
| **Gặp ít nhất 1 trong 3 pain cốt lõi của bài toán** | **15 / 300** | **5.0%** | Riêng trên **ShopeeFood (Now)** tỷ lệ là **6/100 (6.0%)** |

## 4. Bằng chứng thực tế & Ví dụ cụ thể

### 4a. ≥5 ví dụ cụ thể từ review cào thực tế (mã dòng ẩn danh)

1. **[GP-GRAB-0090]** Grab (2★, 2026-11-22) — *Phí ship & Rào cản nhóm*:
   > *"dùng đc 2,3 tháng là app ko cho 1 cái mã giảm giá, miễn phí ship nào. Toàn pk đặt trên 100k ms có mã, bất tiện cho những ai ở một mk, ít bạn bè ở gần"*
2. **[GP-NOW-0052]** ShopeeFood (Now) (1★, 2026-11-19) — *Sai món & Ép nhận*:
   > *"quá tệ, shop không có hàng vẫn giao loại ko đúng, ko cho hủy đơn, ép người mua nhận hàng, quá gian dối"*
3. **[GP-NOW-0089]** ShopeeFood (Now) (1★, 2026-11-18) — *Chi phí / Phí ship*:
   > *"phí giao cắn quá cao"*
4. **[GP-GRAB-0010]** Grab (1★, 2026-11-26) — *Đội giá & Thời gian*:
   > *"App càng ngày càng tệ, nặng máy và hay văng ra ngoài, đặt xe toàn báo lỗi. Tệ, quá tệ, giao đồ ăn quá lâu. giá đẩy cao hơn mấy app đồ ăn khác"*
5. **[GP-SHOPEE-0003]** Shopee (1★, 2026-11-26) — *Đội ngân sách lúc thanh toán*:
   > *"để giá thấp xong bấm vào mua vẫn giá thấp r đến lúc thanh toán thì giá lại cao???? là sao nữa shopee ơi? để giá 1 đằng nhưng thanh toán 1 nẻo hả?"*
6. **[GP-NOW-0017]** ShopeeFood (Now) (5★, 2026-11-24) — *Rào cản tính năng đặt nhiều*:
   > *"ok nhưng đặt không được nhiều đơn cùng lúc"*

### 4b. Các bài viết, nguồn công khai bổ trợ (xem ngày 27/11/2026)

1. Trang trợ giúp ShopeeFood *"Làm thế nào khi đơn hàng bị thiếu/sai món?"* — chỉ tiếp nhận khiếu nại trong vòng 12 tiếng kể từ khi đơn hoàn tất $\rightarrow$ khách phải tự phát hiện và tự báo: https://help.cs.shopeefood.vn/portal/102/article/76251
2. Thảo luận nhóm tài xế ShopeeFood (công khai): *"Bị khách báo giao thiếu đồ ăn thì phải làm sao để không bị khóa app?"* — quán thiếu món $\rightarrow$ khiếu nại $\rightarrow$ nguy cơ khóa app: https://www.facebook.com/groups/1009458512867274/posts/1966446267168489
3. Thảo luận nhóm người bán online (công khai): khách đánh 1 sao vì thiếu bánh tráng, quán hỏi cách xóa đánh giá vì sửa không được: https://www.facebook.com/groups/881621835206943/posts/24348578494751280
4. Bài chia sẻ của người mua: khiếu nại shop giao thiếu bánh bao trên ShopeeFood, sau khiếu nại mới được bồi thường: https://www.facebook.com/khanhlp0209/posts/24176483861935857
5. Vietcetera *"4 ứng dụng cho người ăn thuần chay"* — người ăn chay VN phải dùng app chuyên biệt nước ngoài (lọc chay, dị ứng) vì app đặt đồ ăn phổ thông chưa có mục lọc này: https://vietcetera.com/vn/4-ung-dung-cho-nguoi-an-thuan-chay
6. Dreamer Marketing *"Đặt món online cho nhà hàng: 12 điều cần biết"* — tư vấn nhà hàng nên ghi rõ thông tin dị ứng và độ cay trên menu online, xác nhận menu online thường thiếu thông tin này: https://dreamermarketingusa.com/dat-mon-online-cho-nha-hang
7. 24h.com.vn *"Cách lấy lại tiền khi shipper GrabFood giao sai, thiếu đồ ăn"* — phải chụp ảnh, báo cáo từng bước trên app $\rightarrow$ luồng khiếu nại thủ công nhiều bước: https://www.24h.com.vn/cong-nghe-thong-tin/cach-lay-lai-tien-khi-shipper-giao-thieu-do-an-dat-qua-grabfood-c55a1158472.html
8. Trang trợ giúp Grab *"Đơn hàng GrabMart bị thiếu món hoặc sai món"* — quy trình báo cáo sau khi nhận hàng: https://help.grab.com/passenger/vi-vn/4406943245081

## 5. Giới hạn của data & Định hướng đối chiếu

Data đào từ review công khai trên Google Play cho biết người dùng **phàn nàn điều gì về nền tảng/ứng dụng**, nhưng **chưa thể hiện đầy đủ toàn bộ hành vi vi tế của bài toán Track D2**:
1. **Selection Bias & Kênh phản ánh:** Review trên app store thường phản ánh các lỗi hạ tầng hệ thống (app lag, tài xế ghép đơn, tiền ship, mã giảm giá). Vấn đề "bạn trong nhóm bị dị ứng đậu phộng hoặc ăn chay" xảy ra ở khâu nội bộ nhóm bạn và ghi chú với quán ăn, người dùng hiếm khi lên kho ứng dụng Google Play để viết review về việc này (kết quả ghi nhận 0/300 review nhắc trực tiếp tới dị ứng thực phẩm).
2. **Thiếu ngữ cảnh người đặt hộ:** Review công khai không phân tách được ai là "trùm" đặt hộ cho cả nhóm 4–6 bạn sinh viên sau giờ học.
3. **Độ nhạy của từ khoá:** Nếu chỉ dựa trên review app, tỷ lệ gặp pain cốt lõi là 5.0% (15/300) đến 6.0% (trên ShopeeFood).
4. **Thứ tự thời gian giả thuyết ↔ data review:** cửa sổ cào 26–27/11 chồng lên giờ viết giả thuyết (15:05 ngày 27/11, commit `e33c81f`) — không loại trừ được nguyên liệu thô tồn tại trước khi viết giả thuyết. Mức đảm bảo hiện có: (i) `evidence/hypothesis.md` không bị sửa sau 15:05 (git log: thay đổi cuối lúc 15:05:27, kể từ đó không đụng đến); (ii) file data + bảng số đếm mới được đưa vào repo lúc 17:52 (commit `6213df0`) — sau giả thuyết; (iii) hai ngưỡng "Mình đúng nếu thấy" giữ nguyên khi khảo sát ra đúng 50,0% (từng gặp) và 25,0% (trong 2 tháng — KHÔNG ĐẠT), không có dấu hiệu hạ ngưỡng cho khớp.

$\rightarrow$ **Kết luận hành động:** Cần sử dụng kết quả phỏng vấn sâu ($N \ge 3$) tại `evidence/interviews/` và khảo sát trực tiếp sinh viên ($N \ge 20$) tại `evidence/survey/` để đo lường chính xác các vi phạm chay/dị ứng xảy ra trong nhóm chat và khâu chọn món thủ công.
