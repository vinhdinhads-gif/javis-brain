---
type: decision
provenance: user
origin: javis-learned
created: 2026-12-29
updated: 2026-12-29
---
Sếp quyết ngày 29/12/2026: không cài môi trường riêng cho bộ SEO, sửa bộ chạy để dùng thư viện Python chung (Python 3.12) và chấp nhận trùng numpy, PyYAML. Chỗ sửa nằm ở `seo-tong-quat-2/scripts/runtime.py` kèm file đánh dấu `use-system-python`; nếu pack SEO cập nhật có thể bị ghi đè, khi đó sửa lại.

**Áp dụng:** không chạy `/seo setup`; thiếu thư viện thì cài vào Python chung sau khi đối chiếu trùng.
