"""Nối model — chỗ DUY NHẤT trong bản chạy thử gọi model AI. NHÓM VIẾT phần gọi model thật.

Hợp đồng (giữ nguyên để khung đo được token):
    call_model(system: str, user: str) -> dict với 4 khoá
        "text":       str   chữ model trả về
        "model":      str   tên model đã gọi (để tra giá ở bảng giá model)
        "tokens_in":  int   số token vào, lấy từ trường usage trong phản hồi API — KHÔNG ước lượng
        "tokens_out": int   số token ra, gồm cả token suy luận / suy nghĩ nếu API tính riêng
    @model_call (từ tracing.py) tự ghi mỗi lần gọi vào trace; agent.py gọi call_model bao nhiêu lần
    cũng được, khung tự cộng token.
    Lỗi gọi model (hết lượt, sai key, mất mạng): cứ để exception bay ra — khung ghi lỗi vào cột error.

Chế độ giả (mặc định khi .env chưa có MODEL_PROVIDER, hoặc MODEL_PROVIDER=fake):
    trả một câu giả cố định, model "fake", token 0 — để luồng chạy hết từ trước CP2 (guide bước 3.2).
    Lượt `run.py eval` / `run.py simulate` chạy bằng model giả KHÔNG được tính.

Nối model thật: điền .env (chép từ .env.example), rồi viết nhánh gọi API ở dưới theo docs/connect-model.md
(có ví dụ OpenAI, Claude, model chạy trên máy, và cách nối nhà cung cấp khác). Không dán API key vào file này.
"""
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request

from tracing import model_call

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHOW_RAW = False  # đổi thành True để in nguyên phản hồi API khi cần kiểm tên trường
GEMINI_URL = "https://generativelanguage.googleapis.com/v1beta/models/%s:generateContent"
RETRY_STATUSES = {429, 503}
MAX_RETRIES = 2


def load_env(path=os.path.join(ROOT, ".env")):
    """Đọc file .env (KEY=VALUE mỗi dòng) vào biến môi trường, không ghi đè biến đã có. Khung — không cần sửa."""
    if not os.path.exists(path):
        return
    with open(path, encoding="utf-8-sig") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


load_env()
MODEL_PROVIDER = (os.environ.get("MODEL_PROVIDER") or "fake").strip().lower()
MODEL_NAME = (os.environ.get("MODEL_NAME") or "").strip()
API_KEY = (os.environ.get("API_KEY") or "").strip()
# Gateway định dạng OpenAI (chính hãng hoặc dịch vụ trung gian): ghi đè bằng OPENAI_BASE_URL trong .env
OPENAI_BASE_URL = (os.environ.get("OPENAI_BASE_URL") or "https://api.openai.com/v1").strip().rstrip("/")


def post_json(url: str, headers: dict, body: dict, timeout: int = 60) -> dict:
    """Gửi POST JSON bằng thư viện chuẩn, tự thử lại khi gặp lỗi nghẽn/timeout tạm thời."""
    payload = json.dumps(body).encode("utf-8")
    req_headers = dict({"Content-Type": "application/json"}, **headers)
    for attempt in range(MAX_RETRIES + 1):
        req = urllib.request.Request(url, data=payload, method="POST", headers=req_headers)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as response:
                data = json.loads(response.read().decode("utf-8"))
            break
        except urllib.error.HTTPError as error:
            detail = error.read().decode("utf-8", "replace")[:300]
            if error.code in RETRY_STATUSES and attempt < MAX_RETRIES:
                time.sleep(2 * (attempt + 1))
                continue
            raise RuntimeError("HTTP %d: %s" % (error.code, detail)) from None
        except TimeoutError:
            if attempt < MAX_RETRIES:
                time.sleep(2 * (attempt + 1))
                continue
            raise
    if SHOW_RAW:
        print(json.dumps(data, ensure_ascii=False, indent=2)[:3000])
    return data


def call_gemini(system: str, user: str) -> dict:
    """Gọi Gemini generateContent REST API, trả text và token thực từ usageMetadata."""
    if not MODEL_NAME:
        raise RuntimeError("Thiếu MODEL_NAME trong .env (vd: gemini-3.6-flash hoặc gemini-3.8-flash).")
    if not API_KEY:
        raise RuntimeError("Thiếu API_KEY trong .env.")
    model_id = MODEL_NAME.removeprefix("models/")
    url = GEMINI_URL % urllib.parse.quote(model_id, safe="")
    body = {"contents": [{"role": "user", "parts": [{"text": user}]}]}
    if system:
        body["systemInstruction"] = {"parts": [{"text": system}]}
    if model_id.startswith("gemini-3") and "flash" in model_id:
        body["generationConfig"] = {"thinkingConfig": {"thinkingLevel": "minimal"}}
    data = post_json(url, {"x-goog-api-key": API_KEY}, body)
    candidates = data.get("candidates") or []
    parts = (candidates[0].get("content") or {}).get("parts") or [] if candidates else []
    text = "".join(
        part.get("text", "")
        for part in parts
        if isinstance(part, dict) and not part.get("thought")
    )
    usage = data.get("usageMetadata") or {}
    tokens_in = int(usage.get("promptTokenCount") or 0)
    tokens_out = int(usage.get("candidatesTokenCount") or 0) + int(usage.get("thoughtsTokenCount") or 0)
    return {"text": text, "tokens_in": tokens_in, "tokens_out": tokens_out}


def call_openai(system: str, user: str) -> dict:
    """Gọi API định dạng OpenAI (chat/completions) — dùng được cho gateway trung gian cùng định dạng."""
    if not MODEL_NAME:
        raise RuntimeError("Thiếu MODEL_NAME trong .env (vd: gpt-4o).")
    if not API_KEY:
        raise RuntimeError("Thiếu API_KEY trong .env.")
    messages = ([{"role": "system", "content": system}] if system else []) + [{"role": "user", "content": user}]
    data = post_json(OPENAI_BASE_URL + "/chat/completions", {"Authorization": "Bearer " + API_KEY},
                     {"model": MODEL_NAME, "messages": messages})
    choices = data.get("choices") or [{}]
    message = choices[0].get("message") or {}
    usage = data.get("usage") or {}
    return {
        "text": message.get("content") or "",
        "tokens_in": int(usage.get("prompt_tokens") or 0),
        "tokens_out": int(usage.get("completion_tokens") or 0),
    }


@model_call
def call_model(system: str, user: str) -> dict:
    if MODEL_PROVIDER == "fake":
        last = (user.strip().splitlines() or [""])[-1]
        return {"text": "[câu trả lời giả — chưa nối model] " + last[:60], "model": "fake", "tokens_in": 0, "tokens_out": 0}
    if MODEL_PROVIDER == "gemini":
        result = call_gemini(system, user)
        return {
            "text": result["text"],
            "model": MODEL_NAME,
            "tokens_in": int(result["tokens_in"]),
            "tokens_out": int(result["tokens_out"]),
        }
    if MODEL_PROVIDER == "openai":
        result = call_openai(system, user)
        return {
            "text": result["text"],
            "model": MODEL_NAME,
            "tokens_in": int(result["tokens_in"]),
            "tokens_out": int(result["tokens_out"]),
        }
    raise NotImplementedError(
        "chưa viết phần gọi model thật cho MODEL_PROVIDER=%s trong codebase/ai.py — xem docs/connect-model.md"
        % MODEL_PROVIDER)
