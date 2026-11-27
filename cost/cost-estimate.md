# Chi phí khi dùng thật

> Điền ở guide bước 4.2, nộp ở CP4 14:30 Thứ Bảy 28/11. Ôn lại: ngày 13, ngày 1, ngày 14 · lab ngày 13, lab ngày 14. Chấm ở rubric R6.
> Số **không điền tay**: điền `cost/personas.yaml` → `python run.py simulate` → chép bảng trong `cost/simulate-N-summary.md` vào đây.
> Lúc build dùng gói miễn phí vẫn tính theo **giá gói trả phí** — đây là chi phí cho lúc đưa vào dùng thật.

## 1. Đầu vào

- **Persona** (`cost/personas.yaml`): ≥3 kiểu — tỉ lệ, số phiên / người / tháng, số lượt hỏi / phiên. Nguồn: kiểu P2 đặt định kỳ 4 lần/tháng · kiểu P1 ~6 lần/tháng · kiểu P3 ~8 lần/tháng (bảng P1–P3 trong `evidence/summary.md`); share 0,5/0,3/0,2 và số lượt hỏi / phiên (1/2/3) **tự ước tính** từ mô tả phiên đặt của từng người (đặt thẳng quán quen / đặt + chỉnh / đặt + đổi quán + chỉnh ghi chú)
- **Số người dùng thật** 3 kịch bản: thấp 300 · cơ sở 700 · cao 1.000. Nguồn: **(tự ước tính)** — quy mô thâm nhập ban đầu quanh 1 trường ĐH; mốc cơ sở lấy cỡ quy mô lớp L3 (~700 học viên — README hackathon)
- **Giá** ≥2 mức model (từ `further-reading/model-prices.md` của repo đề, có link + ngày xem): gemini-3.6-flash $0,75 vào / $3,75 ra · gemini-3.1-flash-lite $0,25 / $1,50 · gpt-4o-mini $0,15 / $0,60 (USD / 1M token — https://aistudio.google.com/docs/pricing và https://platform.openai.com/docs/pricing · xem 28/11/2026)
- **Tỉ lệ đạt** dùng để tính: 24/24 (100%) — lượt `run-2` (run-2@20261128-013247, `--rate-from eval/run-2.csv`)
- Đo token trên model **gpt-4o-mini**, tính giá model **gemini-3.6-flash** và **gemini-3.1-flash-lite** (mỗi hãng tách token khác nhau nên số token giữa hai hãng có thể lệch)

## 2. Kết quả mô phỏng

Lượt mô phỏng: `cost/simulate-1.csv` · run ID simulate-1 (seed 42) · 50 phiên · seed 42 · **4/50 phiên lỗi kỹ thuật gateway trung gian (2 timeout, 2 HTTP 429 vượt giới hạn tần suất của dịch vụ) — không tính vào trung bình; đây là lỗi hạ tầng, không phải lỗi luồng sản phẩm**

*(bảng từ `cost/simulate-1-summary.md`)*

| Model (giá) | Chi phí / phiên | Chi phí / task thành công | Chi phí / câu hỏi đạt | / tháng — thấp (300) | / tháng — cơ sở (700) | / tháng — cao (1.000) | / người / tháng (cơ sở) |
|---|---:|---:|---:|---:|---:|---:|---:|
| gpt-4o-mini (0,15 / 0,60 $/1M) | $0,00012 ≈ 3 ₫ | ≈ 3 ₫ | ≈ 2 ₫ | ≈ 5.478 ₫ | ≈ 12.781 ₫ | ≈ 18.259 ₫ | ≈ 18 ₫ |
| gemini-3.6-flash (0,75 / 3,75 $/1M) | $0,00061 ≈ 16 ₫ | **≈ 16 ₫** | ≈ 9 ₫ | ≈ 28.293 ₫ | ≈ 66.016 ₫ | ≈ 94.309 ₫ | ≈ 94 ₫ |
| gemini-3.1-flash-lite (0,25 / 1,50 $/1M) | $0,00021 ≈ 5 ₫ | ≈ 5 ₫ | ≈ 3 ₫ | ≈ 9.732 ₫ | ≈ 22.708 ₫ | ≈ 32.441 ₫ | ≈ 32 ₫ |

Chi phí / task thành công = chi phí trung bình mỗi phiên ÷ tỉ lệ đạt — **không coi như đạt 100%** (tỉ lệ đạt 24/24 là số đo được ở lượt 2, không phải giả định).

## 3. So với impact

- Impact / người / tháng (`spec.md` §2): trung bình ~120 phút/tháng (20 người × 6 lần × 20 phút = 2.400 phút/tháng — trần trên, chưa tính sự cố và tiền tự đền ~35.000 ₫/lần của P1)
- Chi phí / người / tháng (cơ sở, model gemini-3.6-flash): **≈ 94 ₫**
- **Kết luận một dòng — đáng làm không:** đáng — cả tháng cho 700 người (≈ 66.000 ₫) chỉ bằng khoảng 2 lần tiền P1 tự đền cho một sự cố (~35.000 ₫/lần), trong khi tiết kiệm ~2 giờ/người/tháng và chặn sự cố sai món/chay–dị ứng trước khi đặt.

## 4. *(Muốn sâu hơn, không bắt buộc)*

- Bảng độ nhạy: chuyển sang gemini-3.1-flash-lite gạt chi phí cơ sở xuống ≈ 22.708 ₫/tháng (−66%); phần lớn token vào là menu + options trong prompt — cắt bớt trường menu không dùng sẽ gạt tiếp; giới hạn 1 lượt hỏi/phiên cho persona đặt thẳng đã phản ánh trong persona dung_it.
- Chi phí ngoài model: hosting bản chạy thử ~0 ₫ (chạy cục bộ); giờ công người duyệt giỏ ~1 phút/đơn (bản chất "giỏ nháp chờ duyệt" đã có trong luồng).
- Quy mô nào thì bài toán còn đáng làm: chi phí tuyến tính theo người dùng, không có ngưỡng phá sản — bài toán còn đáng làm ở mọi quy mô nhóm đặt hộ; điểm giới hạn thật là chất lượng dữ liệu dị nguyên của quán (peanut/soy), không phải chi phí.
