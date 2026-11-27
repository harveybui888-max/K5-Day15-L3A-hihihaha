import csv
from collections import Counter

with open("evidence/reviews_cleaned.csv", "r", encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))

print(f"Total cleaned reviews: {len(rows)}")

# Print 20 reviews across apps
for app in ["Grab", "Shopee", "ShopeeFood (Now)"]:
    print(f"\n=== Mẫu review của {app} ===")
    app_rows = [r for r in rows if r["app_name"] == app]
    for r in app_rows[:8]:
        print(f"[{r['review_id']}] {r['rating']}* ({r['date']}): {r['review_text']}")
