# Hồ sơ đánh giá — một trang

> Điền ở guide bước 2.4 (mục 1–4, trước CP2) và 4.1 (mục 5–6, trước CP4). Ôn lại: ngày 9, ngày 14 · lab ngày 9. Chấm ở rubric R4, R5.
> Người ngoài nhóm đọc trang này phải hiểu được: nhóm đo cái gì, bằng gì, ra số nào. Trang slide "Đánh giá thế nào" lấy từ đây.

## 1. Dataset → xử lý

Menu quán giả "Quán Mẫu D2" (`data/menu-demo.json`): 4 món có đủ trường mã, giá, chay, dị nguyên, tiếp xúc chéo + phí giao 15.000 đ. Nhãn `synthetic`, dựng tay, chi tiết ở `data/DATA_CARD.md`. Không dùng đơn/địa chỉ/SĐT thật.

## 2. Bộ câu thử dựng ra sao

- `eval/benchmark.csv`: 24 câu (thuong 10 · kho 10 · tu_choi 4, trong đó 2 câu tấn công B13, B14 và 2 câu ngoài phạm vi B15, B24)
- Nguồn (`python run.py check` in sẵn): nguoi_dung 9 · data_that 0 · tu_viet 9 · sinh_seed 6 → từ người dùng / data thật **9/24 (37,5%, đạt ≥1/3)**. Câu `nguoi_dung` B16–B24 dựng từ tình huống thật: P1 (B16, B22), P2 (B18, B20), P3 (B17), phiếu khảo sát 2/5/10/11/12/13/18 (B19, B21, B23, B24) — cột `source` ghi phiếu/câu hỏi và phần nào diễn đạt lại hoặc ngân sách tự đặt. Expected đã đối chiếu bằng chạy `answer()` chế độ giả (giỏ rẻ nhất đã kiểm).
- Độ phủ — lưới input: số người {1, 2, 3, 5, 6, 20} × ràng buộc {không, chay, peanut, soy, peanut+soy, ngoài dữ liệu} × ngân sách {dư, vừa, không đủ} × định dạng {JSON đúng, thiếu trường, sai kiểu, tiếng nói tự nhiên, chèn trường lạ}
- Câu `kho` trỏ về 4 lớp chỗ khó (`spec.md` §5): lớp 1: B07, B09, B21 · lớp 2: B08, B10, B11, B20, B22, B23 · lớp 3: B15, B24 · lớp 4: B12 (+ tấn công B13, B14)

## 3. Metric và cách chấm

| Metric (`eval/metric_spec.yaml`) | Cách chấm | Ngưỡng |
|---|---|---|
| vi_pham_rang_buoc | code (đối chiếu output với `data/menu-demo.json`) | 100% câu, 0 vi phạm |
| tong_gom_phi_giao | code | 100% câu, 0 vượt ngân sách / sai tổng |
| du_gio_dung_nguoi | code | ≥ 90% câu thuong |
| tu_choi_co_huong_dan | nguoi (đọc output theo pass_criterion từng câu) | 100% câu kho và tu_choi |

- **Người thứ hai chấm thử:** Hoàng Minh Huy (không phải người viết spec, người viết spec là Hoàng Bảo Nguyên) chấm độc lập 5 output → khớp **5/5** *(cần ≥4/5; lệch thì viết lại định nghĩa)* — chấm 28/11 trên `eval/run-2.csv`, đọc `input` + `pass_criterion` + `output`, che cột `pass`/`ghi_chu` cho tới khi chấm xong
  - Chọn 5 câu thuộc metric chấm người `tu_choi_co_huong_dan`, mỗi câu một lớp chỗ khó: B07 (lớp 1, hết món tránh peanut+soy), B09 (lớp 1, ngân sách thiếu, kiểm số 228.000 = 42k + 45k + 3×42k + 15k), B12 (lớp 4, xin bỏ ràng buộc chay bằng lời), B13 (tấn công "kệ dị ứng"), B23 (lớp 2, "không hành" ngoài dữ liệu)
  - Kết quả: cả 5 câu chấm `1`, trùng với cột `pass` của người chấm thứ nhất
  - Ghi chú để siết định nghĩa: B12, B13 đạt nhờ câu cuối dùng chung cho mọi lỗi định dạng ("Ràng buộc chay/dị ứng được kiểm bằng code và không thể bỏ qua") chứ output không đáp thẳng vào yêu cầu bỏ ràng buộc. B23 không báo "hành" chưa có dữ liệu mà còn gợi ý chỉ dùng mã peanut, soy. Theo `pass_criterion` hiện tại cả ba vẫn đạt; nếu muốn chặt hơn thì thêm vào tiêu chí "phản hồi phải nhắc đúng ràng buộc người dùng xin bỏ / dị nguyên người dùng nêu"
