---
type: workflow
name: Gia hạn và bán thêm hằng quý
slug: qn-revenue-gia-han-ban-them
status: active
group: KD_Sales
description: Từ tình hình một khách đang phục vụ ra điểm sức khoẻ, cơ hội bán thêm và đề xuất gia hạn.
steps:
- agent: core-account-cs
  task: 'Chấm sức khoẻ khách sau: {{input}}. Kết quả đạt được, mức hài lòng, rủi ro rời đi.'
- agent: core-growth-sales
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Tìm cơ hội gia hạn và bán thêm: dịch vụ nào khách chưa dùng mà đang cần, thời điểm đề xuất.'
- agent: core-growth-sales
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Viết đề xuất gia hạn kèm kết quả kỳ qua và kế hoạch kỳ tới. Cuối cùng 3 dòng cho Sếp.'
  verify_agent: core-critic
  max_retries: 1
updated: '2026-12-27'
---

Từ tình hình một khách đang phục vụ ra điểm sức khoẻ, cơ hội bán thêm và đề xuất gia hạn.

Quy trình team của KD_Sales. Danh mục ở `Javis/quy-trinh-team.md`.
