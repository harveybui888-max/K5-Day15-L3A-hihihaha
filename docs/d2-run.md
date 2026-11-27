# Chạy thử D2 ở CP2

Bùi Quang Huy triển khai luồng lập giỏ và kiểm ràng buộc. Chạy `python run.py` rồi nhập `demo` hoặc một dòng JSON:

```json
{"budget":300000,"people":[{"vegetarian":true},{"avoid":["peanut"]},{},{},{}]}
```

Mỗi phần tử là một người, theo đúng thứ tự. `vegetarian` mặc định là false, `avoid` mặc định rỗng. Menu mẫu có dữ liệu cho mã `peanut` và `soy`. Nếu cần tránh dị nguyên ngoài phạm vi dữ liệu, ứng dụng dừng và yêu cầu bổ sung dữ liệu. Đơn vị giá là đồng. Phí giao được cộng một lần cho cả đơn.

Workflow đọc menu giả, lọc lựa chọn theo từng người, kiểm tra mức giá tối thiểu rồi gọi model. Model trả `{"items":["mã-món", "..."]}`. Code đối chiếu từng mã với danh sách hợp lệ và kiểm lại tổng giá. Nếu model trả sai định dạng, sai món hoặc vượt ngân sách, code dùng giỏ rẻ nhất đã kiểm. Khách duyệt giỏ nháp. Dữ liệu giả chỉ minh họa tính năng, với ca dị ứng thực tế cần xác nhận với quán.

Dùng cùng định dạng JSON trong ô `input` của benchmark để chạy qua `answer(text)`. Menu dùng để chạy thử ở `data/menu-demo.json`. Khi nhóm chốt menu chung, giữ các trường mã món, giá, trạng thái chay, dị nguyên và tiếp xúc chéo, đồng thời cập nhật danh sách dị nguyên mà dữ liệu thực sự bao phủ. Model thật được nối ở CP3.

## Bản chạy lưu sẵn ở máy (không commit)

`eval/run-mock.csv` (chạy 16:36) và `eval/run-try.csv` (chạy 16:43) ngày 27/11 là hai bản chạy trên **bộ 15 câu đầu**, trước khi benchmark mở rộng lên 24 câu lúc 18:08. Hai file (cùng `run-fake.csv` và `traces/run-*.jsonl`) nằm trong `.gitignore` theo luật đề: lượt không tính chỉ giữ ở máy làm bằng chứng khung mock đã chạy được trước CP2, **không dùng để chấm điểm**; chạy lại sau 18:08 sẽ đi đủ 24 câu và bản chấm thật được ghi vào `run-1.csv`, `run-2.csv`… — loại này **phải commit** trước hạn.
