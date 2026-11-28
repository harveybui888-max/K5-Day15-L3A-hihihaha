"""Giao diện web cho bản chạy thử D2 — một file, chỉ dùng thư viện chuẩn.

  python web.py            mở http://localhost:8000 — form tiếng Việt → giỏ nháp đã kiểm
  python web.py 8080       chạy ở cổng khác

Gọi thẳng codebase/agent.py → answer() — cùng luồng với `python run.py`, chỉ thay lớp hiển thị.
Không đổi bất kỳ logic đánh giá nào; `.env` vẫn là chỗ cấu hình model (xem docs/connect-model.md).
"""
import json
import os
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "codebase"))

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

import tracing  # noqa: E402
from agent import answer  # noqa: E402

INDEX = os.path.join(ROOT, "web", "index.html")
PRO = os.path.join(ROOT, "web", "pro.html")


def run_answer(text: str) -> dict:
    tracing.begin("web")
    result = answer(text)
    stats, _ = tracing.end()
    return {
        "ok": True,
        "output": result.get("output", ""),
        "stats": {
            "models": stats.get("models", []),
            "model_calls": stats.get("model_calls", 0),
            "tool_calls": stats.get("tool_calls", 0),
            "tokens_in": stats.get("tokens_in", 0),
            "tokens_out": stats.get("tokens_out", 0),
        },
    }


class Handler(BaseHTTPRequestHandler):
    def _send(self, code: int, body: bytes, ctype: str):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            with open(INDEX, "rb") as f:
                self._send(200, f.read(), "text/html; charset=utf-8")
        elif self.path in ("/pro", "/pro.html"):
            with open(PRO, "rb") as f:
                self._send(200, f.read(), "text/html; charset=utf-8")
        else:
            self._send(404, '{"ok":false,"error":"không có đường dẫn này"}', "application/json; charset=utf-8")

    def do_POST(self):
        if self.path != "/api/answer":
            self._send(404, '{"ok":false,"error":"không có đường dẫn này"}', "application/json; charset=utf-8")
            return
        try:
            length = int(self.headers.get("Content-Length", 0))
            payload = json.loads(self.rfile.read(length).decode("utf-8"))
            text = str(payload.get("text", ""))
            if not text.strip():
                raise ValueError("thiếu trường text")
            result = run_answer(text)
            self._send(200, json.dumps(result, ensure_ascii=False).encode("utf-8"), "application/json; charset=utf-8")
        except Exception as e:  # lỗi gọi model (hết lượt, sai key…) — trả 500 kèm lời rõ ràng
            msg = "%s: %s" % (type(e).__name__, e)
            self._send(500, json.dumps({"ok": False, "error": msg}, ensure_ascii=False).encode("utf-8"),
                       "application/json; charset=utf-8")

    def log_message(self, fmt, *args):  # im lặng log truy cập để demo sạch console
        pass


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print("Giao diện web D2 — mở http://localhost:%d  (Ctrl+C để dừng)" % port)
    print("Model: đọc từ .env — chưa nối model thì trả câu giả (xem docs/connect-model.md).")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nĐã dừng.")


if __name__ == "__main__":
    main()
