"""Pipeline gán nhãn TOÀN BỘ 300 review từ reviews_raw.csv (N = 300).

Quy trình:
1. Đọc đúng 300 review thô từ `evidence/reviews_raw.csv`.
2. Không loại bỏ bất kỳ review nào (giữ nguyên N = 300).
3. Chuẩn hóa khoảng trắng và gán nhãn cho từng review:
   - `mentions_food_order`
   - `is_group_order`
   - `has_dietary_or_allergy_issue`
   - `has_wrong_item_or_note_ignored`
   - `has_fee_or_budget_issue`
   - `has_core_pain`
4. Xuất file `evidence/reviews_cleaned.csv` và `evidence/reviews_sample.csv` (đầy đủ 300 dòng).
5. In ra bảng thống kê chi tiết x / 300 và %.
"""

from __future__ import annotations

import csv
import logging
import re
import sys
from pathlib import Path
from typing import Any

logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s] %(levelname)s: %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("process_300_reviews")

DATA_DIR = Path(__file__).resolve().parent.parent / "evidence"
RAW_CSV_PATH = DATA_DIR / "reviews_raw.csv"
CLEANED_CSV_PATH = DATA_DIR / "reviews_cleaned.csv"
SAMPLE_CSV_PATH = DATA_DIR / "reviews_sample.csv"

PATTERNS = {
    # 1. Nhắc tới dịch vụ ăn uống / quán ăn / đặt món
    "mentions_food_order": re.compile(
        r"(đồ ăn|do an|đặt món|dat mon|món ăn|mon an|quán|quan|grabfood|shopeefood|giao đồ|giao do|giao thức ăn)",
        re.IGNORECASE,
    ),
    # 2. Đặt nhóm / đặt nhiều người / cho bạn bè
    "is_group_order": re.compile(
        r"(đặt nhóm|dat nhom|group order|đặt chung|dat chung|đặt hộ|dat ho|nhiều người|nhieu nguoi|cả nhóm|ca nhom|cho bạn|cho ban|cho người khác|nhiều đơn|nhieu don|ít bạn|bạn bè)",
        re.IGNORECASE,
    ),
    # 3. Ràng buộc dị ứng / ăn chay / kiêng thành phần
    "has_dietary_or_allergy_issue": re.compile(
        r"(dị ứng|di ung|ăn chay|an chay|đồ chay|do chay|kiêng|kieng|đậu phộng|dau phong|hải sản|hai san|không ăn được|khong an duoc|bỏ hành|bo hanh|không hành|khong hanh|dị ứng đậu|cay quá|không ăn cay)",
        re.IGNORECASE,
    ),
    # 4. Giao sai món / shop giao không đúng / tự ý hủy / bỏ sót yêu cầu
    "has_wrong_item_or_note_ignored": re.compile(
        r"(sai món|sai mon|nhầm món|nham mon|thiếu món|thieu mon|ghi chú|ghi chu|note|không đọc note|khong doc note|làm sai|lam sai|không đúng món|khong dung mon|đổi món|doi mon|giao sai|giao thieu|giao thiếu|giao loại ko đúng|tự hủy|ép người mua|không có hàng vẫn giao)",
        re.IGNORECASE,
    ),
    # 5. Phí ship / phụ phí / đội giá thanh toán / tranh chấp tiền
    "has_fee_or_budget_issue": re.compile(
        r"(phí ship|phi ship|phí giao|phi giao|tiền ship|tien ship|phụ phí|phu phi|phí dịch vụ|phi dich vu|đắt|dat|vượt|vuot|tính sai|tinh sai|đội giá|doi gia|giá cao|gia cao|phí cao|phi cao|mắc quá|quá mắc|giá đẩy cao|thanh toán 1 nẻo|để giá 1 đằng|phí giao cắn|mã giảm giá|voucher)",
        re.IGNORECASE,
    ),
}


def clean_text(text: str) -> str:
    if not text:
        return ""
    return re.sub(r"\s+", " ", text).strip()


def label_review(text: str) -> dict[str, int]:
    labels = {}
    for key, pattern in PATTERNS.items():
        labels[key] = 1 if bool(pattern.search(text)) else 0

    labels["has_core_pain"] = (
        1
        if (
            labels["has_dietary_or_allergy_issue"]
            or labels["has_wrong_item_or_note_ignored"]
            or labels["has_fee_or_budget_issue"]
        )
        else 0
    )
    return labels


