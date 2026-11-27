# Tóm tắt mô phỏng simulate-1@20261128-022604

Do `python run.py simulate` sinh ra — không sửa tay. Chép bảng sang `cost/cost-estimate.md`.

| Persona | Số phiên mô phỏng | Lượt hỏi / phiên | Token vào / phiên | Token ra / phiên | Gọi model / phiên | Gọi công cụ / phiên |
|---|---:|---:|---:|---:|---:|---:|
| dung_it | 21 | 1 | 221 | 28 | 0.3 | 0.7 |
| dung_vua | 15 | 2 | 906 | 24 | 1.0 | 1.6 |
| dung_nhieu | 10 | 3 | 1263 | 36 | 1.7 | 2.6 |

Tỉ lệ đạt dùng để tính: 24/24 (100%) — lượt run-2@20261128-013247

- Tỉ lệ đạt lấy từ lượt nhóm chọn: eval/run-2.csv (--rate-from). ⚠️ Lượt này chạy bằng gemini-3.6-flash, mô phỏng đo trên gpt-4o-mini — khác model.

| Model (giá) | Chi phí / phiên | Chi phí / task thành công | Chi phí / câu hỏi đạt | Chi phí / tháng — thấp (300 người) | Chi phí / tháng — cơ sở (700 người) | Chi phí / tháng — cao (1.000 người) | Chi phí / người / tháng (cơ sở) |
|---|---:|---:|---:|---:|---:|---:|---:|
| gpt-4o-mini (vào 0.15 · ra 0.6 $/1M) | $0.00012 (≈ 3 ₫) | $0.00012 (≈ 3 ₫) | $0.000067 (≈ 2 ₫) | $0.2122 (≈ 5.478 ₫) | $0.4952 (≈ 12.781 ₫) | $0.7074 (≈ 18.259 ₫) | $0.00071 (≈ 18 ₫) |
| gemini-3.6-flash (vào 0.75 · ra 3.75 $/1M) | $0.00061 (≈ 16 ₫) | $0.00061 (≈ 16 ₫) | $0.00035 (≈ 9 ₫) | $1.10 (≈ 28.293 ₫) | $2.56 (≈ 66.016 ₫) | $3.65 (≈ 94.309 ₫) | $0.0037 (≈ 94 ₫) |
| gemini-3.1-flash-lite (vào 0.25 · ra 1.5 $/1M) | $0.00021 (≈ 5 ₫) | $0.00021 (≈ 5 ₫) | $0.00012 (≈ 3 ₫) | $0.3770 (≈ 9.732 ₫) | $0.8797 (≈ 22.708 ₫) | $1.26 (≈ 32.441 ₫) | $0.0013 (≈ 32 ₫) |

- Chi phí / task thành công = chi phí / phiên ÷ tỉ lệ đạt. Chi phí / câu hỏi đạt = chi phí / phiên ÷ số lượt hỏi trung bình mỗi phiên (1.8) ÷ tỉ lệ đạt — tỉ lệ đạt đo theo từng câu thử.
- Token đo trên model: gpt-4o-mini. Giá tính theo từng model trong bảng — model khác bộ tách token thì số token thật có thể lệch; ghi rõ "đo trên model X, tính giá model Y" trong cost/cost-estimate.md.
- Phiên lỗi (không tính vào trung bình): 4/50.
- Tỷ giá: 1 USD = 25.812.62 ₫ (https://open.er-api.com/v6/latest/USD · xem 28/11/2026).
