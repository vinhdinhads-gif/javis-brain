---
type: reference
provenance: assistant
origin: javis-learned
created: 2026-12-29
updated: 2026-12-29
---
Javis đã tạo 10 file hướng dẫn chung trong `shared/` ở gốc vault, kèm bản sao ở `.claude/shared/`, vì 43 skill dẫn tới các file này. Đầu ra mặc định ghi là .md, công ty chưa có MISA, CRM, website.

**Vì sao:** skill đọc được từ cả `skills/` và `.claude/skills/`, nên đường dẫn phải tìm thấy file ở cả hai nơi.

**Áp dụng:** sửa file `shared/` nào thì sửa cả hai bản. Khi công ty có MISA, CRM hoặc website thì bổ sung vào đó và vào khối Business context.
