"""Công cụ đọc menu giả dành cho bản chạy thử D2."""
import json
from pathlib import Path

from tracing import tool

MENU_PATH = Path(__file__).resolve().parents[1] / "data" / "menu-demo.json"


@tool
def load_menu() -> dict:
    """Đọc menu. Input: không có. Output: quán, phí giao và món. Không tác động ra ngoài."""
    return json.loads(MENU_PATH.read_text(encoding="utf-8"))
