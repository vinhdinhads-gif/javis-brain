---
type: preference
provenance: user
origin: javis-learned
created: 2026-12-28
updated: 2026-12-28
---
Ngày 28/12/2026 em sửa 31 file quy trình bằng `Set-Content -Encoding UTF8`. Lệnh chèn BOM đầu file nên Javis không nhận `---`, và 31 quy trình bị ẩn khỏi trang Quy trình.

**Vì sao:** Sếp đã dặn nhiều lần là phải làm chuẩn, rà soát đủ, không để sai sót làm phình dữ liệu.
**Áp dụng:** ghi file `.md` bằng UTF-8 không BOM và xuống dòng LF. Sau mọi lần sửa hàng loạt, chạy kiểm BOM, YAML, tham chiếu và agent tồn tại trước khi báo xong.
