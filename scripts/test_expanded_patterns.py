"""Thử nghiệm các từ khóa mở rộng trên 203 review cleaned để bắt đúng bản chất vấn đề."""
import csv
import re

with open("evidence/reviews_cleaned.csv", "r", encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))

# Mở rộng các khía cạnh liên quan trực tiếp đến trải nghiệm giao đồ ăn / đặt món
EXPANDED_PATTERNS = {
    # Nhắc tới đặt đồ ăn / đặt món / đặt quán
    "mentions_food_order": re.compile(
        r"(đồ ăn|do an|đặt món|dat mon|món ăn|mon an|quán|quan|grabfood|shopeefood|giao đồ|giao do|giao thức ăn)",
        re.IGNORECASE
    ),
    # Đặt nhiều người / cho người khác / đặt chung
    "is_group_or_multi_order": re.compile(
        r"(đặt nhóm|dat nhom|đặt chung|nhiều người|nhieu nguoi|cả nhóm|ca nhom|cho bạn|cho ban|cho người khác|nhiều đơn|nhieu don|ở một mk|ít bạn|bạn bè)",
        re.IGNORECASE
    ),
    # Ràng buộc ăn kiêng / thành phần / khẩu vị
    "has_dietary_or_allergy_issue": re.compile(
        r"(dị ứng|di ung|ăn chay|an chay|đồ chay|kiêng|kieng|đậu phộng|hải sản|không ăn được|bỏ hành|không hành|cay quá|không ăn cay|dị ứng)",
        re.IGNORECASE
    ),
    # Sai món / thiếu món / hủy đơn / lỗi đơn hàng / không đúng
    "has_wrong_or_cancelled_order": re.compile(
        r"(sai món|nhầm món|thiếu món|ghi chú|note|làm sai|giao sai|giao thieu|giao thiếu|tự hủy|tự huỷ|hủy đơn|huỷ đơn|ko cho tôi đặt món|không giải thích|lỗi đơn)",
        re.IGNORECASE
    ),
    # Vấn đề giá / thanh toán / phí ship / đội giá
    "has_fee_price_or_payment_issue": re.compile(
        r"(phí ship|tiền ship|phụ phí|phí dịch vụ|đắt|vượt|tính sai|đội giá|giá cao|phí giao|mắc quá|quá mắc|thanh toán|hoàn lại tiền|trừ tiền|giá đẩy cao|thanh toán 1 nẻo|mã giảm giá|mã freeship|voucher)",
        re.IGNORECASE
    ),
}

results = {k: [] for k in EXPANDED_PATTERNS}

for r in rows:
    text = r["review_text"]
    for k, pat in EXPANDED_PATTERNS.items():
        if pat.search(text):
            results[k].append(r)

print(f"Tổng N: {len(rows)}")
for k, matches in results.items():
    print(f"{k}: {len(matches)}/{len(rows)} ({len(matches)/len(rows)*100:.1f}%)")

print("\n--- Chi tiết các review liên quan đến Food Order ---")
for r in results["mentions_food_order"]:
    print(f"[{r['review_id']}] {r['app_name']} ({r['rating']}*): {r['review_text']}")

print("\n--- Chi tiết các review liên quan đến Wrong / Cancelled Order ---")
for r in results["has_wrong_or_cancelled_order"][:8]:
    print(f"[{r['review_id']}] {r['app_name']} ({r['rating']}*): {r['review_text']}")

print("\n--- Chi tiết các review liên quan đến Fee / Price / Payment ---")
for r in results["has_fee_price_or_payment_issue"][:8]:
    print(f"[{r['review_id']}] {r['app_name']} ({r['rating']}*): {r['review_text']}")
