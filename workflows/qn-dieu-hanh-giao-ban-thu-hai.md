---
type: workflow
name: Giao ban thứ Hai
slug: qn-dieu-hanh-giao-ban-thu-hai
status: active
group: BOD_DieuHanh
description: 'Đầu tuần: gom tình hình pipeline, tài chính, tiến độ dự án, phản biện và chốt việc trong tuần cho từng Team.'
steps:
- agent: core-chief-of-staff
  task: 'Gom tình hình tuần qua từ đầu vào: {{input}}. Mỗi Team 3 dòng: xong, trễ, vướng. Thiếu báo cáo thì ghi chưa nộp.'
- agent: core-growth-sales
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Thêm tình hình pipeline: khách mới, deal sắp chốt, deal có nguy cơ.'
- agent: core-finance
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Thêm thu chi tuần và công nợ đến hạn.'
- agent: core-operations
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Thêm tiến độ dự án đang chạy và chỗ trễ.'
- agent: core-critic
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Phản biện: điều gì đang bị bỏ sót, rủi ro tuần này.'
- agent: core-chief-of-staff
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Danh sách việc trong tuần cho từng Team: việc, người, hạn. Ghi rõ chờ Sếp duyệt.'
updated: '2026-12-27'
---

Đầu tuần: gom tình hình pipeline, tài chính, tiến độ dự án, phản biện và chốt việc trong tuần cho từng Team.

Quy trình team của BOD_DieuHanh. Danh mục ở `Javis/quy-trinh-team.md`.
