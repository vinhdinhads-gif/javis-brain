---
type: workflow
name: "Quy trình lớn Insight: nghiên cứu và đo lường có bằng chứng"
slug: ql-insight-nghien-cuu-do-luong
status: active
group: MKT_Digital
description: "Quy trình tổng của Team Insight: từ một câu hỏi kinh doanh ra giả thuyết, dữ liệu sẵn có, xu hướng thị trường, insight hành vi khách, phân tích giá và đối thủ, kiểm độ tin số liệu, khuyến nghị và bản tóm tắt cho lãnh đạo đã chấm chất lượng. Dùng trước khi lập chiến lược cho khách, khi mở thị trường mới, hoặc khi cần báo cáo có bằng chứng."
steps:
- agent: core-insight
  task: |
    Bạn là trưởng Team Insight. Tiếp nhận câu hỏi sau: {{input}}

    Lập HỒ SƠ NGHIÊN CỨU gồm: câu hỏi chính, quyết định sẽ dựa trên câu trả lời, 3 đến 5 giả thuyết, dữ liệu cần có cho từng giả thuyết, phạm vi và thời hạn.
- agent: core-insight
  task: |
    Hồ sơ nghiên cứu hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục DỮ LIỆU SẴN CÓ: nguồn nào đang có (quảng cáo, web, CRM, bán hàng, file khách gửi), nguồn nào còn thiếu, chất lượng từng nguồn. Không bịa số; số chưa lấy được thì ghi "chưa có".
- agent: core-insight
  task: |
    Hồ sơ nghiên cứu hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục XU HƯỚNG THỊ TRƯỜNG: xu hướng liên quan, đối thủ chính, mỗi khẳng định kèm nguồn có đường dẫn. Không tìm được nguồn thì ghi "cần xác minh".
  tools: [WebSearch, WebFetch]
- agent: core-insight
  task: |
    Hồ sơ nghiên cứu hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục INSIGHT KHÁCH HÀNG: động cơ, nỗi sợ, rào cản ra quyết định, ngôn từ khách hay dùng, và hàm ý cho thông điệp.
- agent: core-insight
  task: |
    Hồ sơ nghiên cứu hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục GIÁ VÀ ĐỐI THỦ: mặt bằng giá, cách đối thủ đóng gói, khoảng trống định vị. Số nào không có nguồn thì ghi là ước tính.
- agent: core-insight
  task: |
    Hồ sơ nghiên cứu hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục ĐỘ TIN CẬY: kết luận nào đủ bằng chứng, kết luận nào chỉ là dấu hiệu, cần đo thêm gì và cỡ mẫu tối thiểu.
- agent: core-insight
  task: |
    Hồ sơ nghiên cứu hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục KHUYẾN NGHỊ: trả lời câu hỏi chính, xác nhận hoặc bác từng giả thuyết, 3 việc nên làm, việc cần bàn giao cho từng Team.
- agent: core-chief-of-staff
  task: |
    Từ hồ sơ nghiên cứu dưới đây, viết BẢN TÓM TẮT CHO LÃNH ĐẠO dài tối đa một trang: kết luận, bằng chứng chính, rủi ro, quyết định cần Sếp đưa ra. Đính kèm nguyên hồ sơ bên dưới bản tóm tắt.

    {{prev}}
  verify_agent: core-critic
  max_retries: 1
updated: '2026-12-27'
---

Quy trình tổng của Team Insight (trưởng: Chiến lược & Nghiên cứu). Đầu vào và đo lường do Chiến lược & Nghiên cứu cùng Tech lo. Đầu ra là một HỒ SƠ NGHIÊN CỨU kèm bản tóm tắt một trang.

Phục vụ mọi Team khác. Bản đồ đầy đủ ở `Javis/quy-trinh-phong.md`.

## Quy trình team trong nhóm

- Nghiên cứu đối thủ và thị trường (`qn-insight-doi-thu-thi-truong`)
- Báo cáo tháng cho khách (`qn-insight-bao-cao-thang-khach`)
- Dựng bộ chỉ số theo dõi (`qn-insight-bo-chi-so`)
