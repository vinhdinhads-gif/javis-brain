---
type: workflow
name: Dựng trang đích nhanh
slug: qn-product-trang-dich-nhanh
status: active
group: MKT_Tech
description: 'Từ offer ra trang đích một trang: mục tiêu, bố cục, giao diện qua cổng duyệt và mã HTML chạy được.'
steps:
- agent: core-tech-it
  task: 'Chốt mục tiêu, người xem, hành động chính và tiêu chí nghiệm thu của trang đích cho: {{input}}'
- agent: core-media-design
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Bố cục trang theo thứ tự khối, nội dung từng khối, vị trí nút hành động, bản điện thoại.'
- agent: core-media-design
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Giao diện: màu, chữ, khoảng cách, thành phần, mô tả từng khối.'
  verify_agent: core-critic
  max_retries: 1
- agent: core-tech-it
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Viết mã HTML một file chạy được theo thiết kế, có form và chỗ gắn pixel. Cuối cùng 3 dòng cho Sếp.'
updated: '2026-12-27'
---

Từ offer ra trang đích một trang: mục tiêu, bố cục, giao diện qua cổng duyệt và mã HTML chạy được.

Quy trình team của MKT_Tech. Danh mục ở `Javis/quy-trinh-team.md`.
