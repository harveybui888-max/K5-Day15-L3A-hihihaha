# DESIGN SYSTEM — DatDonNhom Pro (bản demo impress)

> Sinh từ ui-ux-pro-max `--design-system --variance 8 --motion 8` — bản override cho trang demo chính.

- **Pattern:** Product Demo + Features — hero + mockup sản phẩm ngay giữa trang + feature breakdown
- **Style:** Bento Grids — Apple-style, modular, thẻ bo tròn, sạch, hierarchy rõ
- **Colors:** primary `#7C3AED` (AI purple) · secondary `#6366F1` · accent/CTA `#EC4899` (pink) · bg `#FAF5FF` · fg `#0F172A` · muted `#F7F3FD` · border `#EFE7FC` · destructive `#DC2626`
- **Typography:** Playfair Display SC (display/serif, emotional) + Karla (body) — mood nhà hàng, foodie
- **Effects:** hover scale 1.02, soft shadow expansion, smooth layout shifts, content reveal khi cuộn
- **Motion (Complex 8/10):** page reveal choreography, stagger cards, số đếm lên (count-up), ping animation, gradient mesh header — tôn trọng `prefers-reduced-motion`
- **Avoid:** ảnh chất lượng thấp, icon emoji (dùng SVG inline), khoảng trống chết, chi tiết thừa

## Trang demo chính (`web/pro.html`) khác gì `web/index.html` (form cũ)

- index.html giữ nguyên — vẫn là lớp form gọn để test nhanh logic (giữ lại, không xoá)
- pro.html: một trang cuộn được gồm Hero → Live Demo (bento app) → Cách guardrail chặn (3 lớp animate) → Số liệu (count-up) → kết luận + repo link
- Cùng gọi `POST /api/answer` như cũ — logic đánh giá không đổi