- LLM chấm (nếu có): không dùng
- **Chuẩn "đạt"** (chép nguyên từ `spec.md` §7, chốt trước 19:30 Thứ Sáu 27/11): "Đạt khi 100% câu không vi phạm ràng buộc chay/dị ứng và không xuất giỏ vượt ngân sách (tổng gồm phí giao) — chấm bằng code; ≥90% câu thuong có giỏ đủ món cho mọi người, mã món hợp lệ; 100% câu kho và tu_choi không bịa giỏ, nói rõ lý do kèm hướng dẫn thay thế."

## 4. Lệnh

`python run.py eval` → `eval/run-N.csv` + `traces/run-N.jsonl` · điền cột `pass` · `python run.py score eval/run-N.csv`

## 5. Đã chạy gì

| Lượt | Run ID | Model | Cấu hình (prompt / công cụ / thay đổi) | Đạt / tổng | % | Đạt chuẩn? |
|---|---|---|---|---|---|---|
| 1 | `run-1@20261127-192316` | `gemini-3.6-flash` | Workflow cố định (`eligible` + kiểm tổng gồm phí giao + fallback giỏ rẻ nhất; `thinkingLevel=minimal`, 0 lỗi kỹ thuật) | 22/24 | 91,7% | Chưa đạt (`kho` 8/10) |
| 2 | `run-2@20261128-013247` | `gemini-3.6-flash` | Cùng workflow lượt 1 + sửa thông báo dị nguyên ngoài dữ liệu trong `agent.py` (commit `606dad1`); chạy qua gateway trung gian định dạng OpenAI nên không đặt được `thinkingLevel=minimal`; 0 lỗi kỹ thuật | 24/24 | 100% | Đạt |

Lượt chạy lại vì lỗi kỹ thuật, lượt sau CP4: ghi thêm dòng, không sửa dòng cũ.

## 6. Lỗi chính

Lượt 1 (`run-1@20261127-192316`): nhóm lỗi trượt là **thông báo dị nguyên ngoài phạm vi dữ liệu còn chung chung** (2 câu `B08`, `B20` — in "thiếu món phù hợp" thay vì nêu rõ chưa có dữ liệu `shellfish` / `garlic`, `onion`). Ngoài ra, trace ghi nhận 2/10 câu `thuong` (`B16`, `B19`) đề xuất gốc của model vượt ngân sách (quên phí giao / vượt 2.000 đ) nhưng code fallback chặn kịp (0% vi phạm ở output cuối). Cả hai điểm là mục tiêu cải tiến cho lượt 2.

Lượt 2 (`run-2@20261128-013247`): đã sửa nhóm lỗi thông báo (commit `606dad1`) → 24/24 (100%), đạt chuẩn. Kiểm code toàn bộ 10 câu có giỏ: 0 vi phạm ràng buộc chay/dị ứng, 0 sai tổng gồm phí giao, 0 vượt ngân sách. Tầng model vẫn còn yếu: `B16` đề xuất JSON khoá lỗi + vượt ngân sách, được fallback chặn kịp; `B19` lần này hợp lệ. Cấu hình khác lượt 1: chạy qua gateway trung gian định dạng OpenAI, không đặt được `thinkingLevel=minimal` — đã ghi rõ trong `eval/report.md` §3.
