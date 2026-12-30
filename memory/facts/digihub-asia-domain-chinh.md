---
type: business
provenance: user
origin: javis-learned
created: 2026-12-27
updated: 2026-12-27
---
- Domain chính của công ty là **digihub.asia**, mua ở inet.vn [[conversations/2026-12-27]].
- Domain smartagency.asia đã bị xoá, không còn dùng [[conversations/2026-12-27]].
- Nameserver ở inet.vn đã trỏ về Cloudflare (anirban.ns.cloudflare.com, kami.ns.cloudflare.com), zone digihub.asia do Cloudflare quản lý (thực tế tính đến 15:05 27/12/2026) [[conversations/2026-12-27]].
- Sếp muốn Javis chạy trên một subdomain của digihub.asia, truy cập được qua https [[conversations/2026-12-27]].
- Trạng thái tunnel: đã có Cloudflare Tunnel tên "javis" nhưng chưa có route và đang inactive; bản ghi javis.digihub.asia hiện là A record DNS only trỏ IP (thực tế tính đến 15:05 27/12/2026, cần xác minh lại) [[conversations/2026-12-27]].

**Vì sao:** Sếp đã chuyển trọng tâm sang digihub.asia, nên ghi nhận cũ về smartagency.asia không còn đúng.
**Áp dụng:** Mọi việc DNS, tunnel hoặc subdomain cho Javis dùng digihub.asia; không nhắc smartagency.asia như domain đang dùng.
