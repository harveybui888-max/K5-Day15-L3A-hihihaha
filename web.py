"""Giao diện web cho bản chạy thử D2 — một file, chỉ dùng thư viện chuẩn.

  python web.py            mở http://localhost:8000 — form tiếng Việt → giỏ nháp đã kiểm
  python web.py 8080       chạy ở cổng khác

Gọi thẳng codebase/agent.py → answer() — cùng luồng với `python run.py`, chỉ thay lớp hiển thị.
Không đổi bất kỳ logic đánh giá nào; `.env` vẫn là chỗ cấu hình model (xem docs/connect-model.md).
"""
import hashlib
import json
import os
import re
import secrets
import sys
import uuid
from http.cookies import SimpleCookie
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
AUTH = os.path.join(ROOT, "web", "auth.html")

# ── Auth demo: lưu trong RAM của phiên server (không ghi đĩa, không dữ liệu thật) ──
# email → {"name": str, "salt": hex, "hash": hex}
USERS: dict = {}
# token → email
SESSIONS: dict = {}
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def hash_password(password: str, salt: str) -> str:
    return hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), bytes.fromhex(salt), 60_000).hex()


def auth_user(handler) -> dict | None:
    """Đọc cookie sid → trả {"name","email"} nếu phiên còn hợp lệ."""
    cookie = SimpleCookie(handler.headers.get("Cookie", ""))
    token = cookie.get("sid").value if "sid" in cookie else ""
    email = SESSIONS.get(token or "")
    user = USERS.get(email)
    if not user:
        return None
    return {"name": user["name"], "email": email}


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
    def _send(self, code: int, body: bytes, ctype: str, cookies=None):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        for c in (cookies or []):
            self.send_header("Set-Cookie", c)
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            with open(INDEX, "rb") as f:
                self._send(200, f.read(), "text/html; charset=utf-8")
        elif self.path in ("/pro", "/pro.html"):
            with open(PRO, "rb") as f:
                self._send(200, f.read(), "text/html; charset=utf-8")
        elif self.path in ("/auth", "/auth.html"):
            with open(AUTH, "rb") as f:
                self._send(200, f.read(), "text/html; charset=utf-8")
        elif self.path == "/api/auth/me":
            user = auth_user(self)
            self._send(200, json.dumps({"ok": True, "user": user}, ensure_ascii=False).encode("utf-8"),
                       "application/json; charset=utf-8")
        else:
            self._send(404, '{"ok":false,"error":"không có đường dẫn này"}', "application/json; charset=utf-8")

    def do_POST_auth(self, payload: dict) -> dict:
        action = self.path.rsplit("/", 1)[-1]
        if action == "register":
            name = str(payload.get("name", "")).strip()
            email = str(payload.get("email", "")).strip().lower()
            password = str(payload.get("password", ""))
            if not name or len(name) > 60:
                raise ValueError("Tên cần 1–60 ký tự")
            if not EMAIL_RE.match(email):
                raise ValueError("Email chưa đúng định dạng")
            if len(password) < 6:
                raise ValueError("Mật khẩu cần tối thiểu 6 ký tự")
            if email in USERS:
                raise ValueError("Email này đã đăng ký — hãy đăng nhập")
            salt = secrets.token_hex(16)
            USERS[email] = {"name": name, "salt": salt, "hash": hash_password(password, salt)}
            token = uuid.uuid4().hex
            SESSIONS[token] = email
            return ({"ok": True, "user": {"name": name, "email": email}, "created": True},
                    ["sid=%s; Path=/; HttpOnly; SameSite=Lax" % token])
        if action == "login":
            email = str(payload.get("email", "")).strip().lower()
            password = str(payload.get("password", ""))
            user = USERS.get(email)
            if not user or hash_password(password, user["salt"]) != user["hash"]:
                raise ValueError("Email hoặc mật khẩu chưa đúng")
            token = uuid.uuid4().hex
            SESSIONS[token] = email
            return ({"ok": True, "user": {"name": user["name"], "email": email}},
                    ["sid=%s; Path=/; HttpOnly; SameSite=Lax" % token])
        if action == "logout":
            cookie = SimpleCookie(self.headers.get("Cookie", ""))
            token = cookie.get("sid").value if "sid" in cookie else ""
            SESSIONS.pop(token or "", None)
            return {"ok": True}, ["sid=; Path=/; Max-Age=0"]
        raise ValueError("không hiểu lệnh auth")

    def do_POST(self):
        if self.path != "/api/answer" and not self.path.startswith("/api/auth/"):
            self._send(404, '{"ok":false,"error":"không có đường dẫn này"}', "application/json; charset=utf-8")
            return
        try:
            length = int(self.headers.get("Content-Length", 0))
            payload = json.loads(self.rfile.read(length).decode("utf-8", errors="replace")) if length else {}
            if self.path.startswith("/api/auth/"):
                result, cookies = self.do_POST_auth(payload)
                self._send(200, json.dumps(result, ensure_ascii=False).encode("utf-8"),
                           "application/json; charset=utf-8", cookies)
                return
            text = str(payload.get("text", ""))
            if not text.strip():
                raise ValueError("thiếu trường text")
            result = run_answer(text)
            self._send(200, json.dumps(result, ensure_ascii=False).encode("utf-8"), "application/json; charset=utf-8")
        except ValueError as e:  # dữ liệu đầu vào không hợp lệ (auth / đầu vào trống)
            self._send(400, json.dumps({"ok": False, "error": str(e)}, ensure_ascii=False).encode("utf-8"),
                       "application/json; charset=utf-8")
        except Exception as e:  # lỗi gọi model (hết lượt, sai key, mất mạng…)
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
