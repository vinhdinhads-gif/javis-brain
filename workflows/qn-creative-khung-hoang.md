---
type: workflow
name: Xử lý khủng hoảng truyền thông
slug: qn-creative-khung-hoang
status: active
group: MKT_Media
description: 'Khi có phản ứng tiêu cực: đánh giá mức độ, thông cáo và câu trả lời mẫu, soát pháp lý, kế hoạch theo dõi 72 giờ.'
steps:
- agent: core-content-pr
  task: 'Đánh giá sự việc sau: {{input}}. Mức độ, ai đang nói, lan đến đâu, nên lên tiếng hay chưa, giọng điệu.'
- agent: core-content-pr
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Viết thông cáo chính thức và 5 câu trả lời mẫu cho bình luận hay gặp.'
- agent: core-legal
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Soát pháp lý sơ bộ thông cáo và câu trả lời: câu nào nhận lỗi quá mức, câu nào có thể bị kiện.'
- agent: core-content-pr
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Kế hoạch 72 giờ: ai làm gì, theo dõi chỉ số nào, khi nào leo thang lên Sếp. Cuối cùng 3 dòng cho Sếp: cần duyệt gì trước khi đăng.'
  verify_agent: core-critic
  max_retries: 1
updated: '2026-12-27'
---

Khi có phản ứng tiêu cực: đánh giá mức độ, thông cáo và câu trả lời mẫu, soát pháp lý, kế hoạch theo dõi 72 giờ.

Quy trình team của MKT_Media. Danh mục ở `Javis/quy-trinh-team.md`.
