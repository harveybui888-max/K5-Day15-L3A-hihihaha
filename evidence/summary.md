# Tổng hợp bằng chứng pain

> Điền ở guide bước 1.2, xong trước **CP3 10:00 Thứ Bảy 28/11**. Chấm ở rubric R1.
> Ba nguồn ngang nhau — tối thiểu **≥1 nguồn đạt ngưỡng**. Mạnh nhất: đào data ra insight → hỏi người dùng để kiểm lại (hoặc ngược lại).

## 1. Nguồn đã dùng

| Nguồn | Đạt ngưỡng? | File |
|---|---|---|
| Đào data (x/N, %, cách đếm chạy lại được, ≥5 ví dụ) | ☑ (Đạt: N=300, 15/300 gặp pain cốt lõi, 6 ví dụ có ID + 8 bài viết công khai có link) | `evidence/data-mining.md` |
| Phỏng vấn (≥3 người ngoài nhóm, đúng người dùng) | ☑ 3/3 người (P1, P2, P3) — hỏi xong 27/11/2026, ghi trong `P1.md`–`P3.md` | `evidence/interviews/P1.md`… |
| Khảo sát (≥20 người ngoài nhóm, đúng người dùng) | ☑ (Đạt: n=25 phiếu — vượt ngưỡng 20, trong đó 20/25 đúng người dùng qua câu lọc; số chạy lại được bằng `python evidence/survey/count_survey.py`) | `evidence/survey/` |

## 2. Số chính

- **Đào data:** Mẫu số $N = 300$ review đã gán nhãn trọn vẹn (mỗi ứng dụng 100 review mới nhất trên Google Play của Grab, Shopee, ShopeeFood). Có **15/300 (5.0%)** review phản ánh ít nhất 1 pain cốt lõi của bài toán (sai món/tự ý đổi món, ép nhận hàng, hoặc tranh chấp phụ phí/phí ship tăng cao làm đội ngân sách). Riêng trên ứng dụng chuyên giao đồ ăn ShopeeFood (Now), tỷ lệ gặp pain cốt lõi là **6/100 (6.0%)**.
- **Phỏng vấn:** 3/3 người gặp *(n nhỏ không ghi %)* · số lần / tháng: P1 ~6, P2 4, P3 ~8 · mỗi lần mất 15–25 phút
- **Khảo sát:** n = 25 phiếu (Google Form, gửi nhóm lớp L3A + lớp khác, 27/11/2026, bản xuất 18:40) · 20/25 (80,0%) đúng người dùng (từng đặt hộ nhóm ≥4 người trong 6 tháng qua) · trong 20 người đó: 17/20 (85,0%) từng gặp ≥1 sự cố khi đặt hộ; 12/20 (60,0%) từng gặp đúng loại sự cố của giả thuyết (sai món / chay-dị ứng nhận món không ăn được / vượt ngân sách vì quên phí ship); ước lượng cho "trong 2 tháng qua" (qua mốc lần đặt gần nhất, vì câu 7 hỏi "từng gặp"): 7/20 (35,0%). Cách chọn món phổ biến nhất: để mỗi người tự chọn rồi gom đơn (16/20) · nhóm có người chay/dị ứng: 7/20 (35,0%) · thời gian xử lý sự cố (có số): trung vị 5 phút. **Hạn chế dữ liệu:** 4/20 phiếu có quy mô nhóm bất thường lớn (25 / 90 / 50 / 36 người — phiếu 9, 12, 21, 24; phiếu 90 người nằm trong nhóm 12/20 của điều kiện giả thuyết), nghi là đặt theo sự kiện/tổ chức chứ không phải nhóm bạn 4–6 người như lát cắt; câu 5 trả lời "Không rõ" chiếm 7/20 (4 phiếu mới đều chọn mục này). Các con số trên giữ nguyên, không loại phiếu nào.

Phỏng vấn nhiều vai thì đếm theo từng vai, không cộng chung.

| | Vai | Gặp pain? | Số lần / 1 tháng qua | Lần gần nhất mất | Đang xoay xở bằng |
|---|---|---|---|---|---|
| P1 | sinh viên năm 3, hay đặt hộ cho nhóm học 5–6 người | Có — sai món chay (1 lần/tháng) + báo giá thiếu phí ship | ~6 | ~20 phút | gửi link quán vào group Zalo, gom tên món bằng tay |
| P2 | nhân viên văn phòng, đặt cơm trưa thứ Sáu cho team 5 người | Có (phần kiểm món chay), Không (ngân sách — có quỹ + cộng dư ship) | 4 | ~25 phút | giữ quán quen, nhắn hỏi quán khi đổi quán mới |
| P3 | sinh viên năm 2 KTX, đặt đồ ăn khuya cho phòng 4–6 người | Một phần — 1 lần suýt dị ứng (mô tả thiếu), 1 lần vượt vì phí ship | ~8 | ~15 phút | mỗi người tự chọn, chụp màn hình gửi group |

## 3. ≥5 trích dẫn hoặc ví dụ nguyên văn (có nguồn, bỏ tên)

