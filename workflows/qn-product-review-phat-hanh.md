---
type: workflow
name: Review code và phát hành
slug: qn-product-review-phat-hanh
status: active
group: MKT_Tech
description: 'Trước khi lên sóng: review code, soát bảo mật, kế hoạch phát hành và quay lui, quyết định lên sóng hay chưa.'
steps:
- agent: core-tech-it
  task: 'Review sản phẩm sau trước khi phát hành: {{input}}. Lỗi, chỗ khó bảo trì, kiểm thử còn thiếu.'
- agent: core-tech-it
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Soát bảo mật: form, đăng nhập, dữ liệu, khoá API, quyền truy cập.'
- agent: core-tech-it
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Kế hoạch phát hành từng bước, cách quay lui khi lỗi, giám sát sau phát hành.'
- agent: core-tech-it
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Quyết định lên sóng hay chưa, kèm điều kiện còn thiếu. Cuối cùng 3 dòng cho Sếp.'
  verify_agent: core-critic
  max_retries: 1
updated: '2026-12-27'
---

Trước khi lên sóng: review code, soát bảo mật, kế hoạch phát hành và quay lui, quyết định lên sóng hay chưa.

Quy trình team của MKT_Tech. Danh mục ở `Javis/quy-trinh-team.md`.
