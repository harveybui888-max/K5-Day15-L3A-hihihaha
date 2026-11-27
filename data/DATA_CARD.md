# Data card — dữ liệu bản chạy thử dùng

> Điền ở guide bước 2.4 (bản đầu ở CP2, đủ ở CP3). Ôn lại: ngày 6 · lab ngày 6. Chấm ở rubric R4.

## Dataset 1 · Menu quán giả "Quán Mẫu D2" (`data/menu-demo.json`)

| | |
|---|---|
| Dùng để làm gì | nguồn cho công cụ `load_menu` · chạy bộ câu thử `eval/benchmark.csv` |
| Từ đâu | nhóm tự viết theo dạng dữ liệu track D gợi ý ("dữ liệu giả có seed, tên dựng kiểu 'Quán Mẫu'") |
| Xử lý những bước gì | dựng tay 4 món, mỗi món đủ trường id, tên, giá, vegetarian, allergens, cross_contact · 2 thành viên kiểm lại trường và giá từng món |
| Số dòng / số đoạn | 1 quán · 4 món · 1 phí giao (15.000 đ) |
| Phiên bản / ngày lấy | v1 · 27/11/2026 |
| Nhãn | `synthetic` |
| Giới hạn | menu rất nhỏ; chỉ phủ 2 dị nguyên peanut/soy; giá tròn số; không phản ánh món/quán thật |

**Data `synthetic` (nhóm tự sinh):** dựng tay trong `data/menu-demo.json`, do 2 thành viên (Bảo Nguyên, Quang Huy) kiểm lại từng trường. Data tự dựng **không phải bằng chứng pain** — bằng chứng pain nằm ở `evidence/` (khảo sát ≥20, phỏng vấn ≥3, review công khai).
