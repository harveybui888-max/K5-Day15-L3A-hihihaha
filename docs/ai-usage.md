# Khai báo dùng AI

README của nhóm có mục "Dùng AI vào việc gì" (2–3 dòng, bắt buộc). Ghi chi tiết vào bảng dưới đây.

> Luật của đề: dùng AI để làm bài thoải mái, nhưng **ai không giải thích được phần có tên mình thì phần đó nhận 0 điểm**. Khai thiếu không bị trừ; giấu mới bị.

| Việc | Công cụ AI | AI làm gì | Người kiểm/sửa gì | Ai phụ trách |
|---|---|---|---|---|
| Code bản chạy thử | ZCode (coding agent) | Viết luồng `answer()`, `parse_request`, `eligible`, thông báo lỗi — trên nền bản nháp của Bùi Quang Huy | Bùi Quang Huy + Hoàng Bảo Nguyên đọc từng hàm, chạy `run.py` thử tay trước khi commit | Bùi Quang Huy |
| Prompt / thiết kế lời gọi mô hình | ZCode | Soạn SYSTEM prompt chọn món theo JSON | Bùi Quang Huy chạy thử với model giả, kiểm mã món trả về | Bùi Quang Huy |
| Đào data (viết script đếm, gợi ý nhãn) | chưa dùng | — | — | Hoàng Minh Huy |
| Rà câu hỏi phỏng vấn / khảo sát | chưa dùng | — | nhóm tự rà theo Mom Test | Hoàng Minh Huy |
| Viết câu thử (benchmark) | ZCode | Soạn 15 câu thử theo lưới input; câu sinh từ menu đánh `sinh_seed`, câu tình huống đánh `tu_viet` | Hoàng Bảo Nguyên chạy `run.py eval --fake` và `run.py eval` đối chiếu output từng câu; câu từ AI không đánh `nguoi_dung` / `data_that` | Hoàng Bảo Nguyên |
| Rà chéo số liệu khảo sát + dựng câu thử từ người dùng (27/11, trước CP2) | Claude Code (coding agent) | Đếm lại tay 21 phiếu khảo sát đối chiếu `summary.md`; sửa `count_survey.py` chạy được trên Windows (in UTF-8) và đánh số phiếu theo dòng CSV; chép số thật vào `canvas.md` dòng 4, `spec.md` §1–§2, §5, §7; soạn 9 câu B16–B24 chuyển tình huống của phiếu khảo sát / P1–P3 thành input — chỗ ngân sách hay câu chữ không có trong bằng chứng ghi rõ "tự đặt" / "diễn đạt lại" trong cột `source` | Hoàng Bảo Nguyên rà lại nhãn `nguoi_dung` từng câu (đối chiếu phiếu/P_ được trỏ tới) và chạy `run.py check` trước khi nộp CP2. Không tạo thêm phiếu, trích dẫn hay số liệu nào | Hoàng Bảo Nguyên |
| Sinh data `synthetic` (nếu có) | chưa dùng (dựng tay) | menu-demo.json dựng tay | 2 thành viên kiểm lại trường và giá từng món | Bùi Quang Huy |
| Chấm cột `pass` bằng LLM (nếu có) | không dùng | chấm bằng code + người | — | — |
| Nối model thật & chạy/rà soát lượt 1 (CP3, 27/11) | Antigravity (coding agent) | Viết hàm `post_json` và `call_gemini` (thư viện chuẩn `urllib`, đo token thực từ `usageMetadata`, đặt `thinkingLevel=minimal` và retry lỗi nghẽn 429/503/timeout) trong `codebase/ai.py`; chạy kiểm tra tự động 3 metric code trên `eval/run-1.csv` và điền bảng kết quả lượt 1 vào `spec.md`, `eval/README.md`, `eval/report.md` | Thành viên tự tạo API key Google AI Studio vào `.env`, chốt phương án chấm chặt `pass` (trượt B08, B20 → 22/24), đọc lại thay đổi và trình đội trưởng duyệt trước khi commit | Bùi Quang Huy / Hoàng Bảo Nguyên |
| Sửa thông báo dị nguyên ngoài dữ liệu & chạy lượt 2 (CP3→CP4, 28/11) | ZCode (coding agent) | Sửa nhánh dị nguyên ngoài bộ dữ liệu trong `codebase/agent.py` (nêu rõ tên dị nguyên thiếu dữ liệu + bộ có dữ liệu, không xác nhận món an toàn); thêm nhánh `MODEL_PROVIDER=openai` đọc `OPENAI_BASE_URL` trong `codebase/ai.py`; chạy `run.py eval` lượt 2 qua gateway trung gian; viết kiểm code ràng buộc/tổng tiền cho 10 câu giỏ và điền `pass` + `ghi_chu` 24 câu; cập nhật `eval/report.md` §3–§4, `eval/README.md` §5–§6, `spec.md` §7 + changelog | Thành viên đọc lại từng output `run-2.csv` đối chiếu `pass_criterion` trước khi chốt; đội trưởng duyệt trước khi commit | Hoàng Bảo Nguyên |
| Người thứ hai chấm thử 5 output lượt 2 (28/11, metric `tu_choi_co_huong_dan`) | Claude Code (coding agent) | In `input` / `pass_criterion` / `output` của `eval/run-2.csv` (che cột `pass`), tính lại số tối thiểu B09 theo `data/menu-demo.json`, soạn đoạn kết quả và ghi chú vào `eval/README.md` §3 | Hoàng Minh Huy tự đọc 5 output B07, B09, B12, B13, B23 theo `pass_criterion`, chốt điểm từng câu rồi mới so với cột `pass` (khớp 5/5); không sửa `run-2.csv` | Hoàng Minh Huy |
| Slide, văn bản | ZCode soạn khung mục hồ sơ | điền spec §3–§7, DATA_CARD, eval/README | cả nhóm đọc lại, đội trưởng duyệt | Hoàng Bảo Nguyên |

**Không dùng AI để:** tạo người được phỏng vấn, trích dẫn, câu trả lời khảo sát; sửa kết quả các lượt đã chạy (`eval/run-*.csv`, `cost/simulate-*.csv`, `traces/`).
