---
type: workflow
name: Báo cáo tháng cho khách
slug: qn-insight-bao-cao-thang-khach
status: active
group: MKT_Digital
description: Từ số liệu tháng của khách ra báo cáo có so kỳ trước, kiểm độ tin, biểu đồ đề xuất và bản tóm tắt cho khách.
steps:
- agent: core-insight
  task: 'Gom số liệu tháng của khách sau: {{input}}. So với tháng trước. Nguồn nào chưa lấy được thì ghi thiếu.'
- agent: core-insight
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Chỉ ra thay đổi nào là thật, thay đổi nào chỉ là dao động.'
- agent: core-insight
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Viết báo cáo: chỉ số chính, nguyên nhân, việc tháng tới.'
- agent: core-insight
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Đề xuất 3 đến 5 biểu đồ cho báo cáo, mỗi biểu đồ dùng số nào và vì sao.'
- agent: core-chief-of-staff
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Viết phần tóm tắt cho khách ở đầu báo cáo, đính kèm toàn bộ báo cáo. Ghi rõ chờ Sếp duyệt trước khi gửi.'
  verify_agent: core-critic
  max_retries: 1
updated: '2026-12-27'
---

Từ số liệu tháng của khách ra báo cáo có so kỳ trước, kiểm độ tin, biểu đồ đề xuất và bản tóm tắt cho khách.

Quy trình team của MKT_Digital. Danh mục ở `Javis/quy-trinh-team.md`.
