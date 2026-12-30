---
type: workflow
name: Soát hợp đồng
slug: qn-ops-soat-hop-dong
status: active
group: OPS_Backoffice
description: 'Soát sơ bộ hợp đồng với khách hoặc đối tác: tóm tắt, điều khoản rủi ro, tuân thủ, dữ liệu, đề xuất sửa. Không thay luật sư.'
steps:
- agent: core-legal
  task: 'Tóm tắt hợp đồng sau: {{input}}. Các bên, phạm vi, giá trị, thời hạn, thanh toán.'
- agent: core-legal
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Điều khoản rủi ro cho công ty và cách sửa từng điều.'
- agent: core-legal
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Kiểm tuân thủ: quảng cáo, thuế, lao động nếu có.'
- agent: core-legal
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Điều khoản về dữ liệu và bảo mật. Cuối cùng 3 dòng cho Sếp, ghi rõ đây là soát sơ bộ.'
  verify_agent: core-critic
  max_retries: 1
updated: '2026-12-27'
---

Soát sơ bộ hợp đồng với khách hoặc đối tác: tóm tắt, điều khoản rủi ro, tuân thủ, dữ liệu, đề xuất sửa. Không thay luật sư.

Quy trình team của OPS_Backoffice. Danh mục ở `Javis/quy-trinh-team.md`.
