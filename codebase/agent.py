"""Luồng lập giỏ D2 cho CP2. Phần triển khai: Bùi Quang Huy."""
import json

from ai import call_model
from tools import load_menu
from tracing import note

MAX_PEOPLE = 6
SUPPORTED_ALLERGENS = {"peanut", "soy"}
DEMO_REQUEST = {
    "budget": 300000,
    "people": [{"vegetarian": True}, {"avoid": ["peanut"]}, {}, {}, {}],
}
SYSTEM = (
    "Chọn đúng một mã món cho mỗi người theo thứ tự đầu vào. "
    "Chỉ trả JSON dạng {\"items\":[\"ma-mon\"]}. Chỉ dùng mã trong danh sách "
    "phù hợp của từng người và tính tổng giá gồm phí giao."
)
INPUT_HELP = (
    'Nhập JSON một dòng, ví dụ {"budget":300000,"people":'
    '[{"vegetarian":true},{"avoid":["peanut"]},{},{},{}]}, hoặc nhập demo. '
    "Dùng mã dị nguyên như peanut, soy. Ngân sách tính bằng đồng. "
    "Mỗi người chỉ nhận khoá vegetarian và avoid. "
    "Ràng buộc chay/dị ứng được kiểm bằng code và không thể bỏ qua."
)


def parse_request(text: str) -> dict:
    request = DEMO_REQUEST if text.strip().lower() == "demo" else json.loads(text)
    if not isinstance(request, dict) or set(request) != {"budget", "people"}:
        raise ValueError("Đầu vào cần đúng hai khoá budget và people.")
    budget, people = request["budget"], request["people"]
    if type(budget) is not int or budget <= 0:
        raise ValueError("budget cần là số nguyên dương, tính bằng đồng.")
    if not isinstance(people, list) or not people:
        raise ValueError("people cần là danh sách 1–%d người." % MAX_PEOPLE)
    if len(people) > MAX_PEOPLE:
        raise ValueError("Lát cắt này hỗ trợ tối đa %d người một đơn; nhóm lớn hơn hãy tách đơn." % MAX_PEOPLE)
    for person in people:
        if not isinstance(person, dict) or set(person) - {"vegetarian", "avoid"}:
            raise ValueError("Mỗi người chỉ nhận khoá vegetarian và avoid, ví dụ {\"avoid\":[\"peanut\"]}.")
        if type(person.get("vegetarian", False)) is not bool:
            raise ValueError("vegetarian cần là true hoặc false.")
        avoid = person.get("avoid", [])
        if not isinstance(avoid, list) or any(
            not isinstance(name, str) or not name.strip() for name in avoid
        ):
            raise ValueError("avoid cần là danh sách mã dị nguyên, ví dụ [\"peanut\"].")
    return request


def eligible(item: dict, person: dict) -> bool:
    if person.get("vegetarian") and item.get("vegetarian") is not True:
        return False
    avoid = {name.strip().casefold() for name in person.get("avoid", [])}
    if not avoid:
        return True
    if not avoid <= SUPPORTED_ALLERGENS:
        return False
    allergens = item.get("allergens")
    cross_contact = item.get("cross_contact")
    if not isinstance(allergens, list) or not isinstance(cross_contact, list):
        return False
    known = {name.casefold() for name in allergens + cross_contact}
    return avoid.isdisjoint(known)


def model_choices(text: str, options: list) -> list | None:
    try:
        proposal = json.loads(text)["items"]
    except (ValueError, TypeError, KeyError):
        return None
    if not isinstance(proposal, list) or len(proposal) != len(options):
        return None
    chosen = [
        next((item for item in candidates if item["id"] == item_id), None)
        for item_id, candidates in zip(proposal, options)
    ]
    return None if any(item is None for item in chosen) else chosen


def answer(text: str) -> dict:
    try:
        request = parse_request(text)
    except json.JSONDecodeError:
        note("dừng: đầu vào không đọc được")
        return {"output": "Chưa đọc được yêu cầu. " + INPUT_HELP}
    except ValueError as error:
        note("dừng: " + str(error))
        return {"output": "%s %s" % (error, INPUT_HELP)}

    menu = load_menu()
    fee, budget = menu["delivery_fee"], request["budget"]
    options = [
        [item for item in menu["items"] if eligible(item, person)]
        for person in request["people"]
    ]
    if any(not candidates for candidates in options):
        no_data = sorted({
            name.strip().casefold()
            for person in request["people"]
            for name in person.get("avoid", [])
            if name.strip().casefold() not in SUPPORTED_ALLERGENS
        })
        if no_data:
            listed = ", ".join(no_data)
            known = ", ".join(sorted(SUPPORTED_ALLERGENS))
            note("dừng: dị nguyên ngoài dữ liệu")
            return {"output": (
                "Chưa kiểm được ràng buộc tránh %s: menu mẫu chỉ có dữ liệu dị nguyên %s "
                "nên không thể xác nhận món nào an toàn với người tránh %s. "
                "Hãy bổ sung dữ liệu món từ quán hoặc đổi quán." % (listed, known, listed))}
        note("dừng: thiếu món phù hợp")
        return {"output": "Menu mẫu thiếu món phù hợp cho ít nhất một người. Hãy đổi quán hoặc bổ sung dữ liệu món."}

    cheapest = [min(candidates, key=lambda item: item["price"]) for candidates in options]
    minimum = sum(item["price"] for item in cheapest) + fee
    if minimum > budget:
        note("dừng: chi phí tối thiểu vượt ngân sách")
        return {"output": f"Giỏ phù hợp rẻ nhất là {minimum:,} đ (gồm phí giao), vượt ngân sách {budget:,} đ. Hãy nới ngân sách, bớt người hoặc đổi quán."}

    context = {"budget": budget, "delivery_fee": fee, "options": options}
    response = call_model(SYSTEM, json.dumps(context, ensure_ascii=False))
    chosen = model_choices(response["text"], options)
    if chosen is None or sum(item["price"] for item in chosen) + fee > budget:
        note("đề xuất model không hợp lệ, dùng giỏ rẻ nhất đã kiểm")
        chosen = cheapest

    total = sum(item["price"] for item in chosen) + fee
    lines = [f"Giỏ nháp từ menu giả của {menu['restaurant']}"]
    lines.extend(
        f"Người {index}: {item['name']} ({item['id']}) — {item['price']:,} đ"
        for index, item in enumerate(chosen, start=1)
    )
    lines.append(f"Phí giao: {fee:,} đ · Tổng: {total:,} đ / ngân sách {budget:,} đ.")
    lines.append("Người đặt duyệt giỏ. Với dị ứng, xác nhận thành phần và nguy cơ tiếp xúc chéo với quán trước khi đặt.")
    return {"output": "\n".join(lines)}
