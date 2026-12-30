---
type: workflow
name: Dự án SEO và AEO 90 ngày
slug: qn-digital-seo-aeo-90-ngay
status: active
group: MKT_Digital
description: 'Từ website khách ra lộ trình 90 ngày: soát kỹ thuật, cụm từ khoá, nội dung, việc để được AI trích dẫn, chia theo tuần.'
steps:
- agent: core-digital
  task: 'Soát SEO cho: {{input}}. Kỹ thuật, tốc độ, cấu trúc, nội dung, liên kết. Phần nào cần dữ liệu Search Console thật thì ghi rõ.'
- agent: core-digital
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Lập cụm từ khoá theo ý định tìm kiếm, mỗi cụm có trang đích tương ứng và độ ưu tiên.'
- agent: core-digital
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Thêm phần AEO: dữ liệu có cấu trúc, câu hỏi trả lời trực tiếp, thực thể thương hiệu.'
- agent: core-digital
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Thêm phần được AI trích dẫn: nguồn nào AI hay trích trong ngành này, nội dung nào cần có để được nhắc tên.'
- agent: core-digital
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Gộp thành lộ trình 90 ngày chia theo tuần, mỗi tuần có việc, người làm, chỉ số đo. Cuối cùng 3 dòng cho Sếp.'
  verify_agent: core-critic
  max_retries: 1
updated: '2026-12-27'
---

Từ website khách ra lộ trình 90 ngày: soát kỹ thuật, cụm từ khoá, nội dung, việc để được AI trích dẫn, chia theo tuần.

Quy trình team của MKT_Digital. Danh mục ở `Javis/quy-trinh-team.md`.
