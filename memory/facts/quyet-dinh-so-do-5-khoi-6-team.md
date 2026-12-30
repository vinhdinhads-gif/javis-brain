---
type: decision
created: 2026-12-27
updated: 2026-12-27
source: chat 2026-12-27 (7922b38f)
---
Cơ cấu công ty Sếp duyệt 23:33 ngày 27/12/2026: **Ban Điều hành + 4 khối (Khách hàng, Chuyên môn, Vận hành, Nội bộ), 13 phòng, 6 Team.**

- Phòng (tên một từ nghề): Sales, Account, Digital, Creative, Strategy, Growth, Tech, Design, PMO, Data, Finance, Legal, People. Khối giữ tên tiếng Việt.
- 6 Team gom phòng theo đầu ra: Digital (18), Creative (16), Revenue = Growth + Sales + Account (27), Product = Design + Tech (22), Insight = Strategy + Data (19), Ops = PMO + Finance + Legal + People (27). Tổng 129 người trong Team.
- Ban Điều hành 9 người đứng ngoài Team, nhận báo cáo và duyệt. 2 người ngoài sơ đồ: môi giới bất động sản, javis-core.
- Trưởng Team lấy từ trong Team. Quản lý sản phẩm thuộc Phòng Strategy nhưng cử sang làm trưởng Team Product.
- Chi tiết và mã Team: `Javis/so-do-phong-ban.md`.

**Vì sao:** Sếp chê bản 23 nhóm là liệt kê, rồi chê 14 Team là quá nhiều. Sếp muốn ít Team, mỗi Team đủ người. Code cho thấy Team đông không loãng: cap `volunteer_k` mặc định 1 người lên tiếng mỗi tin, trần 5 (`server/team_store.py`).

**Áp dụng:** Giao việc cho đúng 1 trong 6 Team trước, chỉ đích danh người bằng `assignee` khi cần. Không chẻ thêm Team nhỏ khi chưa có chuỗi bàn giao thật và chưa hỏi Sếp. Agent mới hoặc agent pack quay lại phải được xếp vào một phòng và một Team, rồi cập nhật hai file trong `Javis/`.

Liên quan [[cong-ty-co-348-cong-su-8-team-12-workflow-342-skill]], [[cong-ty-la-agency-quang-cao-tu-van-truyen-thong]].
