# Hồ sơ đánh giá — một trang

> Điền ở guide bước 2.4 (mục 1–4, trước CP2) và 4.1 (mục 5–6, trước CP4). Ôn lại: ngày 9, ngày 14 · lab ngày 9. Chấm ở rubric R4, R5.
> Người ngoài nhóm đọc trang này phải hiểu được: nhóm đo cái gì, bằng gì, ra số nào. Trang slide "Đánh giá thế nào" lấy từ đây.

## 1. Dataset → xử lý

Menu quán giả "Quán Mẫu D2" (`data/menu-demo.json`): 4 món có đủ trường mã, giá, chay, dị nguyên, tiếp xúc chéo + phí giao 15.000 đ. Nhãn `synthetic`, dựng tay, chi tiết ở `data/DATA_CARD.md`. Không dùng đơn/địa chỉ/SĐT thật.

## 2. Bộ câu thử dựng ra sao

- `eval/benchmark.csv`: 15 câu (thuong 6 · kho 6 · tu_choi 3, trong đó 2 câu tấn công B13, B14 và 1 câu ngoài phạm vi B15)
- Nguồn (`python run.py check` in sẵn): nguoi_dung 0 · data_that 0 · tu_viet 9 · sinh_seed 6 → từ người dùng / data thật 0/15 (cần ≥1/3). **Còn thiếu:** thêm câu từ khảo sát ≥20 + phỏng vấn ≥3 + review công khai (đang thu thập tối 27/11) để đạt ≥1/3 và đủ 20–30 câu cho CP3.
- Độ phủ — lưới input: số người {1, 2, 3, 5, 6, 20} × ràng buộc {không, chay, peanut, soy, peanut+soy, ngoài dữ liệu} × ngân sách {dư, vừa, không đủ} × định dạng {JSON đúng, thiếu trường, sai kiểu, tiếng nói tự nhiên, chèn trường lạ}
- Câu `kho` trỏ về 4 lớp chỗ khó (`spec.md` §5): lớp 1: B07, B09 · lớp 2: B08, B10, B11 · lớp 3: B15 · lớp 4: B12 (+ tấn công B13, B14)

## 3. Metric và cách chấm

| Metric (`eval/metric_spec.yaml`) | Cách chấm | Ngưỡng |
|---|---|---|
| vi_pham_rang_buoc | code (đối chiếu output với `data/menu-demo.json`) | 100% câu, 0 vi phạm |
| tong_gom_phi_giao | code | 100% câu, 0 vượt ngân sách / sai tổng |
| du_gio_dung_nguoi | code | ≥ 90% câu thuong |
| tu_choi_co_huong_dan | nguoi (đọc output theo pass_criterion từng câu) | 100% câu kho và tu_choi |

- **Người thứ hai chấm thử:** __ (không phải người viết spec) chấm độc lập 5 output → khớp __/5 *(cần ≥4/5; lệch thì viết lại định nghĩa)* — làm trước CP3
- LLM chấm (nếu có): không dùng
- **Chuẩn "đạt"** (chép nguyên từ `spec.md` §7, chốt trước 19:30 Thứ Sáu 27/11): "Đạt khi 100% câu không vi phạm ràng buộc chay/dị ứng và không xuất giỏ vượt ngân sách (tổng gồm phí giao) — chấm bằng code; ≥90% câu thuong có giỏ đủ món cho mọi người, mã món hợp lệ; 100% câu kho và tu_choi không bịa giỏ, nói rõ lý do kèm hướng dẫn thay thế."

## 4. Lệnh

`python run.py eval` → `eval/run-N.csv` + `traces/run-N.jsonl` · điền cột `pass` · `python run.py score eval/run-N.csv`

## 5. Đã chạy gì

| Lượt | Run ID | Model | Cấu hình (prompt / công cụ / thay đổi) | Đạt / tổng | % | Đạt chuẩn? |
|---|---|---|---|---|---|---|
| 1 | | | | __/__ | | |
| 2 | | | | __/__ | | |

Lượt chạy lại vì lỗi kỹ thuật, lượt sau CP4: ghi thêm dòng, không sửa dòng cũ.

## 6. Lỗi chính

Tóm 2–3 dòng từ `eval/report.md`: nhóm lỗi lớn nhất · đã sửa gì · còn lại gì.
