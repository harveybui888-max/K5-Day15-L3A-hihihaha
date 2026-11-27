"""Script thu thập dữ liệu review công khai từ Google Play Store cho bài lab AI20K Track D2.

Sử dụng:
    python scripts/crawl_reviews.py --count 100
    python scripts/crawl_reviews.py --count 10 --dry-run
"""

from __future__ import annotations

import argparse
import csv
import logging
import sys
import time
from pathlib import Path
from typing import Any

from google_play_scraper import Sort, reviews

# Cấu hình logging
logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s] %(levelname)s: %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("crawl_reviews")

# Định nghĩa các ứng dụng mục tiêu theo sampling-methodology.md
TARGET_APPS: dict[str, dict[str, str]] = {
    "Grab": {
        "package_id": "com.grabtaxi.passenger",
        "prefix": "GP-GRAB",
        "app_name": "Grab",
    },
    "Shopee": {
        "package_id": "com.shopee.vn",
        "prefix": "GP-SHOPEE",
        "app_name": "Shopee",
    },
    "ShopeeFood": {
        "package_id": "com.deliverynow",
        "prefix": "GP-NOW",
        "app_name": "ShopeeFood (Now)",
    },
}

DATA_DIR = Path(__file__).resolve().parent.parent / "evidence"
RAW_CSV_PATH = DATA_DIR / "reviews_raw.csv"


def crawl_app_reviews(
    package_id: str,
    prefix: str,
    app_name: str,
    target_count: int = 100,
    max_retries: int = 3,
    backoff_factor: float = 2.0,
) -> list[dict[str, Any]]:
    """Cào review từ Google Play với phân trang, retry và rate limiting."""
    logger.info(f"Đang bắt đầu cào dữ liệu cho {app_name} ({package_id}), mục tiêu: {target_count} review...")
    collected_reviews: list[dict[str, Any]] = []
    continuation_token = None
    batch_size = min(target_count, 100)

    retry_count = 0
    current_delay = 1.0

    while len(collected_reviews) < target_count:
        try:
            result, continuation_token = reviews(
                package_id,
                lang="vi",
                country="vn",
                sort=Sort.NEWEST,
                count=batch_size,
                continuation_token=continuation_token,
            )

            if not result:
                logger.warning(f"Không còn review nào được trả về cho {app_name}.")
                break

            for item in result:
                # Ẩn danh: không lưu userName hay userImage (tuân thủ privacy)
                date_val = item.get("at")
                date_str = date_val.strftime("%Y-%m-%d") if date_val else ""
                
                rev_idx = len(collected_reviews) + 1
                review_record = {
                    "review_id": f"{prefix}-{rev_idx:04d}",
                    "platform": "Google Play",
                    "app_name": app_name,
                    "package_id": package_id,
                    "rating": int(item.get("score") or 0),
                    "date": date_str,
                    "review_text": (item.get("content") or "").strip(),
                    "thumbs_up_count": int(item.get("thumbsUpCount") or 0),
                    "review_created_version": item.get("reviewCreatedVersion") or "",
                }
                collected_reviews.append(review_record)
                if len(collected_reviews) >= target_count:
                    break

            logger.info(f"Đã lấy {len(collected_reviews)}/{target_count} review cho {app_name}.")
            # Reset retry
            retry_count = 0
            current_delay = 1.0

            if not continuation_token:
                logger.info(f"Hết phân trang cho {app_name}.")
                break

            # Rate limit polite delay
            time.sleep(1.0)

        except Exception as e:
            retry_count += 1
            logger.warning(f"Lỗi khi cào {app_name} (lần thử {retry_count}/{max_retries}): {e}")
            if retry_count > max_retries:
                logger.error(f"Đã thử lại {max_retries} lần không thành công cho {app_name}. Dừng lại với số lượng hiện tại.")
                break
            time.sleep(current_delay)
            current_delay *= backoff_factor

    return collected_reviews


def save_raw_csv(all_reviews: list[dict[str, Any]], output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "review_id",
        "platform",
        "app_name",
        "package_id",
        "rating",
        "date",
        "review_text",
        "thumbs_up_count",
        "review_created_version",
    ]
    with output_path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(all_reviews)
    logger.info(f"Đã lưu thành công {len(all_reviews)} review vào {output_path}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Google Play Review Crawler")
    parser.add_argument("--count", type=int, default=100, help="Số lượng review mục tiêu cho mỗi ứng dụng")
    parser.add_argument("--dry-run", action="store_true", help="Chạy thử nghiệm với 10 review mỗi app")
    args = parser.parse_args()

    target_count = 10 if args.dry_run else args.count

    all_results: list[dict[str, Any]] = []
    for key, info in TARGET_APPS.items():
        try:
            app_reviews = crawl_app_reviews(
                package_id=info["package_id"],
                prefix=info["prefix"],
                app_name=info["app_name"],
                target_count=target_count,
            )
            all_results.extend(app_reviews)
        except Exception as e:
            logger.error(f"Lỗi không xử lý được khi cào {key}: {e}")

    logger.info(f"Tổng số review thu thập được trên toàn bộ ứng dụng: {len(all_results)}")
    save_raw_csv(all_results, RAW_CSV_PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
