---
type: workflow
name: 'Đối soát tuần: phễu, giỏ hàng và hoa hồng'
slug: qn-bds-doi-soat-hoa-hong
status: active
group: BDS_Sales
description: Chốt số lead, tham quan, cọc, ký, hủy và hoa hồng phải thu trong tuần.
steps:
- agent: core-real-estate
  task: |
    Tiếp nhận đầu vào sau: {{input}}

    Lập BÁO CÁO TUẦN. Bảng phễu và giỏ hàng, phân biệt giữ chỗ, cọc, hợp đồng và tiền đã thu; chỉ dùng số được cung cấp, thiếu ghi THIẾU. Thiếu dữ liệu thì ghi "THIẾU", không bịa số.
- agent: core-account-cs
  task: |
    BÁO CÁO TUẦN hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. Khách có nguy cơ hủy, khiếu nại, hồ sơ còn thiếu và việc cần liên hệ.
- agent: core-real-estate
  task: |
    BÁO CÁO TUẦN hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. Điểm gãy của phễu, hoa hồng quá hạn, việc tuần tới có người và hạn.
  verify_agent: core-critic
  max_retries: 1
updated: '2026-12-28'
---

Chốt số lead, tham quan, cọc, ký, hủy và hoa hồng phải thu trong tuần.

Quy trình của Team BDS_Sales. Đầu ra là BÁO CÁO TUẦN.
