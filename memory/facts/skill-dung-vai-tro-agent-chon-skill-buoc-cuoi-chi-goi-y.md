---
type: decision
provenance: user
origin: javis-learned
created: 2026-12-29
updated: 2026-12-29
---
Sếp chốt nguyên tắc thiết kế liên kết skill (29/12/2026):
- Skill làm đúng một việc, là kỹ năng chung của công ty, agent nào cũng dùng được.
- Agent tự chọn đúng skill lúc làm việc. Quy trình giữ thứ tự khi việc dài, nhiều agent.
- Bước cuối của skill chỉ là câu gợi ý bước tiếp, Sếp đồng ý mới làm tiếp. Không tự chạy cả chuỗi, không gọi chồng nhiều tầng.
- Các skill đang gắn trực tiếp cho agent vẫn giữ nguyên khi đổi tên, chỉ cập nhật tên mới.

**Vì sao:** tránh quá nhiều bước duyệt và tốn token.
**Áp dụng:** khi viết hoặc sửa skill, không nhồi chuỗi gọi skill khác vào trong. Chuẩn chi tiết frontmatter và markdown vẫn đang chờ Sếp chốt, chưa áp dụng.
