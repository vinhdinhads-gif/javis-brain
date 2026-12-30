---
type: workflow
name: Soát tuân thủ dữ liệu hằng quý
slug: qn-ops-tuan-thu-du-lieu
status: active
group: OPS_Backoffice
description: 'Mỗi quý: soát tuân thủ, bảo vệ dữ liệu, bảo mật và kế hoạch khắc phục.'
steps:
- agent: core-legal
  task: 'Soát tuân thủ của công ty trong quý theo đầu vào: {{input}}'
- agent: core-legal
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Soát dữ liệu cá nhân và dữ liệu khách đang giữ, quyền truy cập còn thừa.'
- agent: core-tech-it
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Soát khoá API, mật khẩu, công cụ đang nối.'
- agent: core-operations
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Kế hoạch khắc phục: việc, người, hạn. Cuối cùng 3 dòng cho Sếp.'
updated: '2026-12-27'
---

Mỗi quý: soát tuân thủ, bảo vệ dữ liệu, bảo mật và kế hoạch khắc phục.

Quy trình team của OPS_Backoffice. Danh mục ở `Javis/quy-trinh-team.md`.
