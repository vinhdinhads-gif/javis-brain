---
type: workflow
name: Cài và kiểm đo lường chuyển đổi
slug: qn-digital-do-luong
status: active
group: MKT_Digital
description: Từ website và mục tiêu khách ra kế hoạch đo lường, hướng dẫn cài pixel, API chuyển đổi, UTM và checklist kiểm trước khi chạy quảng cáo.
steps:
- agent: core-digital
  task: 'Lập kế hoạch đo lường cho: {{input}}. Liệt kê sự kiện chuyển đổi cần đo, pixel Meta và TikTok, API chuyển đổi, Google Analytics, quy tắc UTM, sự kiện nào là chính.'
- agent: core-tech-it
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Viết hướng dẫn cài đặt kỹ thuật từng bước cho kế hoạch này (đoạn mã, nơi gắn, cách kiểm bằng công cụ của nền tảng).'
- agent: core-digital
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Lập checklist nghiệm thu đo lường: từng sự kiện, cách bắn thử, kết quả đúng phải thấy, lỗi hay gặp. Cuối cùng 3 dòng cho Sếp.'
  verify_agent: core-critic
  max_retries: 1
updated: '2026-12-27'
---

Từ website và mục tiêu khách ra kế hoạch đo lường, hướng dẫn cài pixel, API chuyển đổi, UTM và checklist kiểm trước khi chạy quảng cáo.

Quy trình team của MKT_Digital. Danh mục ở `Javis/quy-trinh-team.md`.
