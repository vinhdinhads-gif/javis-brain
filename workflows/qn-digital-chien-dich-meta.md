---
type: workflow
name: Dựng chiến dịch Meta
slug: qn-digital-chien-dich-meta
status: active
group: MKT_Digital
description: 'Từ hồ sơ kênh ra chiến dịch Facebook và Instagram hoàn chỉnh: cấu trúc, đối tượng, yêu cầu mẫu, ngân sách, thử nghiệm và checklist trước khi bật.'
steps:
- agent: core-digital
  task: 'Dựng cấu trúc chiến dịch Meta cho: {{input}}. Chiến dịch, nhóm quảng cáo theo tầng phễu, mục tiêu tối ưu, đối tượng, vị trí hiển thị.'
- agent: core-digital
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Viết yêu cầu mẫu quảng cáo cho từng nhóm: định dạng, móc câu, thông điệp, số biến thể.'
- agent: core-digital
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Chia ngân sách theo nhóm và theo tuần, đặt KPI, kế hoạch thử nghiệm A/B, ngưỡng dừng và ngưỡng tăng.'
- agent: core-digital
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Checklist trước khi bật: chính sách quảng cáo, đo lường, trang đích, ngân sách. Kết luận sẵn sàng hay chưa. Cuối cùng 3 dòng cho Sếp: cần duyệt gì trước khi tiêu tiền.'
  verify_agent: core-critic
  max_retries: 1
updated: '2026-12-27'
---

Từ hồ sơ kênh ra chiến dịch Facebook và Instagram hoàn chỉnh: cấu trúc, đối tượng, yêu cầu mẫu, ngân sách, thử nghiệm và checklist trước khi bật.

Quy trình team của MKT_Digital. Danh mục ở `Javis/quy-trinh-team.md`.
