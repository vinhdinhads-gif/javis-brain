---
type: decision
provenance: user
origin: javis-learned
created: 2026-12-30
updated: 2026-12-30
source: chat 2026-12-30 (73a72c79)
---
Sếp chọn Tailscale làm cách truy cập Javis từ xa (điện thoại, máy khác), thay cho link nhanh trycloudflare vì link đó đổi mỗi lần khởi động lại và từng không mở được.

**Vì sao:** Sếp cần địa chỉ cố định, chỉ thiết bị của Sếp vào được.

**Áp dụng:** Khi Sếp hỏi truy cập từ xa, hướng dẫn theo Tailscale. Tailscale đã cài trên máy tính; Sếp còn phải tự đăng nhập và bật HTTPS trong Javis. Trạng thái thực tế tính đến 30/12/2026: chưa mở được link .ts.net cho tới khi Sếp làm xong hai bước đó.
