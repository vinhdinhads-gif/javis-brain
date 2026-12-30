---
type: workflow
name: Duyệt giá và cam kết với khách lớn
slug: qn-dieu-hanh-duyet-gia
status: active
group: BOD_DieuHanh
description: 'Trước khi gửi đề xuất lớn: soát biên lợi nhuận, rủi ro tài chính, điều khoản, khuyến nghị duyệt, sửa hay từ chối.'
steps:
- agent: core-insight
  task: 'Tính biên lợi nhuận và so mặt bằng giá cho đề xuất sau: {{input}}'
- agent: core-finance
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Rủi ro tài chính: dòng tiền, công nợ, chi phí ẩn.'
- agent: core-legal
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Điều khoản cam kết có rủi ro.'
- agent: core-advisor
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Khuyến nghị duyệt, sửa hay từ chối, kèm lý do và điều kiện.'
  verify_agent: core-critic
  max_retries: 1
- agent: core-chief-of-staff
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Bản quyết định một trang cho Sếp.'
updated: '2026-12-27'
---

Trước khi gửi đề xuất lớn: soát biên lợi nhuận, rủi ro tài chính, điều khoản, khuyến nghị duyệt, sửa hay từ chối.

Quy trình team của BOD_DieuHanh. Danh mục ở `Javis/quy-trinh-team.md`.
