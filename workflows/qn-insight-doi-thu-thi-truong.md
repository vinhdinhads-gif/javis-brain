---
type: workflow
name: Nghiên cứu đối thủ và thị trường
slug: qn-insight-doi-thu-thi-truong
status: active
group: MKT_Digital
description: Từ một ngành hoặc khách ra bức tranh đối thủ, xu hướng, giá và bối cảnh văn hoá, mọi khẳng định có nguồn.
steps:
- agent: core-insight
  task: 'Đặt câu hỏi nghiên cứu và danh sách đối thủ cần soi cho: {{input}}'
- agent: core-insight
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Tìm xu hướng và thông tin đối thủ, mỗi khẳng định kèm đường dẫn nguồn. Không có nguồn thì ghi cần xác minh.'
  tools:
  - WebSearch
  - WebFetch
- agent: core-insight
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Phân tích giá và cách đóng gói của đối thủ, khoảng trống định vị.'
- agent: core-insight
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Bối cảnh văn hoá và thói quen của khách tại thị trường này, điều nên và không nên nói.'
- agent: core-chief-of-staff
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Tóm tắt một trang: kết luận, cơ hội, rủi ro, đề xuất cho Team Revenue và Digital.'
  verify_agent: core-critic
  max_retries: 1
updated: '2026-12-27'
---

Từ một ngành hoặc khách ra bức tranh đối thủ, xu hướng, giá và bối cảnh văn hoá, mọi khẳng định có nguồn.

Quy trình team của MKT_Digital. Danh mục ở `Javis/quy-trinh-team.md`.
