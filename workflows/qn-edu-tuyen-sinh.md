---
type: workflow
name: Chiến dịch tuyển sinh một lớp
slug: qn-edu-tuyen-sinh
status: active
group: EDU_Training
description: Kéo đủ học viên để lớp vượt điểm hòa vốn.
steps:
- agent: core-academy
  task: |
    Tiếp nhận đầu vào sau: {{input}}

    Lập KẾ HOẠCH TUYỂN SINH. Sĩ số hòa vốn, sĩ số mục tiêu, hạn chốt lớp. Thiếu dữ liệu thì ghi "THIẾU", không bịa số.
- agent: core-growth-sales
  task: |
    KẾ HOẠCH TUYỂN SINH hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. Offer, phễu, kịch bản tư vấn, xử lý phản đối.
- agent: core-digital
  task: |
    KẾ HOẠCH TUYỂN SINH hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. Kế hoạch quảng cáo, ngân sách đề xuất, ngưỡng tắt và tăng.
- agent: core-content-pr
  task: |
    KẾ HOẠCH TUYỂN SINH hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. Bài đăng, email và kịch bản video.
- agent: core-media-design
  task: |
    KẾ HOẠCH TUYỂN SINH hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. Brief ấn phẩm tuyển sinh.
- agent: core-legal
  task: |
    KẾ HOẠCH TUYỂN SINH hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. Soát lời hứa, chữ chứng chỉ, chính sách hoàn phí.
- agent: core-academy
  task: |
    KẾ HOẠCH TUYỂN SINH hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. Lịch chạy bản cuối và mốc quyết định mở lớp, dời lớp hay hoàn phí.
  verify_agent: core-critic
  max_retries: 1
updated: '2026-12-28'
---

Kéo đủ học viên để lớp vượt điểm hòa vốn.

Quy trình của Team EDU_Training. Đầu ra là KẾ HOẠCH TUYỂN SINH.
