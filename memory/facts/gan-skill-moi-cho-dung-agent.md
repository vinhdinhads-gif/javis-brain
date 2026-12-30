---
type: decision
created: 2026-12-28
updated: 2026-12-28
source: chat 2026-12-28 (7922b38f)
---
Skill là kho tàng chung của công ty, nhiều người cùng dùng được, không cố định cho một bạn. Mỗi khi tạo hoặc thêm skill mới, nhắc Sếp nên gắn cho ai (ưu tiên agent có chuyên môn để bạn đó thêm kỹ năng, có thể thêm vài bạn khác nếu hợp việc), Sếp đồng ý rồi mới thêm vào dòng `skills:` trong `agents/core-*.md`. Sếp đã nêu sẵn người nhận thì gắn luôn.

**Vì sao:** Sếp muốn nhân sự biết công ty có skill đó và đúng người dùng được. Agent chỉ được nhắc sẵn các skill ghi ở dòng `skills:`; Javis không tự gợi ý skill trong chat trực tiếp với agent.

**Áp dụng:** dòng `skills:` là bộ đồ nghề chính (khoảng 8 skill, nhiều hơn thì nêu lý do), không ghi lặp ở thân file. Skill cài từ store hoặc tạo ngoài chat thì rà khi Sếp bảo "rà skill mới".
