# Phương pháp chọn mẫu thu thập Review công khai (Sampling Methodology)

> Tài liệu này được lập **TRƯỚC** khi tiến hành cào dữ liệu và phân tích, nhằm đảm bảo tính khách quan, có thể tái lập và tuân thủ chặt chẽ tiêu chuẩn nghiên cứu khoa học của bài lab.

## 1. Mục tiêu và Đối tượng nghiên cứu
- **Mục tiêu:** Thu thập dữ liệu đánh giá công khai của người dùng trên nền tảng phân phối ứng dụng di động để tìm bằng chứng thực tế về các hành vi, khó khăn, và điểm đau (pain points) khi đặt đồ ăn, đặc biệt xoay quanh bài toán: đặt đơn nhóm, ràng buộc ăn kiêng/dị ứng/chay, sai món do quán bỏ sót ghi chú, và chi phí phát sinh/phí ship.
- **Đối tượng nghiên cứu:** Các bài đánh giá (user reviews) bằng tiếng Việt trên Google Play Store tại thị trường Việt Nam (`country='vn'`, `lang='vi'`).
- **Đơn vị phân tích (Unit of Analysis):** Một bài review độc lập của một người dùng.

## 2. Ứng dụng mục tiêu (Target Applications)
Theo báo cáo thị trường Momentum Works 2025, GrabFood và ShopeeFood chiếm tới 96% thị phần giao đồ ăn tại Việt Nam. Do đó, các ứng dụng mục tiêu được chọn gồm:

| Ứng dụng | App ID (Package ID) trên Google Play | Lý do lựa chọn |
|---|---|---|
| **Grab** | `com.grabtaxi.passenger` | Nền tảng chiếm 48% thị phần giao đồ ăn tại VN, có tính năng đặt đơn nhóm (Group Order). |
| **Shopee** | `com.shopee.vn` | Ứng dụng mẹ tích hợp dịch vụ ShopeeFood (ShopeeFood chiếm 48% thị phần tại VN). |
| **ShopeeFood (Now)** | `com.deliverynow` | Ứng dụng độc lập tiền thân của ShopeeFood / Shopee Driver / Shopee Merchant (nếu còn nhận review). |

## 3. Tiêu chí chọn mẫu (Sampling Criteria)
- **Thị trường / Ngôn ngữ:** Việt Nam (`gl='vn'`), Tiếng Việt (`hl='vi'`).
- **Thứ tự sắp xếp (Sorting):** Sắp xếp theo thời gian mới nhất trước (`Sort.NEWEST`) nhằm phản ánh trải nghiệm dịch vụ hiện tại.
- **Khoảng thời gian:** Ưu tiên trong vòng 6 tháng gần nhất tính từ ngày thu thập (Tháng 5/2026 – Tháng 11/2026).
- **Quy mô mẫu mục tiêu (Sample Size):**
  - Mục tiêu ban đầu: ~100 review hợp lệ trên mỗi ứng dụng (tổng cộng ~200 – 300 review).
  - Chạy thử nghiệm (dry-run): 10 – 20 review mỗi app để kiểm tra tính toàn vẹn của pipeline.
  - Trường hợp ứng dụng bị hạn chế phân trang hoặc chặn rate limit: lấy tối đa số review hợp lệ cào được và ghi chú rõ ràng lý do.
- **Phân bố đánh giá (Rating distribution):** Lấy phân bố tự nhiên (từ 1 đến 5 sao) trả về từ Google Play theo thứ tự thời gian. **Tuyệt đối không chỉ lọc riêng review 1 sao** để tránh sai lệch kết quả (selection bias).
- **Tiêu chí loại trừ (Exclusion Criteria)** — *chỉ là đề xuất ban đầu, KHÔNG áp dụng ở lần chạy chính thức để giữ nguyên mẫu số N=300:*
  - Review có nội dung rỗng hoặc chỉ có emoji / ký tự vô nghĩa.
  - Review không phải bằng tiếng Việt (sử dụng thư viện nhận diện ngôn ngữ).
  - Review trùng lặp nội dung hoàn toàn từ cùng một nguồn.
  - Review không chứa thông tin trải nghiệm (quá ngắn < 3 từ như "tốt", "ok", "app tệ").
  - *Trạng thái thực tế:* `scripts/process_reviews.py` chạy chính thức không loại bỏ review nào — cả 300 review cào được đều được gán nhãn và tính vào N, kể cả review ngắn/vô nghĩa (vd "tót" `GP-NOW-0095`, "ok le" `GP-GRAB-0047`). Hệ quả: các % trên N=300 bị review vô nghĩa pha loãng như nhau ở mọi biến nên so sánh tương đối giữa các biến vẫn hợp lệ; hạn chế này đã ghi ở `data-mining.md` §5.

## 4. Quy tắc đạo đức dữ liệu & Ẩn danh (Privacy & Compliance)
- Tuân thủ quy định tại `AGENTS.md`:
  - Ẩn danh toàn bộ tên người dùng (user name), ảnh đại diện (user image), và bất kỳ thông tin nhận dạng cá nhân nào (PII).
  - Gán mã định danh duy nhất cho từng review: `GP-GRAB-xxxx`, `GP-SHOPEE-xxxx`.
  - Dữ liệu lưu trữ phục vụ tái lập nghiên cứu tại `evidence/reviews_raw.csv` và `evidence/reviews_cleaned.csv`.

## 5. Phương pháp đếm và Tiêu chí phân loại (Định nghĩa TRƯỚC khi đếm)
Mỗi review sau khi làm sạch sẽ được gán nhãn nhị phân (0 hoặc 1) dựa trên các định nghĩa sau:
1. `is_group_order`: Review nhắc đến hành vi đặt cho nhiều người, đặt nhóm, đi ăn cùng bạn bè/đồng nghiệp (`đặt nhóm`, `đặt chung`, `đặt hộ`, `nhiều người`, `cả nhóm`, `group order`).
2. `has_dietary_or_allergy_issue`: Review phản ánh vấn đề ăn kiêng, ăn chay, dị ứng thực phẩm, kiêng cữ nguyên liệu (`dị ứng`, `ăn chay`, `đồ chay`, `đậu phộng`, `hải sản`, `kiêng`, `không ăn được`).
3. `has_wrong_item_or_note_ignored`: Review phản ánh việc nhận sai món, thiếu món, hoặc quán/tài xế không đọc/bỏ qua ghi chú (note) của khách (`sai món`, `thiếu món`, `nhầm món`, `ghi chú`, `note`, `không đọc note`).
4. `has_fee_or_budget_issue`: Review phàn nàn về chi phí, phí ship, phụ phí dịch vụ, giá tăng vọt làm vượt ngân sách (`phí ship`, `tiền ship`, `phụ phí`, `phí dịch vụ`, `đắt`, `đội giá`, `tính sai tiền`).
5. `has_core_pain`: Gặp ít nhất 1 trong 3 vấn đề cốt lõi của bài toán đặt đồ ăn (ăn kiêng/dị ứng, sai món/sót note, chi phí/phí ship).

- **Mẫu số (N):** Tổng số review hợp lệ sau khi làm sạch của từng app hoặc của toàn bộ tập dữ liệu.
- **Tỷ lệ (%):** `x / N * 100%`.
