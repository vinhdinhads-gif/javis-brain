---
type: workflow
name: Kiểm toán tài khoản quảng cáo
slug: qn-digital-kiem-toan-tai-khoan
status: active
group: MKT_Digital
description: Soát toàn diện tài khoản quảng cáo của khách (cấu trúc, đo lường, mẫu quảng cáo, từ khoá) và ra báo cáo kiểm toán bán được như dịch vụ mở cửa.
steps:
- agent: core-digital
  task: 'Kiểm toán tài khoản quảng cáo sau: {{input}}. Soát cấu trúc chiến dịch, ngân sách, đối tượng, giá thầu, trùng lặp đối tượng. Số nào không có dữ liệu thì ghi chưa có.'
- agent: core-digital
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Soát phần đo lường của tài khoản: sự kiện, pixel, quy tắc ghi nhận, chỗ có thể đang đếm sai.'
- agent: core-digital
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Soát mẫu quảng cáo: độ mệt mẫu, độ đa dạng, móc câu, thông điệp theo tầng phễu.'
- agent: core-chief-of-staff
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Viết báo cáo kiểm toán gửi khách: điểm sức khoẻ tài khoản, 5 lỗi nặng nhất xếp theo tiền mất, việc sửa trong 30 ngày, đề xuất dịch vụ tiếp theo.'
  verify_agent: core-critic
  max_retries: 1
updated: '2026-12-27'
---

Soát toàn diện tài khoản quảng cáo của khách (cấu trúc, đo lường, mẫu quảng cáo, từ khoá) và ra báo cáo kiểm toán bán được như dịch vụ mở cửa.

Quy trình team của MKT_Digital. Danh mục ở `Javis/quy-trinh-team.md`.
