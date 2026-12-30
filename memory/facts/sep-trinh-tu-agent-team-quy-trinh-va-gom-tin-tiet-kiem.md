---
type: preference
provenance: user
origin: javis-learned
created: 2026-12-28
updated: 2026-12-28
---
Sếp chốt trình tự làm việc (28/12/2026): chốt agent, rồi chốt agent trong Team, rồi lập nhóm và quy trình cho từng Team.

Sếp muốn agent đứng trong Team để nghe ngóng, nạp kiến thức và thu thập dữ liệu. Thực tế agent chỉ chạy khi được gọi hoặc được giao việc, nên cần quy trình có lịch mới làm được điều này.

Sếp yêu cầu một quy trình gom tin và số liệu chung cho tất cả agent, **đừng tốn token**. Cách đã làm: một bạn (Chiến lược & Nghiên cứu) chạy một bước, tối đa 3 lượt tìm web, ghi vào một file `Javis/ban-tin-chung.md` gắn cho cả 10 Team. Quy trình là `qn-chung-gom-tin-so-lieu`; chưa chạy lần nào, chưa gắn lịch.

**Vì sao:** Sếp lo chi phí token khi nhiều agent cùng gom tin.
**Áp dụng:** Việc dùng chung cho nhiều Team thì để một bạn làm một lần, ghi vào một file cho mọi người đọc.
