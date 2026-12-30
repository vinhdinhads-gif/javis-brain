---
type: decision
created: 2026-12-29
updated: 2026-12-29
source: chat 2026-12-29 (19c28a51)
---
Sếp chốt: không sửa, không đổi code Javis. Chỉ được thay đổi phần của công ty: skill (đặt tên, frontmatter, markdown), tên agent, team, phòng ban, quy trình.

**Vì sao:** Javis là hệ thống cập nhật thường xuyên.

**Áp dụng:** không đụng `server/`, `system/` và code khác của app; không đổi tên hay sửa các skill hệ thống đi kèm app (javis-builder, ingest-source, query-wiki, lint-wiki, notes, html-to-webcake, security-audit). Liên quan [[quy-uoc-ten-skill-tien-to-chuyen-mon-nhap-doi-ten]].
