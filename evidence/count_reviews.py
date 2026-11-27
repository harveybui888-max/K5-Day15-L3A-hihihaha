"""Script đếm và kiểm chứng kết quả từ dữ liệu review công khai (Track D2).

Chạy lại:
    python evidence/count_reviews.py
    python evidence/count_reviews.py --csv evidence/reviews_cleaned.csv
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

DEFAULT_CSV = Path(__file__).resolve().parent / "reviews_cleaned.csv"


def format_pct(x: int, n: int) -> str:
    if n == 0:
        return "0.0%"
    return f"{(x / n) * 100:.1f}%"


def main() -> int:
    parser = argparse.ArgumentParser(description="Đếm và kiểm chứng review công khai cho Track D2.")
    parser.add_argument("--csv", type=Path, default=DEFAULT_CSV, help="File CSV chứa dữ liệu review.")
    args = parser.parse_args()

    csv_path = args.csv
    if not csv_path.exists():
        fallback_path = Path(__file__).resolve().parent / "reviews_sample.csv"
        if fallback_path.exists():
            csv_path = fallback_path
        else:
            print(f"[!] Không tìm thấy file dữ liệu: {csv_path}")
            return 1

    with csv_path.open("r", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))

    n = len(rows)
    if n == 0:
        print("[!] File không có dòng dữ liệu nào.")
        return 0

    star_counts = {i: 0 for i in range(1, 6)}
    for r in rows:
        try:
            s = int(r.get("rating", 0))
            if 1 <= s <= 5:
                star_counts[s] += 1
        except ValueError:
            pass

    food_count = sum(int(r.get("mentions_food_order", 0)) for r in rows)
    group_count = sum(int(r.get("is_group_order", 0)) for r in rows)
    diet_count = sum(int(r.get("has_dietary_or_allergy_issue", 0)) for r in rows)
    wrong_count = sum(int(r.get("has_wrong_item_or_note_ignored", 0)) for r in rows)
    fee_count = sum(int(r.get("has_fee_or_budget_issue", 0)) for r in rows)
    core_pain_count = sum(int(r.get("has_core_pain", 0)) for r in rows)

    print(f"File nguồn: {csv_path.name}")
    print(f"Tổng số review đã gán nhãn (Mẫu số N): {n}\n")

    print("| Phân bố đánh giá | Số lượng (x) | Tỷ lệ (%) |")
    print("|---|---|---|")
    for s in range(1, 6):
        print(f"| {s} sao ({s}★) | {star_counts[s]}/{n} | {format_pct(star_counts[s], n)} |")

    print("\n| Biến nghiên cứu | x / N | % | Ghi chú |")
    print("|---|---|---|---|")
    print(f"| Có đề cập trực tiếp đến đặt đồ ăn / quán ăn | {food_count}/{n} | {format_pct(food_count, n)} | Grab & ShopeeFood chiếm tỷ trọng cao |")
    print(f"| Nhắc tới đặt nhóm / đặt nhiều người | {group_count}/{n} | {format_pct(group_count, n)} | Đặt cho bạn bè, đi chung, ghép đơn |")
    print(f"| Ràng buộc dị ứng / ăn chay / kiêng cữ | {diet_count}/{n} | {format_pct(diet_count, n)} | Hiếm khi viết trên review chung của app |")
    print(f"| Giao sai món / shop giao không đúng / tự ý hủy | {wrong_count}/{n} | {format_pct(wrong_count, n)} | Sai hàng, sai món, ép nhận hàng |")
    print(f"| Vướng phí ship / phụ phí / đội giá thanh toán | {fee_count}/{n} | {format_pct(fee_count, n)} | Phí giao cao, voucher ảo, đội giá |")
    print(f"| Gặp ít nhất 1 trong 3 pain cốt lõi của bài toán | {core_pain_count}/{n} | {format_pct(core_pain_count, n)} | (Dị ứng/chay OR Sai món OR Phí ship/giá) |")

    print("\n--- 5 VÍ DỤ NGUYÊN VĂN MINH HỌA TỪ DỮ LIỆU THỰC TẾ ---")
    matched = [r for r in rows if int(r.get("has_core_pain", 0)) == 1 or int(r.get("is_group_order", 0)) == 1]
    for idx, r in enumerate(matched[:5], start=1):
        print(f"{idx}. [{r.get('review_id')}] {r.get('app_name')} ({r.get('rating')}★, {r.get('date')}):")
        print(f"   \"{r.get('review_text')}\"")

    return 0


if __name__ == "__main__":
    sys.exit(main())
