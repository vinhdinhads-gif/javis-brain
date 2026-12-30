---
type: workflow
name: Viết đề xuất cho một khách
slug: qn-revenue-de-xuat-khach
status: active
group: KD_Sales
description: Từ ghi chú buổi tư vấn ra nhu cầu, giải pháp, gói giá và bản đề xuất gửi khách có kiểm chứng.
steps:
- agent: core-growth-sales
  task: 'Tóm nhu cầu thật của khách từ ghi chú sau: {{input}}. Vấn đề, mục tiêu, ngân sách, người quyết định, thời điểm, điều còn thiếu.'
- agent: core-growth-sales
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Đề xuất giải pháp: Team nào làm gì, phạm vi, mốc, chỉ số cam kết và không cam kết.'
- agent: core-growth-sales
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Đóng gói thành 2 đến 3 lựa chọn giá, mỗi gói nói rõ khách nhận gì.'
- agent: core-growth-sales
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Viết bản đề xuất hoàn chỉnh gửi khách. Cuối cùng 3 dòng cho Sếp: giá và cam kết cần duyệt.'
  verify_agent: core-critic
  max_retries: 1
updated: '2026-12-27'
---

Từ ghi chú buổi tư vấn ra nhu cầu, giải pháp, gói giá và bản đề xuất gửi khách có kiểm chứng.

Quy trình team của KD_Sales. Danh mục ở `Javis/quy-trinh-team.md`.
