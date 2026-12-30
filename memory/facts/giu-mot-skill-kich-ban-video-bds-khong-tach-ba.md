---
type: decision
provenance: user
origin: javis-learned
created: 2026-12-29
updated: 2026-12-29
---
Sếp đã cân nhắc tách `content-kich-ban-video-bds` thành 3 skill (brand phim, brand social, chuyển đổi) và chốt **giữ một skill**. Luật riêng từng dạng và bảng mood nằm trong `references/`. Chỉ tách khi mỗi dạng có người viết hoặc agent riêng, hoặc luật phình dài.

**Vì sao:** ba dạng dùng chung nhiều luật, và tách sẽ phải sửa chỗ gọi ở skill lập plan, workflow `qn-bds-chien-dich-tao-khach` và agent `core-content-pr` (29/12/2026).
