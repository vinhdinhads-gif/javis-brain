---
superseded_by: sep-khong-con-lo-store-update-se-train-lai-skill
type: decision
provenance: user
origin: javis-learned
created: 2026-12-28
updated: 2026-12-28
---
Sếp muốn mọi agent, skill, quy trình đến từ store phải nhận update theo store. Vì vậy:
- Không sửa nội dung file của store. Sửa là file mất update, xoá thì pack update sẽ đặt lại.
- Việc phân vai skill cho agent ghi vào tài liệu riêng `Javis/phan-vai-skill.md` (140 cộng sự, 23 phòng và tổ), không gắn `skills:` vào frontmatter.
- Đã phục hồi 4 file từng bị sửa về đúng bản gốc (28/12/2026), pack báo 0 file đã sửa.

**Vì sao:** Sếp nói rõ không muốn bị lỗi file khi store update.
**Áp dụng:** trước khi sửa file agent, skill, quy trình thuộc pack, kiểm xem có làm mất update không. Nếu cần bổ sung thì tạo skill hoặc file mới đứng riêng.


## Lịch sử
- [2026-12-29] Bị thay thế bởi [[sep-khong-con-lo-store-update-se-train-lai-skill]] (user đổi thông tin).
