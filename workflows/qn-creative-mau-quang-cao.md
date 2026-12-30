---
type: workflow
name: Sản xuất mẫu quảng cáo
slug: qn-creative-mau-quang-cao
status: active
group: MKT_Media
description: Từ yêu cầu mẫu quảng cáo của Team Digital ra lời quảng cáo, mô tả hình ảnh và biến thể thử nghiệm đã biên tập.
steps:
- agent: core-content-pr
  task: 'Từ yêu cầu mẫu quảng cáo sau, tìm góc tiếp cận cho từng tầng phễu: {{input}}'
- agent: core-content-pr
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Viết lời quảng cáo cho từng góc: móc câu, thân, kêu gọi hành động, mỗi góc 3 biến thể.'
- agent: core-content-pr
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Mô tả hình ảnh hoặc video cho từng mẫu đủ để người làm hình làm theo: bố cục, chữ trên hình, cảm xúc.'
- agent: core-content-pr
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Biên tập toàn bộ cho gọn, đúng giọng thương hiệu, không hứa quá tay. Cuối cùng 3 dòng cho Sếp.'
  verify_agent: core-critic
  max_retries: 1
updated: '2026-12-27'
---

Từ yêu cầu mẫu quảng cáo của Team Digital ra lời quảng cáo, mô tả hình ảnh và biến thể thử nghiệm đã biên tập.

Quy trình team của MKT_Media. Danh mục ở `Javis/quy-trinh-team.md`.
