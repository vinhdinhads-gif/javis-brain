---
type: workflow
name: Nhận khách và họp khởi động
slug: qn-ops-nhan-khach-khoi-dong
status: active
group: OPS_Backoffice
description: 'Khách vừa ký: checklist nhận khách, quyền truy cập an toàn, kế hoạch 30 ngày và chương trình họp khởi động.'
steps:
- agent: core-operations
  task: 'Lập checklist nhận khách cho: {{input}}. Tài liệu, tài khoản, quyền truy cập, người liên hệ.'
- agent: core-legal
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Cách cấp, lưu và thu hồi quyền truy cập tài khoản của khách an toàn.'
- agent: core-operations
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Kế hoạch 30 ngày đầu: mốc, Team phụ trách, kết quả đầu tiên khách phải thấy.'
- agent: core-chief-of-staff
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Chương trình họp khởi động và mẫu biên bản kèm danh sách việc. Cuối cùng 3 dòng cho Sếp.'
updated: '2026-12-27'
---

Khách vừa ký: checklist nhận khách, quyền truy cập an toàn, kế hoạch 30 ngày và chương trình họp khởi động.

Quy trình team của OPS_Backoffice. Danh mục ở `Javis/quy-trinh-team.md`.