def run_pipeline() -> tuple[list[dict[str, Any]], dict[str, Any]]:
    if not RAW_CSV_PATH.exists():
        raise FileNotFoundError(f"Không tìm thấy file: {RAW_CSV_PATH}")

    with RAW_CSV_PATH.open("r", encoding="utf-8-sig") as f:
        raw_records = list(csv.DictReader(f))

    total = len(raw_records)
    logger.info(f"Đang tiến hành gán nhãn cho TOÀN BỘ {total} review thô...")

    processed_records: list[dict[str, Any]] = []
    for row in raw_records:
        text = clean_text(row.get("review_text", ""))
        lbl = label_review(text)
        record = {
            "review_id": row.get("review_id", ""),
            "platform": row.get("platform", "Google Play"),
            "app_name": row.get("app_name", ""),
            "rating": int(row.get("rating", 0)),
            "date": row.get("date", ""),
            "review_text": text,
            "mentions_food_order": lbl["mentions_food_order"],
            "is_group_order": lbl["is_group_order"],
            "has_dietary_or_allergy_issue": lbl["has_dietary_or_allergy_issue"],
            "has_wrong_item_or_note_ignored": lbl["has_wrong_item_or_note_ignored"],
            "has_fee_or_budget_issue": lbl["has_fee_or_budget_issue"],
            "has_core_pain": lbl["has_core_pain"],
            "notes": "",
        }
        processed_records.append(record)

    fieldnames = list(processed_records[0].keys())
    with CLEANED_CSV_PATH.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(processed_records)

    with SAMPLE_CSV_PATH.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(processed_records)

    logger.info(f"Đã lưu kết quả gán nhãn cho toàn bộ {len(processed_records)} review.")

    n = len(processed_records)
    metrics = {
        "mentions_food_order": sum(r["mentions_food_order"] for r in processed_records),
        "is_group_order": sum(r["is_group_order"] for r in processed_records),
        "has_dietary_or_allergy_issue": sum(r["has_dietary_or_allergy_issue"] for r in processed_records),
        "has_wrong_item_or_note_ignored": sum(r["has_wrong_item_or_note_ignored"] for r in processed_records),
        "has_fee_or_budget_issue": sum(r["has_fee_or_budget_issue"] for r in processed_records),
        "has_core_pain": sum(r["has_core_pain"] for r in processed_records),
    }

    rating_dist = {i: [r["rating"] for r in processed_records].count(i) for i in range(1, 6)}

    per_app: dict[str, Any] = {}
    for app in ["Grab", "Shopee", "ShopeeFood (Now)"]:
        app_rows = [r for r in processed_records if r["app_name"] == app]
        n_a = len(app_rows)
        per_app[app] = {
            "n": n_a,
            "rating_dist": {i: [r["rating"] for r in app_rows].count(i) for i in range(1, 6)},
            "mentions_food_order": sum(r["mentions_food_order"] for r in app_rows),
            "is_group_order": sum(r["is_group_order"] for r in app_rows),
            "has_dietary_or_allergy_issue": sum(r["has_dietary_or_allergy_issue"] for r in app_rows),
            "has_wrong_item_or_note_ignored": sum(r["has_wrong_item_or_note_ignored"] for r in app_rows),
            "has_fee_or_budget_issue": sum(r["has_fee_or_budget_issue"] for r in app_rows),
            "has_core_pain": sum(r["has_core_pain"] for r in app_rows),
        }

    return processed_records, {
        "total_n": n,
        "metrics": metrics,
        "rating_dist": rating_dist,
        "per_app": per_app,
    }


def main() -> int:
    records, stats = run_pipeline()
    n = stats["total_n"]
    m = stats["metrics"]

    print("\n================ TỔNG KẾT PHÂN TÍCH TOÀN BỘ 300 REVIEW ================")
    print(f"Tổng số review đã gán nhãn (Mẫu số N): {n}")
    print("\nPhân bố số sao:")
    for star, count in sorted(stats["rating_dist"].items()):
        print(f"  {star}★: {count}/{n} ({count/n*100:.1f}%)")

    print(f"\nChỉ số chính trên toàn bộ mẫu (N = {n}):")
    print(f"  - Có đề cập trực tiếp đến đặt đồ ăn / quán ăn: {m['mentions_food_order']}/{n} ({m['mentions_food_order']/n*100:.1f}%)")
    print(f"  - Đặt nhóm / đặt nhiều người: {m['is_group_order']}/{n} ({m['is_group_order']/n*100:.1f}%)")
    print(f"  - Ràng buộc dị ứng / ăn chay: {m['has_dietary_or_allergy_issue']}/{n} ({m['has_dietary_or_allergy_issue']/n*100:.1f}%)")
    print(f"  - Giao sai món / shop giao không đúng / tự hủy: {m['has_wrong_item_or_note_ignored']}/{n} ({m['has_wrong_item_or_note_ignored']/n*100:.1f}%)")
    print(f"  - Vướng phí ship / phụ phí / đội giá: {m['has_fee_or_budget_issue']}/{n} ({m['has_fee_or_budget_issue']/n*100:.1f}%)")
    print(f"  - Gặp ít nhất 1 trong 3 pain cốt lõi: {m['has_core_pain']}/{n} ({m['has_core_pain']/n*100:.1f}%)")

    print("\nPhân tích theo từng ứng dụng (Mỗi app N = 100):")
    for app, d in stats["per_app"].items():
        n_a = d["n"]
        print(f"\n--- {app} (N = {n_a}) ---")
        print(f"  + Đề cập đồ ăn: {d['mentions_food_order']}/{n_a} ({d['mentions_food_order']/n_a*100:.1f}%)")
        print(f"  + Đặt nhóm: {d['is_group_order']}/{n_a} ({d['is_group_order']/n_a*100:.1f}%)")
        print(f"  + Dị ứng / Ăn chay: {d['has_dietary_or_allergy_issue']}/{n_a} ({d['has_dietary_or_allergy_issue']/n_a*100:.1f}%)")
        print(f"  + Giao sai món / tự hủy: {d['has_wrong_item_or_note_ignored']}/{n_a} ({d['has_wrong_item_or_note_ignored']/n_a*100:.1f}%)")
        print(f"  + Phí ship / Đội giá: {d['has_fee_or_budget_issue']}/{n_a} ({d['has_fee_or_budget_issue']/n_a*100:.1f}%)")
        print(f"  + Gặp pain cốt lõi: {d['has_core_pain']}/{n_a} ({d['has_core_pain']/n_a*100:.1f}%)")

    return 0


if __name__ == "__main__":
    sys.exit(main())
