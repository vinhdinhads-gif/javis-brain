---
superseded_by: hien-trang-43-quy-trinh-7-nhom-140-agent-349-skill
type: business
provenance: assistant
origin: javis-learned
created: 2026-12-27
updated: 2026-12-27
source: chat 2026-12-27 (7922b38f)
---
Hiện trạng tính đến 23:3x ngày 27/12/2026: **140 agent, 6 Team, 12 quy trình, 349 skill** (skills/ và .claude/skills/ khớp nhau). Sơ đồ phòng ban và Team: `Javis/so-do-phong-ban.md`. Bảng phân vai từng cộng sự theo skill, xếp theo 6 Team: `Javis/phan-vai-skill.md` (phủ đủ 140 agent). Quyết định cơ cấu: [[quyet-dinh-so-do-5-khoi-6-team]].

- Sếp đã duyệt và em đã xoá 191 agent. Sao lưu và danh sách: `Javis/backup-2026-12-27-agents-191/`. Sếp giữ thêm Môi giới bất động sản và bộ IT (13 agent).
- Theo điều kiện Sếp (chỉ gỡ skill không liên quan agent đang giữ) đã gỡ 6 skill, sao lưu `Javis/backup-2026-12-27-skills/`; đã xoá bản Chăm sóc khách hàng trùng (-2). Skill lập trình, học thuật, sales-grant-rfp-writer giữ lại.
- 11 agent từng phân vân đã được xếp chỗ trong sơ đồ Sếp duyệt 27/12/2026, không còn ai chờ xếp.
- Cập nhật gói `javis.agency-agents` hoặc `javis.ecc-engineering-team` sẽ đặt lại agent đã xoá. Gỡ gói thì xoá cả agent đang giữ.
- 8 Team và 19 agent em tự tạo đã xoá trước đó, sao lưu: `Javis/backup-2026-12-27-agents/`.
- Không gắn skill vào frontmatter agent của store: trường `skills:` không chặn quyền, mà sửa file sẽ làm `pack_vault.cai()` bỏ qua agent đó khi store ra bản mới. Dùng tài liệu `Javis/phan-vai-skill.md` thay thế.
- Đã tự viết 2 skill cho 2 chỗ hỏng trong thân bài agent: `research-market` (phục vụ `ecc-marketing`) và `dev-agent-self-evaluation` (phục vụ `ecc-cham-chat-luong`). Còn 6 tên bị gọi mà vault không có, cố ý để nguyên vì chỉ nằm ở frontmatter.
- Kiểm 688 file thuộc store: 0 file "đã sửa", 489 nguyên vẹn, 199 đã xoá sẽ quay lại khi store update.
- Liên quan [[cong-ty-la-agency-quang-cao-tu-van-truyen-thong]].


## Lịch sử
- [2026-12-28] Bị thay thế bởi [[hien-trang-43-quy-trinh-7-nhom-140-agent-349-skill]] (user đổi thông tin).
