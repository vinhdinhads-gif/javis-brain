---
type: decision
provenance: user
origin: javis-learned
created: 2027-01-01
updated: 2027-01-01
source: chat 2027-01-01 (7c9304d0)
---
**Sếp chốt 01/01/2027 tối:** Zalo dùng bot "SMA Zalo" có sẵn của Javis (trang Chatbot), trả lời trong nhóm và tin riêng. Đã bỏ hẳn hai script `zalo_tag_watch.py` và `zalo_listen_tag.py` (cất ở `Javis/state/backup/scripts-zalo/`). Bot không tự nhận kết bạn, Sếp tự chủ động kết bạn.

**Vì sao:** script mở kết nối Zalo riêng làm bot bị đứt (mỗi nick chỉ giữ một kết nối).

**Áp dụng:** không chạy lại script hay lệnh `listen` / `msg history` của javis-zalo khi bot đang bật.
