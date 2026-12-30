---
type: session-handoff
status: active
updated: 2026-12-28
---

# Session Handoff

Trạng thái phiên hiện hành để chuyển giữa các AI/model mà không mất mạch. Cập nhật khi chuẩn bị đổi model hoặc dừng giữa việc dài.

- **Mục tiêu:** dựng bộ agent lõi chưng cất thay khoảng 140 agent store (không sửa file store). Sếp xưng "sếp", gọi trợ lý là "em"/"Linh".
- **Đã hoàn thành:** đủ 19/19 file `agents/core-*.md` (5 bản cũ và 14 bản mới Sếp duyệt ngày 2026-12-28).
- **Quyết định đã chốt:**
  - Công ty chạy 3 mảng trên một bộ máy chung: Agency, Bất động sản, Đào tạo (khóa học marketing). Mọi agent phải biết cả 3.
  - Giữ 1 brain, chưa lập pháp nhân riêng.
  - Sổ sách tách theo từng mảng (doanh thu, chi phí, tài khoản quảng cáo); chi phí chung phân bổ theo giờ công.
- **Còn mở:**
  - Sếp chưa điền `[SẾP ĐIỀN]`: phí của "khách lớn" (core-growth-sales, core-account-cs, core-operations), mức chi phải qua Phản biện (core-advisor), giá trị phải chuyển luật sư (core-legal).
  - (Đã xong 2026-12-28) 5 file cũ đã thêm khối mô tả công ty hai mảng, cả 19 file đồng bộ.
- **Chưa xác minh:** mốc Luật 48/2026/QH16 và trần phạt 8% mới tra nguồn thứ cấp; điều kiện đăng ký khi bán khóa học; skill finance-payroll-prep so với luật Việt Nam.
- **File liên quan:** `agents/core-digital.md` (bản mẫu), `Javis/agent-id-mapping.md`, `Javis/so-do-phong-ban.md` (sơ đồ cũ 140 người).

## Cập nhật 2026-12-28: chuyển sang 19 bạn lõi
- Đã xong: 43 quy trình và 6 Team chuyển sang `core-*`; 139 agent cũ chuyển khỏi `agents/` (giữ `javis-core` của hệ thống). Sao lưu + bảng ánh xạ: `Javis/backup-2026-12-28-chuyen-core/`.
- Chưa làm: chưa chạy thử quy trình nào (mới kiểm tham chiếu). Sếp cần gỡ 19 gói trợ lý trên trang Store, nếu không bản cập nhật gói sẽ cài lại bạn cũ.
- Chờ quyết: có thêm core-advisor, core-real-estate, core-re-develop vào Team nào không.

Cập nhật 2026-12-28 15:00: Sếp chốt 10 Team (BOD_DieuHanh, MKT_Sales, MKT_Digital, MKT_Media, MKT_Creative, MKT_Tech, BDS_Sales, BDS_Project, EDU_Training, OPS_Backoffice). 6 Team cũ đã lưu trữ, 43 quy trình đã chuyển group (bản trước: Javis/backup-2026-12-28-truoc-10-team). Thêm quy trình qn-chung-gom-tin-so-lieu ghi vào Javis/ban-tin-chung.md, chưa chạy, chưa gắn lịch. Còn thiếu: quy trình BĐS và Đào tạo (trình Sếp duyệt trước khi tạo).

Cập nhật 2026-12-28 15:16: Sếp gộp Nội dung & PR + Video & Social thành Content (slug core-content-pr), còn 18 agent lõi. Tên hiển thị mới: Digital, Content, Designer, Editor, CSKH, IT (slug giữ nguyên). Bản trước khi sửa: Javis/backup-2026-12-28-truoc-gop-content.

Cập nhật 2026-12-28 15:20: khối Sản xuất đổi thành Marketing (Digital, Content, Designer, Editor); khối Khách & Thị trường đổi thành Kinh doanh (Tăng trưởng & Bán hàng, CSKH, Chiến lược & Nghiên cứu); IT chuyển sang khối Vận hành.

Cập nhật 2026-12-28 15:24: MKT_Creative nhập vào MKT_Media (gồm Content trưởng, Designer, Editor, Digital, Pháp lý, Phản biện), còn 9 Team. MKT_Creative đã lưu trữ.

Cập nhật 2026-12-28 15:40: agent IT đổi tên thành Tech (slug giữ core-tech-it); Team MKT_Sales đổi thành MKT_Trade (bản trước: Javis/backup-2026-12-28-truoc-doi-ten-tech-trade).

Cập nhật 2026-12-28 15:45: lập Team KD_Sales (khối Kinh doanh; trưởng Tăng trưởng & Bán hàng; CSKH, Chiến lược & Nghiên cứu, Phản biện); chuyển 4 quy trình ql-revenue và qn-revenue-* từ MKT_Trade sang.

Cập nhật 2026-12-28 15:50: thêm 12 quy trình (BDS_Sales, BDS_Project, EDU_Training), tổng 56; EDU_Training thêm Pháp lý. Chưa chạy thử.

Cập nhật 2026-12-28 15:55: theo xác nhận của Sếp, đã xóa hẳn 13 Team lưu trữ (kèm hội thoại của chúng). Còn đúng 10 Team đang hoạt động.

Cập nhật 2026-12-28 16:04: Sếp đã gỡ đủ 19 gói agent cũ trên Store; kiểm lại còn 18 agent + javis-core, 56 quy trình không đổi, đủ 126 skill đang gắn.
