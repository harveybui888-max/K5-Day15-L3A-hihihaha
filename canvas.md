# Canvas — hihihaha · Track D

> Điền ở guide bước 1.4. CP1 17:00 Thứ Sáu 27/11: nộp bản đầu, đủ 7 dòng (dòng 4 được ghi giả thuyết + nguồn sẽ kiểm).
> CP2 19:30 Thứ Sáu 27/11: cập nhật (số bằng chứng đầu, lát cắt đã chốt) và điền dòng "Đã đổi gì so với CP1".
> Track F: chép thêm thẻ đề của nhóm (khung trong file track F) xuống dưới bảng này.

| # | Dòng | Nhóm điền |
|---|---|---|
| 1 | Track + lát cắt dự kiến | Track D (TMĐT) · đề D2 — đặt đơn nhóm có ràng buộc ăn uống: một người đặt hộ cho cả nhóm qua app giao đồ ăn, AI lập giỏ từ menu một quán thỏa chay / dị ứng / ngân sách chung (gồm phí ship) |
| 2 | Người dùng chính (một vai cụ thể — không phải "học viên nói chung") | Người đặt hộ nhóm — bạn hay đóng vai "trùm" mở app ShopeeFood/GrabFood đặt cho cả nhóm 4–6 người trong bữa ăn chung sau giờ học |
| 3 | Pain một câu: ai — đang làm gì — vướng đâu — hậu quả | Người đặt hộ đang phải tự dò menu chọn món cho từng người (ai ăn chay, ai dị ứng món gì, ngân sách chung bao nhiêu, phí ship cộng chưa) — vướng ở phải nhớ và kiểm tay từng món nên dễ chọn nhầm — hậu quả là người chay/dị ứng ăn nhầm, đơn bị sửa hoặc hủy đặt lại, mất tiền và mất lòng giữa các bạn |
| 4 | Bằng chứng đầu — CP1: giả thuyết + nguồn sẽ kiểm · CP2: số đầu tiên + 1 trích dẫn | Giả thuyết: đa số người từng đặt hộ cho ≥4 người có ≥1 lần trong 2 tháng qua sai món (vi phạm chay/dị ứng) hoặc tổng vượt ngân sách vì quên phí ship. Nguồn sẽ kiểm: khảo sát ≥20 bạn trong lớp + phỏng vấn 3 người hay đặt hộ + review công khai Google Play/App Store của app giao đồ ăn. **CP2 — số đầu tiên:** __/__ người … *(nguồn: P_ / phiếu khảo sát / review)* · **Trích dẫn:** "…" — P_ |
| 5 | **Lát cắt MỘT CÂU** (1 người dùng · 1 việc · 1 quyết định AI · 1 kết quả) | Người đặt hộ nhập menu một quán cùng ràng buộc của 5 người (ngân sách 300k, 1 người chay, 1 người dị ứng đậu phộng); AI chọn món, code kiểm lại rồi thay món nếu sai, và người đặt nhận giỏ có giá từng món, tổng tiền gồm phí ship, món nào cho ai |
| 6 | AI tự làm đến đâu + 1 dòng lý do: sai thì ai chịu gì | AI tự lập giỏ và tự kiểm bằng code đến khi sạch lỗi; người đặt duyệt rồi mới bấm đặt. Lý do: giỏ sai thì duyệt lại — sửa rẻ; nhưng vi phạm dị ứng/chay khiến người ăn chịu hại, nên chuẩn cứng vi phạm dị ứng/chay = 0% |
| 7 | Phân công có tên | Bảo Nguyên (đội trưởng): điều phối, spec §0–§7, benchmark câu thử + metric, nộp checkpoint · Quang Huy: luồng agent (`agent.py`, `tools.py`), menu giả, nối model thật · Minh Huy: phỏng vấn 3 người đặt hộ + tổng hợp `evidence/summary.md` · Quang Vinh: khảo sát ≥20 + đào review công khai (`data-mining.md`) |
| — | *(CP2)* Đã đổi gì so với CP1 | (1) Chốt hình dạng **workflow cố định**, không phải agent tự lặp: code lọc món theo chay/dị ứng *trước* khi model chọn; model đề xuất sai mã hoặc vượt tiền thì rơi về giỏ rẻ nhất đã kiểm (thay cho "thay món đến khi sạch lỗi" ở CP1). (2) Thu hẹp phạm vi: input JSON, 1–6 người, một quán, dị nguyên chỉ peanut/soy — ngoài dữ liệu thì từ chối, không đoán. (3) Chốt mức tự động "AI gợi ý, người quyết": giỏ luôn là bản nháp, người đặt tự bấm đặt. (4) Chốt chuẩn "đạt" bằng số (spec §7) và 15 câu thử. (5) Phân công lại theo phần việc thực tế (dòng 7, khớp `TEAMS.md`). |
