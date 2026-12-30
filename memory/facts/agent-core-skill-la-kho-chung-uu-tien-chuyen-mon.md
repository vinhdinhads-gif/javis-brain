---
type: decision
provenance: user
origin: javis-learned
created: 2026-12-28
updated: 2026-12-28
source: chat 2026-12-28 (67e48ec6)
---
Chốt ngày 28/12/2026 khi tạo agent core:
- Skill chỉ ghi ở dòng `skills:` đầu file agent, mục 12 chỉ ghi phần phối hợp (tránh ghi hai chỗ dễ lệch).
- Dòng `skills:` là 'bộ đồ nghề chính' để agent biết sẵn nên dùng gì; không phải khóa quyền, skill vẫn dùng được nếu gọi tên.
- Khi chat trực tiếp với agent, Javis không tự gợi ý skill ngoài danh sách, nên skill hay dùng cần có trong dòng này.
- Mỗi bạn giữ tối đa khoảng 8 skill; cần nhiều hơn thì nêu lý do khi trình Sếp.
- Skill mới: em nhắc Sếp đề xuất gắn chính cho bạn đúng chuyên môn, có thể thêm cho bạn khác; Sếp duyệt rồi mới thêm.
- 28/12/2026 14:30 Sếp duyệt gắn thêm 38 skill, chấp nhận nhiều bạn vượt mức 8 (Digital 18). 19 bạn dùng 126/349 skill.
