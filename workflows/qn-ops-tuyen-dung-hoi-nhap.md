---
type: workflow
name: Tuyển dụng và hội nhập
slug: qn-ops-tuyen-dung-hoi-nhap
status: active
group: OPS_Backoffice
description: Từ nhu cầu tuyển ra mô tả công việc, câu hỏi phỏng vấn, hợp đồng sơ bộ, kế hoạch 30-60-90 ngày và đào tạo.
steps:
- agent: core-people
  task: 'Mô tả công việc và tiêu chí chọn cho vị trí: {{input}}'
- agent: core-people
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Bộ câu hỏi phỏng vấn hành vi và thang chấm.'
- agent: core-legal
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Điểm cần có trong hợp đồng lao động, soát sơ bộ.'
- agent: core-people
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Kế hoạch hội nhập 30-60-90 ngày.'
- agent: core-academy
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Chương trình đào tạo đầu vào và cách đánh giá. Cuối cùng 3 dòng cho Sếp.'
updated: '2026-12-27'
---

Từ nhu cầu tuyển ra mô tả công việc, câu hỏi phỏng vấn, hợp đồng sơ bộ, kế hoạch 30-60-90 ngày và đào tạo.

Quy trình team của OPS_Backoffice. Danh mục ở `Javis/quy-trinh-team.md`.
