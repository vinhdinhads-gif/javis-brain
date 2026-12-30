---
type: workflow
name: "Quy trình lớn Ban Điều hành: điều hành định kỳ"
slug: ql-dieu-hanh-dinh-ky
status: active
group: BOD_DieuHanh
description: "Quy trình tổng của Ban Điều hành: gom báo cáo 6 Team, đọc sức khoẻ tài chính, chốt ưu tiên chiến lược, việc thay đổi trong tổ chức, phản biện, bản quyết định một trang và danh sách việc giao về từng Team. Dùng cho buổi điều hành tuần, tháng hoặc quý."
steps:
- agent: core-chief-of-staff
  task: |
    Tiếp nhận báo cáo và số liệu của kỳ này: {{input}}

    Lập HỒ SƠ ĐIỀU HÀNH gồm: tình hình từng Team (Digital, Creative, Revenue, Product, Insight, Ops) theo 3 dòng: đã xong, đang trễ, đang vướng. Team nào không có báo cáo thì ghi "chưa nộp", không tự suy đoán.
- agent: core-finance
  task: |
    Hồ sơ điều hành hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục TÀI CHÍNH: doanh thu, chi phí, dòng tiền, công nợ, biên lợi nhuận theo khách nếu có số; thiếu số thì ghi thiếu. Kết luận 3 rủi ro tài chính lớn nhất.
- agent: core-advisor
  task: |
    Hồ sơ điều hành hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục ƯU TIÊN: 3 ưu tiên của kỳ tới, việc nên dừng, khách hoặc dịch vụ nên tập trung, lý do cho từng cái.
- agent: core-advisor
  task: |
    Hồ sơ điều hành hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục THAY ĐỔI TỔ CHỨC: quy trình, vai trò hoặc cách bàn giao nào cần đổi để đạt ưu tiên, và cách triển khai để các Team không bị xáo trộn.
- agent: core-critic
  task: |
    Hồ sơ điều hành hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục PHẢN BIỆN: chỗ nào đang lạc quan quá, giả định nào chưa kiểm, quyết định nào có thể sai và hậu quả nếu sai.
- agent: core-chief-of-staff
  task: |
    Từ hồ sơ điều hành dưới đây, viết BẢN QUYẾT ĐỊNH một trang cho Sếp: tình hình trong 3 câu, các quyết định cần Sếp chốt (mỗi cái kèm lựa chọn đề xuất), rủi ro cần theo dõi. Đính kèm nguyên hồ sơ bên dưới.

    {{prev}}
- agent: core-chief-of-staff
  task: |
    Từ tài liệu dưới đây, lập DANH SÁCH VIỆC GIAO VỀ TỪNG TEAM: mỗi việc ghi Team nhận, người chịu trách nhiệm, hạn, cách biết là xong. Ghi rõ đây là đề xuất chờ Sếp duyệt. Đính kèm bản quyết định ở trên.

    {{prev}}
updated: '2026-12-27'
---

Quy trình tổng của Ban Điều hành. Nhận báo cáo từ trưởng 6 Team, đầu ra là bản quyết định một trang và danh sách việc giao về Team, cả hai chờ Sếp duyệt.

Bản đồ đầy đủ ở `Javis/quy-trinh-phong.md`.

## Quy trình team trong nhóm

- Giao ban thứ Hai (`qn-dieu-hanh-giao-ban-thu-hai`)
- Duyệt giá và cam kết với khách lớn (`qn-dieu-hanh-duyet-gia`)
