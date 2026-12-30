---
type: workflow
name: Đóng sổ tháng và dòng tiền
slug: qn-ops-dong-so-thang
status: active
group: OPS_Backoffice
description: 'Cuối tháng: công nợ phải trả, ghi sổ, theo dõi thu chi, so kế hoạch, lưu ý thuế và bản trình CFO.'
steps:
- agent: core-finance
  task: 'Liệt kê công nợ phải trả và hạn trả từ dữ liệu: {{input}}. Thiếu chứng từ thì ghi thiếu.'
- agent: core-finance
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Đối chiếu thu chi, phải thu, phải trả, chỗ lệch.'
- agent: core-finance
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: So với kế hoạch, dự báo dòng tiền 3 tháng.'
- agent: core-finance
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Lưu ý thuế của tháng và việc cần chuẩn bị.'
- agent: core-finance
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Bản trình một trang: tình hình, rủi ro, quyết định cần Sếp chốt.'
updated: '2026-12-27'
---

Cuối tháng: công nợ phải trả, ghi sổ, theo dõi thu chi, so kế hoạch, lưu ý thuế và bản trình CFO.

Quy trình team của OPS_Backoffice. Danh mục ở `Javis/quy-trinh-team.md`.
