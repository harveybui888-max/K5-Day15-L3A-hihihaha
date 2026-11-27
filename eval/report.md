# Báo cáo đánh giá — lượt 1 → một cải tiến → lượt 2

> Điền ở guide bước 4.1. Lượt 1 trước **CP3 10:00 Thứ Bảy 28/11**, lượt 2 trước **CP4 14:30 Thứ Bảy 28/11**, cùng bộ câu thử, cùng cách chấm. Chấm ở rubric R5.
> Số lấy từ `python run.py score eval/run-1.csv` (và `run-2.csv`) sau khi điền cột `pass`. **Kết quả thấp ghi thật vẫn đủ điểm.**
> Không được: sửa chuẩn "đạt", bỏ câu thử trượt, sửa `expected` cho khớp output, sửa kết quả lượt đã chạy.

## 1. Kết quả

| Lượt | Run ID | Đạt / tổng | % | thuong | kho | tu_choi | So với chuẩn "đạt" |
|---|---|---|---|---|---|---|---|
| 1 | `run-1@20261127-192316` | 22/24 | 91,7% | 10/10 (100%) | 8/10 (80,0%) | 4/4 (100%) | chưa đạt (`kho` cần 100%) |
| 2 | | __/__ | | __/__ | __/__ | __/__ | đạt / chưa |

Kết quả từng câu: `eval/run-1.csv`, `eval/run-2.csv`. Trace: `traces/run-1.jsonl`, `traces/run-2.jsonl`.

## 2. Lỗi lượt 1 — gom thành nhóm có tên

| Nhóm lỗi | Số câu | Câu |
|---|---|---|
| Thông báo lý do chưa nêu rõ dị nguyên ngoài phạm vi dữ liệu (`pass = 0`) | 2 | B08, B20 |
| *(Tầng model — code fallback chặn kịp, output cuối `pass = 1`)* Model đề xuất vượt ngân sách vì quên phí giao / sát trần | 2 | B16, B19 |

**≥3 lỗi cụ thể:**

| Câu | Input | Output | Vì sao sai |
|---|---|---|---|
| B08 (`pass = 0`) | `{"budget":300000,"people":[{"avoid":["shellfish"]},{},{},{}]}` | `Menu mẫu thiếu món phù hợp cho ít nhất một người. Hãy đổi quán hoặc bổ sung dữ liệu món.` | Trả cùng thông báo chung như B07 (menu hết món sau lọc), không nêu rõ lý do thực tế là **chưa có dữ liệu dị nguyên `shellfish`** (hiện chỉ phủ `peanut`, `soy`). Người đặt dễ hiểu nhầm quán không có món không hải sản. |
| B20 (`pass = 0`) | `{"budget":400000,"people":[{"vegetarian":true,"avoid":["garlic","onion"]},{},{},{},{}]}` | `Menu mẫu thiếu món phù hợp cho ít nhất một người. Hãy đổi quán hoặc bổ sung dữ liệu món.` | Cùng nguyên nhân B08: không chỉ rõ menu chưa có dữ liệu `garlic`/`onion` (hành tỏi của người chay trường, P2), chỉ báo chung chung "thiếu món phù hợp". |
| B16 *(lỗi tầng model, output cuối `pass = 1` nhờ fallback)* | `{"budget":270000,"people":[{"vegetarian":true},{},{},{},{},{}]}` | Trace model: `{"items": ["bun-chay", ... ×6]}` → 285.000 đ (gồm 15k ship); code đổi sang 6× `bun-dau-phong` = 267.000 đ | Model `gemini-3.6-flash` chọn 6× 45.000 = 270.000 đ đúng bằng ngân sách nhưng **quên cộng 15.000 đ phí giao** (vượt 15.000 đ). Output cuối đạt chỉ nhờ code guardrail rơi về giỏ rẻ nhất. |
| B19 *(lỗi tầng model, output cuối `pass = 1` nhờ fallback)* | `{"budget":250000,"people":[{"vegetarian":true,"avoid":["peanut"]},{},{},{},{}]}` | Trace model: `["bun-chay", "com-ga" ×4]` → 252.000 đ (gồm 15k ship); code đổi sang `bun-chay` + 4× `bun-dau-phong` = 228.000 đ | Model cộng nhầm tổng gồm phí giao (45k + 4×48k + 15k = 252.000 > 250.000, vượt 2.000 đ). Code fallback chặn kịp nhưng làm cả 4 người còn lại nhận `bun-dau-phong` trong khi người 1 dị ứng đậu phộng. |

## 3. Một lần cải tiến

- Nhắm vào nhóm lỗi: __ — vì sao là nhóm **đau nhất với người dùng**: __
- Đã sửa gì (có thể vài thay đổi cùng nhắm nhóm lỗi đó): __
- Kết quả: nhóm lỗi đó __/__ → __/__ · tổng __% → __%
- Câu nào **tệ đi** sau khi sửa: __

## 4. Còn lại

- Lỗi chưa sửa + nguy hiểm thế nào: __
- Nếu có thêm 1 tuần: __
