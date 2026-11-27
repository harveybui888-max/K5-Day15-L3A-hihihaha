# Khảo sát — bộ câu hỏi đã gửi

> Ngưỡng: **≥20 người ngoài nhóm, đúng người dùng** (người từng đặt hộ đồ ăn cho nhóm ≥4 người). Hỏi hành vi đã xảy ra, không hỏi "có thích không".
> Kênh gửi: form Google Form gửi nhóm lớp L3A + nhóm lớp khác, tối Thứ Sáu 27/11/2026 · phiếu đầu 17:18 · phiếu cuối 17:56 (GMT+7; bản xuất 18:40, n=25 — đủ ngưỡng ≥20 người đúng người dùng).
> Log từng câu trả lời (form không thu tên, email, SĐT — bản xuất không có cột nhận diện người trả lời) → `results.csv` cạnh file này.
> Số chính chạy lại được bằng lệnh: `python evidence/survey/count_survey.py`

## Câu hỏi thật của form (đúng theo cột trong `results.csv`)

| # | Câu hỏi | Kiểu trả lời (giá trị quan sát được) |
|---|---|---|
| 1 | Bạn là | Chọn một: Học viên L3A / học viên L3B / Khác |
| 2 | Trong 6 tháng qua, bạn đã đặt hộ nhóm ≥4 người chưa? | Có / Chưa (dừng ở đây) |
| 3 | Lần gần nhất bạn đặt hộ là khi nào? | Trong 7 ngày qua / 8–30 ngày trước / Trên 1 đến 2 tháng trước / Trên 2 đến 6 tháng trước / Không nhớ rõ |
| 4 | Lần đó có bao nhiêu người ăn? | Số |
| 5 | Lần đó có người ăn chay hoặc dị ứng không? | Có cả hai trường hợp / Chỉ có người dị ứng thực phẩm / Không có trường hợp nào / Không rõ |
| 6 | Lần đó bạn chọn món bằng cách nào? | Chọn nhiều: Hỏi từng người · Mỗi người tự chọn rồi mình gom đơn · Chọn theo kinh nghiệm |
| 7 | Nhóm từng gặp sự cố nào khi đặt hộ? | Chọn nhiều: chay/dị ứng nhận món không ăn được · thiếu món · sai món · vượt ngân sách vì quên phí ship · phải hủy đặt lại · (tự ghi thêm, vd "quên không bảo không hành") |
| 8 | Chuyện đó xử lý mất bao lâu? | Tự ghi (số phút hoặc "không cần xử lý gì") |
| 9 | Điều gì khó chịu nhất khi phải đặt hộ cho cả nhóm? | Đoạn văn |

Ghi chú: câu 10 (để lại liên hệ tuỳ chọn) không được đưa vào form — bản xuất chỉ có 9 câu + dấu thời gian.

## Sự khác so với bản thiết kế ban đầu

- Câu 2 hỏi "đã từng chưa" (Có/Chưa) thay vì mức tần suất 1–2 / 3–5 / trên 5 lần như bản thảo → không đếm được tần suất đặt/tháng từ khảo sát.
- Câu 7 hỏi "từng gặp" (mọi lúc) chứ không hỏi mốc thời gian của sự cố → khi kiểm điều kiện "trong 2 tháng qua" của giả thuyết chỉ ước lượng được qua mốc lần đặt gần nhất (câu 3).

Không thu tên, email, mã học viên trong form.

- Số chính + ≥3 câu trả lời nguyên văn → chép vào `evidence/summary.md` mục 2–3.
- Giả thuyết cần kiểm (`evidence/hypothesis.md`): ≥10/20 từng đặt hộ ≥4 người, và ≥50% trong số đó có ≥1 lần trong 2 tháng qua sai món (vi phạm chay/dị ứng) hoặc vượt ngân sách vì quên phí ship.
