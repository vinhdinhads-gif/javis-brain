---
type: workflow
name: Khả thi nhanh một khu đất hoặc dự án
slug: qn-bds-kha-thi-nhanh
status: active
group: BDS_Project
description: 'Trả lời sớm có đáng đi tiếp không: điểm chặn, vốn, lãi 3 kịch bản.'
steps:
- agent: core-re-develop
  task: |
    Tiếp nhận đầu vào sau: {{input}}

    Lập PHIẾU KHẢ THI. Vai, dữ liệu đầu vào, giả định có nguồn và ngày. Thiếu dữ liệu thì ghi "THIẾU", không bịa số.
- agent: core-legal
  task: |
    PHIẾU KHẢ THI hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. Điểm chặn pháp lý lớn nhất và giấy tờ cần xin.
- agent: core-finance
  task: |
    PHIẾU KHẢ THI hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. Tổng vốn, vốn chủ cần có, lãi 3 kịch bản và độ nhạy giá, chi phí, chậm tiến độ.
- agent: core-re-develop
  task: |
    PHIẾU KHẢ THI hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. Kết luận đi, dừng hay bổ sung và 3 việc kế tiếp.
  verify_agent: core-critic
  max_retries: 1
updated: '2026-12-28'
---

Trả lời sớm có đáng đi tiếp không: điểm chặn, vốn, lãi 3 kịch bản.

Quy trình của Team BDS_Project. Đầu ra là PHIẾU KHẢ THI.