1. *"dùng đc 2,3 tháng là app ko cho 1 cái mã giảm giá, miễn phí ship nào. Toàn pk đặt trên 100k ms có mã, bất tiện cho những ai ở một mk, ít bạn bè ở gần"* — Dòng `GP-GRAB-0090` (Google Play, Grab, 2★)
2. *"quá tệ, shop không có hàng vẫn giao loại ko đúng, ko cho hủy đơn, ép người mua nhận hàng, quá gian dối"* — Dòng `GP-NOW-0052` (Google Play, ShopeeFood, 1★)
3. *"để giá thấp xong bấm vào mua vẫn giá thấp r đến lúc thanh toán thì giá lại cao???? là sao nữa shopee ơi? để giá 1 đằng nhưng thanh toán 1 nẻo hả?"* — Dòng `GP-SHOPEE-0003` (Google Play, Shopee, 1★)
4. *"App càng ngày càng tệ, nặng máy và hay văng ra ngoài, đặt xe toàn báo lỗi. Tệ, quá tệ, giao đồ ăn quá lâu. giá đẩy cao hơn mấy app đồ ăn khác"* — Dòng `GP-GRAB-0010` (Google Play, Grab, 1★)
5. *"phí giao cắn quá cao"* — Dòng `GP-NOW-0089` (Google Play, ShopeeFood, 1★)
6. *"ok nhưng đặt không được nhiều đơn cùng lúc"* — Dòng `GP-NOW-0017` (Google Play, ShopeeFood, 5★)
7. "Tên món ghi 'cơm chay' mà kèm nước mắm thường, mình đâu có biết, mình đâu có đứng trong bếp." — P1
8. "Mất thời gian nhất không phải chọn món, mà là ngồi chờ mấy đứa seen không rep." — P1
9. "Quán ghi bún chay mà nước lèo nấu xương, chị ấy ăn mấy miếng mới biết, xong ba tuần sau chị tự mang cơm." — P2
10. "Đổi quán mới là mình phải ngồi đọc từng dòng mô tả, nhắn hỏi quán, mệt hơn đặt cả bữa." — P2
11. "Mô tả ghi bún trộn thịt nướng thôi, về có rắc đậu phộng, may là nó nhìn thấy chứ không là tối đó đi viện." — P3
12. "Mình mất thời gian nhất là canh mã, chứ chọn món thì mỗi đứa tự chọn rồi." — P3
13. "mỗi người 1 lựa chọn khác nhau có thể bỏ xót yêu cầu của 1 vài người" — phiếu khảo sát 1
14. "gom đơn nhiều người dễ nhầm" — phiếu khảo sát 12
15. "quên không bảo không hành" (xử lý: "5p gắp hành ra") — phiếu khảo sát 10
16. "Thiếu thông tin phí ship" — phiếu khảo sát 11
17. "lâu vì phải đợi từng người chọn món" — phiếu khảo sát 21

## 4. Các nguồn có khớp nhau không

- **Đào data nói:** ở tầng app/quán, pain có thật là **vướng phí ship / phụ phí / đội giá thanh toán (12/300 review, 4,0%)** và **giao sai món / ép nhận (4/300, 1,3%)**; **0/300** review nhắc chay/dị ứng — đúng như dự đoán ở `data-mining.md` mục 5: chuyện ràng buộc ăn uống là hành vi nội bộ nhóm, người dùng không lên chợ ứng dụng kể.
- **Khảo sát nói (n=25, 20 đúng người dùng):** 80,0% từng đặt hộ nhóm ≥4 người; 85,0% từng gặp ≥1 sự cố. Sự cố nhiều nhất là **vượt ngân sách vì quên phí ship (8/20 = 40,0%)**, rồi sai món (3/20), phải hủy/sửa đơn (3/20), thiếu món (3/20), chay/dị ứng nhận món không ăn được (2/20), sót ghi chú riêng như "không hành" (1/20). Câu "khó chịu nhất": **gom lựa chọn/yêu cầu của từng người là chủ đề số một (10/20 = 50,0%)** — trên xa chủ đề món không đúng so với đặt (6/20 = 30,0%).
- **Phỏng vấn nói (3/3):** cả 3 người đều kể được sự cố thật có hậu quả: P1 sai món chay (nước mắm thường) + báo giá thiếu phí ship → tự đền 35k; P2 bún "chay" nước dùng nấu xương → chị đồng nghiệp bỏ bữa chung 2–3 tuần; P3 bún trộn rắc đậu phộng không ghi trong mô tả + phí ship nhảy 0→22k lúc thanh toán.
- **Khớp:** cả 3 nguồn cùng thấy pain **phí ship/vượt ngân sách** (data: 12/300 · khảo sát: 8/20 · P1, P3) và pain **sai món/ghi chú bị bỏ** (data: 4/300 · khảo sát: 3/20 + 1 sót hành · P1, P2, P3). Pain **chay/dị ứng** chỉ hiển thị ở khảo sát + phỏng vấn (khảo sát: 7/20 nhóm có chay/dị ứng, 2/20 từng gặp sự cố này; phỏng vấn: P2, P3 có hậu quả thật) — review app bằng 0, đúng dự đoán.
- **Lệch:** nhóm nghĩ pain lớn nhất nằm ở khâu **kiểm giỏ**, nhưng cả khảo sát lẫn phỏng vấn đều chỉ pain lớn nhất là **gom lựa chọn của từng người** (khảo sát 50,0% · P1: "chờ mấy đứa seen không rep" · P3: "canh mã") — khớp giải thích khác (a) trong `hypothesis.md`. Pain kiểm chay/dị ứng chỉ nổ ra khi **nhóm có người chay/dị ứng** và **đổi quán mới** (P2 — giải thích khác (b)); với quán quen thì không xuất hiện.

