"""Script đếm và kiểm chứng kết quả khảo sát (Track D2, bước 1.2).

Chạy lại:
    python evidence/survey/count_survey.py
    python evidence/survey/count_survey.py --csv evidence/survey/results.csv

Giả thuyết cần kiểm (evidence/hypothesis.md):
  - ≥10/20 người khảo sát từng đặt hộ cho ≥4 người;
  - trong số đó ≥50% kể được ≥1 lần trong 2 tháng qua bị sai món (vi phạm chay/dị ứng)
    hoặc tổng vượt ngân sách vì quên phí ship.
"""

from __future__ import annotations

import argparse
import csv
import re
import statistics
import sys
from pathlib import Path

DEFAULT_CSV = Path(__file__).resolve().parent / "results.csv"

# Cột trong results.csv có khoảng trắng thừa trong tên → map qua câu hỏi.
COLUMN_KEYS = {
    "1. Bạn là": "q1",
    "2. Trong 6 tháng qua": "q2",
    "3. Lần gần nhất": "q3",
    "4. Lần đó có bao nhiêu người ăn": "q4",
    "5. Lần đó có người ăn chay hoặc dị ứng": "q5",
    "6. Lần đó bạn chọn món": "q6",
    "7. Nhóm từng gặp sự cố": "q7",
    "8. Chuyện đó xử lý": "q8",
    "9. Điều gì khó chịu nhất": "q9",
}

# Câu 3: lần gần nhất đặt hộ → nhóm mốc thời gian, và có nằm trong 2 tháng qua không.
RECENCY = {
    "Trong 7 ngày qua": ("≤7 ngày", True),
    "8–30 ngày trước": ("8–30 ngày", True),
    "Trên 1 đến 2 tháng trước": ("1–2 tháng", True),
    "Trên 2 đến 6 tháng trước": ("2–6 tháng", False),
    "Không nhớ rõ.": ("không nhớ", False),
}

# Câu 9: gán chủ đề cho câu trả lời tự do bằng từ khoá (chạy lại được).
# Từ khoá gồm cả dạng viết không dấu thường gặp trong phiếu (vd "sai ten mon").
THEME_KEYWORDS = [
    ("gom lựa chọn / yêu cầu từng người (mất thời gian, dễ bỏ sót)",
     ["gom", "từng người", "từng món", "bỏ xót", "bỏ sót", "mỗi người 1",
      "đợi từng người", "quên yêu cầu", "lựa chọn khác nhau",
      "nhieu nguoi", "miss thong tin"]),
    ("vi phạm yêu cầu riêng / ghi chú (vd: sót hành)", ["gắp hành", "không bảo không"]),
    ("sai/thiếu/thừa món (không đúng so với đặt)",
     ["sai món", "thiếu món", "sai ten", "khong dung", "thua mon"]),
    ("phí ship / thiếu thông tin giá", ["phí ship", "phí giao", "ngân sách", "giá"]),
    ("đổi ý / phải hủy đặt lại", ["đổi ý", "hủy đặt lại"]),
    ("không thấy gì khó chịu", ["bình thường"]),
]


def format_pct(x: int, n: int) -> str:
    if n == 0:
        return "0.0%"
    return f"{(x / n) * 100:.1f}%"


def normalize(row: dict) -> dict:
    out = {}
    for k, v in row.items():
        key = (k or "").strip()
        col = next((name for prefix, name in COLUMN_KEYS.items() if key.startswith(prefix)), None)
        if col:
            out[col] = (v or "").strip()
    return out


def split_multi(value: str) -> list[str]:
    return [p.strip() for p in value.split(";") if p.strip()]


def classify_incident(item: str) -> str:
    low = item.lower()
    if "không gặp" in low or "chưa gặp" in low:
        return "không gặp sự cố"
    if "chay/dị ứng" in low:
        return "chay/dị ứng nhận món không ăn được"
    if "vượt ngân sách" in low:
        return "vượt ngân sách vì quên phí ship"
    if "hủy đặt lại" in low or "sửa đơn" in low:
        return "phải sửa đơn / hủy đặt lại"
    if "thiếu món" in low:
        return "thiếu món"
    if low == "sai món":
        return "sai món"
    return f"khác: {item}"


def classify_theme(value: str) -> str:
    low = value.lower()
    for theme, keywords in THEME_KEYWORDS:
        if any(k in low for k in keywords):
            return theme
    return "khác"


