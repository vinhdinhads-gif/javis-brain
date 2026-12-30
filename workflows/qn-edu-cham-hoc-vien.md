---
type: workflow
name: Chăm học viên và tổng kết lớp
slug: qn-edu-cham-hoc-vien
status: active
group: EDU_Training
description: Giữ tỉ lệ hoàn thành, đo chất lượng, tính lãi lớp và lấy phản hồi.
steps:
- agent: core-account-cs
  task: |
    Tiếp nhận đầu vào sau: {{input}}

    Lập BÁO CÁO LỚP. Tham dự, nguy cơ bỏ học, khiếu nại, việc liên hệ; chỉ dùng số được cung cấp. Thiếu dữ liệu thì ghi "THIẾU", không bịa số.
- agent: core-academy
  task: |
    BÁO CÁO LỚP hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. Tỉ lệ hoàn thành và đạt bài, lãi lớp thực tế, điểm cần sửa trong giáo án.
- agent: core-growth-sales
  task: |
    BÁO CÁO LỚP hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. Đề xuất học viên giới thiệu, học tiếp; lời chứng thực chỉ dùng khi được đồng ý.
- agent: core-academy
  task: |
    BÁO CÁO LỚP hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. Kết luận, việc cho lớp sau, phần Sếp duyệt.
  verify_agent: core-critic
  max_retries: 1
updated: '2026-12-28'
---

Giữ tỉ lệ hoàn thành, đo chất lượng, tính lãi lớp và lấy phản hồi.

Quy trình của Team EDU_Training. Đầu ra là BÁO CÁO LỚP.
