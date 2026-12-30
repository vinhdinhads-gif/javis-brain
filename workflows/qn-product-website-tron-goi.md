---
type: workflow
name: Dựng website trọn gói
slug: qn-product-website-tron-goi
status: active
group: MKT_Tech
description: 'Từ yêu cầu khách ra bản mô tả website: người dùng, sơ đồ trang, giao diện, nền tảng CMS và tiêu chí nghiệm thu.'
steps:
- agent: core-tech-it
  task: 'Lập bản mô tả website cho: {{input}}. Mục tiêu, phạm vi, trang bắt buộc, tiêu chí nghiệm thu.'
- agent: core-insight
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Chân dung người dùng, việc họ đến web để làm, điểm nghẽn.'
- agent: core-media-design
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Sơ đồ trang, luồng chính, cấu trúc menu.'
- agent: core-media-design
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Hệ giao diện và mô tả các trang chính.'
  verify_agent: core-critic
  max_retries: 1
- agent: core-tech-it
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Chọn nền tảng CMS, cấu trúc nội dung, plugin cần có, kế hoạch dựng và chi phí vận hành.'
- agent: core-tech-it
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Checklist nghiệm thu: tốc độ, bảo mật, SEO kỹ thuật, đo lường, trên điện thoại. Cuối cùng 3 dòng cho Sếp.'
updated: '2026-12-27'
---

Từ yêu cầu khách ra bản mô tả website: người dùng, sơ đồ trang, giao diện, nền tảng CMS và tiêu chí nghiệm thu.

Quy trình team của MKT_Tech. Danh mục ở `Javis/quy-trinh-team.md`.