def parse_minutes(value: str):
    m = re.search(r"(\d+)\s*(?:p|phút)", value.lower())
    if m:
        return int(m.group(1))
    return None


def main() -> int:
    # Windows console mặc định cp1252 → in tiếng Việt bị UnicodeEncodeError.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Đếm và kiểm chứng kết quả khảo sát Track D2.")
    parser.add_argument("--csv", type=Path, default=DEFAULT_CSV, help="File CSV kết quả khảo sát.")
    args = parser.parse_args()

    if not args.csv.exists():
        print(f"[!] Không tìm thấy file dữ liệu: {args.csv}")
        return 1

    with args.csv.open("r", encoding="utf-8-sig") as f:
        rows = [normalize(r) for r in csv.DictReader(f)]
    # Số phiếu = thứ tự dòng trong CSV (1..n_total), khớp "phiếu khảo sát N" trong evidence/summary.md.
    for phieu, r in enumerate(rows, start=1):
        r["phieu"] = phieu

    n_total = len(rows)
    valid = [r for r in rows if r.get("q2") == "Có"]
    screened_out = n_total - len(valid)
    n = len(valid)
    print(f"File nguồn: {args.csv.name}")
    print(f"Tổng số phiếu: {n_total} · qua câu lọc (q2='Có', từng đặt hộ nhóm ≥4 trong 6 tháng): {n} · bị loại: {screened_out}\n")

    # Câu 4: quy mô nhóm lần gần nhất.
    sizes = []
    for r in valid:
        try:
            sizes.append(int(r.get("q4", "")))
        except ValueError:
            pass
    ge4 = sum(1 for s in sizes if s >= 4)
    print(f"| Câu 4 — quy mô nhóm lần gần nhất | x / n | % |")
    print(f"|---|---|---|")
    print(f"| Nhóm ≥4 người | {ge4}/{n} | {format_pct(ge4, n)} |")
    if sizes:
        print(f"| Nhỏ nhất – lớn nhất – trung vị | {min(sizes)} – {max(sizes)} – {statistics.median(sizes)} người | | |\n")

    # Câu 3: lần gần nhất.
    print(f"| Câu 3 — lần gần nhất đặt hộ | x / n | % | Trong 2 tháng qua? |")
    print(f"|---|---|---|---|")
    recency_counts = {}
    within_2m_flags = {}
    for r in valid:
        label, within = RECENCY.get(r.get("q3", ""), ("không rõ", False))
        recency_counts[label] = recency_counts.get(label, 0) + 1
    for answer, (label, within) in RECENCY.items():
        c = recency_counts.get(label, 0)
        print(f"| {label} | {c}/{n} | {format_pct(c, n)} | {'✓' if within else '✗'} |")
    print()

    # Câu 5: chay / dị ứng trong nhóm.
    print(f"| Câu 5 — lần gần nhất có người ăn chay/dị ứng không | x / n | % |")
    print(f"|---|---|---|")
    q5_counts = {}
    for r in valid:
        q5_counts[r.get("q5", "không rõ")] = q5_counts.get(r.get("q5", "không rõ"), 0) + 1
    for k in ["Có cả hai trường hợp", "Chỉ có người dị ứng thực phẩm", "Không có trường hợp nào", "Không rõ"]:
        if k in q5_counts:
            print(f"| {k} | {q5_counts[k]}/{n} | {format_pct(q5_counts[k], n)} |")
    has_diet = sum(c for k, c in q5_counts.items() if k in ("Có cả hai trường hợp", "Chỉ có người dị ứng thực phẩm", "Chỉ có người ăn chay"))
    print(f"| Có ít nhất 1 người chay hoặc dị ứng | {has_diet}/{n} | {format_pct(has_diet, n)} | \n")

    # Câu 6: cách chọn món.
    print(f"| Câu 6 — cách chọn món lần gần nhất | x / n | % |")
    print(f"|---|---|---|")
    q6_counts = {}
    for r in valid:
        for item in split_multi(r.get("q6", "")):
            q6_counts[item] = q6_counts.get(item, 0) + 1
    for k, c in sorted(q6_counts.items(), key=lambda kv: -kv[1]):
        print(f"| {k} | {c}/{n} | {format_pct(c, n)} |")
    print()

    # Câu 7: sự cố từng gặp.
    print(f"| Câu 7 — sự cố từng gặp khi đặt hộ | x / n | % |")
    print(f"|---|---|---|")
    incident_flags = {}  # phiếu -> set loại sự cố
    any_incident = 0
    none_count = 0
    q7_counts = {}
    for r in valid:
        kinds = set()
        has_none = False
        for item in split_multi(r.get("q7", "")):
            kind = classify_incident(item)
            if kind == "không gặp sự cố":
                has_none = True
                continue
            if kind.startswith("khác:"):
                kind = "khác (ghi chú riêng bị bỏ qua)"
            kinds.add(kind)
            q7_counts[kind] = q7_counts.get(kind, 0) + 1
        incident_flags[id(r)] = kinds
        if has_none and not kinds:
            none_count += 1
        elif kinds:
            any_incident += 1
    for k, c in sorted(q7_counts.items(), key=lambda kv: -kv[1]):
        print(f"| {k} | {c}/{n} | {format_pct(c, n)} |")
    print(f"| Từng gặp ít nhất 1 sự cố | {any_incident}/{n} | {format_pct(any_incident, n)} |")
    print(f"| Không gặp sự cố nào | {none_count}/{n} | {format_pct(none_count, n)} |")
    print()

    # Câu 8: thời gian xử lý sự cố.
    minutes = [(r.get("q8", ""), parse_minutes(r.get("q8", ""))) for r in valid]
    numeric = [m for _, m in minutes if m is not None]
    no_handling = sum(1 for r in valid if "không cần xử lý" in r.get("q8", "").lower() or "k cần xử lý" in r.get("q8", "").lower())
    if numeric:
        print(f"Câu 8 — thời gian xử lý: có số: {len(numeric)}/{n} phiếu · trung vị {statistics.median(numeric):.0f} phút · trung bình {statistics.mean(numeric):.1f} phút · không xử lý: {no_handling}/{n} phiếu.\n")

    # Câu 9: chủ đề khó chịu nhất.
    print(f"| Câu 9 — điều khó chịu nhất khi đặt hộ cho nhóm | x / n | % |")
    print(f"|---|---|---|")
    theme_counts = {}
    for r in valid:
        theme = classify_theme(r.get("q9", ""))
        theme_counts[theme] = theme_counts.get(theme, 0) + 1
    for k, c in sorted(theme_counts.items(), key=lambda kv: -kv[1]):
        print(f"| {k} | {c}/{n} | {format_pct(c, n)} |")
    print()

    # Kiểm giả thuyết.
    HYP_TYPES = {"sai món", "chay/dị ứng nhận món không ăn được", "vượt ngân sách vì quên phí ship"}
    hyp_ever = 0
    hyp_strict = 0
    hyp_ever_ids = []
    hyp_strict_ids = []
    note_violation_ever = 0
    for r in valid:
        idx = r["phieu"]
        kinds = incident_flags[id(r)]
        note_hit = any("khác" in k for k in kinds)
        hyp_hit = bool(kinds & HYP_TYPES)
        within = RECENCY.get(r.get("q3", ""), ("", False))[1]
        if hyp_hit:
            hyp_ever += 1
            hyp_ever_ids.append(idx)
        if hyp_hit and within:
            hyp_strict += 1
            hyp_strict_ids.append(idx)
        if (hyp_hit or note_hit) and not hyp_hit:
            note_violation_ever += 1
    print("--- KIỂM GIẢ THUYẾT (evidence/hypothesis.md) ---")
    print(f"Điều kiện 1 — ≥10/20 từng đặt hộ nhóm ≥4 người: {n}/{n_total} ({format_pct(n, n_total)}) → {'ĐẠT' if n >= 10 else 'KHÔNG ĐẠT'}")
    print(f"Điều kiện 2a — từng gặp sai món / chay-dị ứng / vượt ngân sách phí ship (không giới hạn thời gian): {hyp_ever}/{n} ({format_pct(hyp_ever, n)}) → phiếu số {hyp_ever_ids} → {'ĐẠT ≥50%' if hyp_ever * 2 >= n else 'KHÔNG ĐẠT'}")
    print(f"Điều kiện 2b — như 2a nhưng lần gần nhất trong 2 tháng qua: {hyp_strict}/{n} ({format_pct(hyp_strict, n)}) → phiếu số {hyp_strict_ids} → {'ĐẠT ≥50%' if hyp_strict * 2 >= n else 'KHÔNG ĐẠT'}")
    print(f"Ghi chú — thêm các phiếu chỉ vi phạm ghi chú riêng (vd sót 'không hành'): +{note_violation_ever} phiếu")

    return 0


if __name__ == "__main__":
    sys.exit(main())