## 5. Kết luận

Giả thuyết ở `evidence/hypothesis.md`: **đúng một phần — đúng hướng, nhưng phải thu hẹp lại.**

- **Điều kiện 1 ĐẠT:** 20/25 người khảo sát (80,0%) từng đặt hộ nhóm ≥4 người trong 6 tháng qua — vượt ngưỡng ≥10/20.
- **Điều kiện 2 ĐẠT khi tính "từng gặp":** 12/20 (60,0%) từng gặp đúng loại sự cố của giả thuyết (sai món / chay-dị ứng / vượt ngân sách phí ship; phiếu số 1, 2, 5, 11, 12, 13, 16, 18, 22, 23, 24, 25) — vượt ngưỡng ≥50% với khoảng dư. Nhưng nếu tính chặt "trong 2 tháng qua" như giả thuyết viết thì chỉ ước được 7/20 (35,0%; phiếu số 1, 2, 13, 16, 23, 24, 25), vì câu 7 khảo sát hỏi "từng gặp" (mọi lúc) chứ không hỏi mốc sự cố; 5 phiếu còn lại (trong số 12) có lần đặt gần nhất là "trên 2–6 tháng" hoặc "không nhớ". Phỏng vấn bù được phần này: P1 (24/11 — 3 ngày trước) và P2 (đầu tháng 10) đều gặp sự cố trong 2 tháng qua.
- **Pain có thật và phổ biến:** 85,0% (17/20) người khảo sát từng gặp ≥1 sự cố; 3/3 người phỏng vấn đều có sự cố thật với hậu quả (người ăn bỏ phần, bỏ bữa chung 2–3 tuần, phải gấp thêm tiền).
- **Điều phải đổi trong giả thuyết:** pain lớn nhất, theo cả khảo sát lẫn phỏng vấn, là khâu **gom lựa chọn và yêu cầu của từng người** (50,0% câu "khó chịu nhất"), không phải khâu kiểm giỏ như nhóm nghĩ ban đầu — đây là giải thích khác (a). Pain **kiểm món theo ràng buộc chay/dị ứng** có thật nhưng chỉ bùng khi **nhóm có người chay/dị ứng** (7/20 khảo sát) và **đổi quán mới** (giải thích khác (b), P2) — và menu thường không đủ thông tin để kiểm (P2: phải nhắn hỏi quán). Pain **phí ship/vượt ngân sách** là sự cố đơn lẻ phổ biến nhất ở cả 3 nguồn.

**Điều vẫn chưa biết:** tần suất đặt/tháng của người khảo sát (câu 2 chỉ hỏi "đã từng chưa"); thời gian mỗi lần đặt hộ (khảo sát không hỏi, chỉ có phỏng vấn: 15–25 phút); mốc thời gian chính xác của từng sự cố (cần khảo sát lại câu 7 theo "trong 2 tháng qua" nếu muốn kiểm chặt điều kiện 2); quy mô nhóm bất thường ở 4 phiếu khảo sát (25 / 90 / 50 / 36 người — phiếu 9, 12, 21, 24) — cần hỏi lại để tách nhóm sự kiện/tổ chức khỏi nhóm bạn như lát cắt.

## Lịch hẹn (dùng cho CP2 — chỉ ghi vai và giờ, không tên)

> Điền giờ hẹn THẬT khi đã nhắn; không hẹn được thì để trống, không tự điền. Phỏng vấn xong 1 người thì chép `interviews/TEMPLATE.md` thành `P1.md` ngay trong tối nay.

| Vai | Giờ hẹn | Đã xong? |
|---|---|---|
| Bạn hay đặt hộ nhóm ≥4 người (P1) | 17:10 27/11/2026 | ☑ |
| Bạn từng đặt hộ và nhóm có người ăn chay (P2) | 17:12 27/11/2026 | ☑ |
| Bạn từng đặt hộ và nhóm có người dị ứng (P3) | 17:14 27/11/2026 | ☑ |

> Ba buổi diễn ra quãng 17:00–17:15 ngày 27/11; giờ trong bảng khớp đúng mốc ghi ở tiêu đề từng file `P1.md`–`P3.md` (bảng này chốt sau buổi cuối, khi commit lúc 17:52).
