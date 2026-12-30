---
type: workflow
name: Theo dõi tiến độ, chi phí và vốn hằng tuần
slug: qn-bds-tien-do-von
status: active
group: BDS_Project
description: Phát hiện sớm chậm tiến độ, vượt chi và thiếu tiền.
steps:
- agent: core-operations
  task: |
    Tiếp nhận đầu vào sau: {{input}}

    Lập BÁO CÁO DỰ ÁN TUẦN. Tiến độ thực tế so kế hoạch, hồ sơ đang chờ, rủi ro; chỉ dùng số được cung cấp. Thiếu dữ liệu thì ghi "THIẾU", không bịa số.
- agent: core-finance
  task: |
    BÁO CÁO DỰ ÁN TUẦN hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. Chi phí thực so dự toán, dòng tiền 90 ngày, khoản thiếu.
- agent: core-re-develop
  task: |
    BÁO CÁO DỰ ÁN TUẦN hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. Cảnh báo (vượt 5% chi phí, chậm 30 ngày, thiếu vốn), việc cần làm, phần Sếp quyết.
  verify_agent: core-critic
  max_retries: 1
updated: '2026-12-28'
---

Phát hiện sớm chậm tiến độ, vượt chi và thiếu tiền.

Quy trình của Team BDS_Project. Đầu ra là BÁO CÁO DỰ ÁN TUẦN.
