---
type: workflow
name: Chấm điểm và chia khách tiềm năng
slug: qn-revenue-cham-diem-khach
status: active
group: KD_Sales
description: Từ danh sách khách tiềm năng ra điểm, thứ hạng, người phụ trách và tin nhắn đầu cho nhóm khách nóng.
steps:
- agent: core-growth-sales
  task: 'Đặt tiêu chí chấm điểm khách tiềm năng cho dịch vụ của công ty, dựa trên đầu vào: {{input}}'
- agent: core-growth-sales
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Trích thông tin từng khách trong đầu vào theo tiêu chí trên. Thiếu thông tin thì ghi chưa có.'
- agent: core-growth-sales
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Chấm điểm, xếp hạng nóng, ấm, lạnh, đề xuất người phụ trách từng khách trong Team Revenue.'
- agent: core-growth-sales
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Viết tin nhắn tiếp cận đầu tiên cho từng khách nóng. Ghi rõ đây là bản nháp chờ Sếp duyệt.'
updated: '2026-12-27'
---

Từ danh sách khách tiềm năng ra điểm, thứ hạng, người phụ trách và tin nhắn đầu cho nhóm khách nóng.

Quy trình team của KD_Sales. Danh mục ở `Javis/quy-trinh-team.md`.
