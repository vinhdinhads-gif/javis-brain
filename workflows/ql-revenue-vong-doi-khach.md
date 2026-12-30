---
type: workflow
name: "Quy trình lớn Revenue: từ tìm khách đến gia hạn"
slug: ql-revenue-vong-doi-khach
status: active
group: KD_Sales
description: "Quy trình tổng của Team Revenue: chân dung khách mục tiêu, offer, phễu, khai thác nhu cầu, giải pháp, bản đề xuất có kiểm chứng, chốt hợp đồng, nhận khách và kế hoạch gia hạn, bán thêm, kèm chỉ số pipeline. Dùng khi mở một dòng dịch vụ mới, một thị trường mới, hoặc một khách lớn cần đi trọn vòng."
steps:
- agent: core-growth-sales
  task: |
    Tiếp nhận đầu vào sau (dịch vụ, thị trường hoặc khách cụ thể): {{input}}

    Lập HỒ SƠ DOANH THU gồm: chân dung khách lý tưởng (ngành, quy mô, người ra quyết định, nỗi đau), tín hiệu cho thấy khách đang cần, kênh tìm khách và kịch bản tiếp cận đầu tiên. Thiếu dữ liệu thì ghi "THIẾU".
- agent: core-growth-sales
  task: |
    Hồ sơ doanh thu hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục OFFER: các gói dịch vụ (gói mở cửa giá thấp, gói chính, gói cao cấp), điểm A, điểm B, vì sao tin, rào cản, khung giá. Khung giá ghi là đề xuất, cần Team Ops tính biên lợi nhuận.
- agent: core-growth-sales
  task: |
    Hồ sơ doanh thu hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục PHỄU: tài liệu miễn phí để thu khách, trang đích, chuỗi email nuôi dưỡng, điểm chuyển sang gọi tư vấn, tỉ lệ đi tiếp mục tiêu ở từng khâu (ghi là mục tiêu).
- agent: core-growth-sales
  task: |
    Hồ sơ doanh thu hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục KHAI THÁC NHU CẦU: bộ câu hỏi cho buổi tư vấn đầu, tiêu chí khách đủ điều kiện (ngân sách, quyền quyết định, nhu cầu, thời điểm), dấu hiệu nên dừng theo đuổi.
- agent: core-growth-sales
  task: |
    Hồ sơ doanh thu hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục GIẢI PHÁP: với khách điển hình, Team nào làm gì (Digital, Creative, Product, Insight), phạm vi công việc, mốc bàn giao, chỉ số cam kết và chỉ số KHÔNG cam kết.
- agent: core-growth-sales
  task: |
    Hồ sơ doanh thu hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục BẢN ĐỀ XUẤT MẪU: cấu trúc và nội dung đề xuất gửi khách (vấn đề, cách làm, kết quả kỳ vọng, phạm vi, giá, điều khoản, bước tiếp theo).
  verify_agent: core-critic
  max_retries: 1
- agent: core-growth-sales
  task: |
    Hồ sơ doanh thu hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục CHỐT HỢP ĐỒNG: 5 lời từ chối hay gặp và cách xử lý, điều khoản được phép nhượng và không được nhượng, điểm phải chuyển Team Ops soát pháp lý.
- agent: core-account-cs
  task: |
    Hồ sơ doanh thu hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục NHẬN KHÁCH VÀ GIỮ KHÁCH: checklist 7 ngày đầu, kết quả đầu tiên khách phải thấy, nhịp chăm sóc, điểm sức khoẻ khách, thời điểm đề xuất gia hạn và bán thêm.
- agent: core-growth-sales
  task: |
    Hồ sơ doanh thu hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục CHỈ SỐ PIPELINE: các giai đoạn, tỉ lệ chuyển giai đoạn cần đo, thời gian chốt, cách dự báo doanh thu. Cuối cùng viết 5 dòng tóm tắt cho Sếp: cần duyệt gì (giá, cam kết, điều khoản).
updated: '2026-12-27'
---

Quy trình tổng của Team Revenue (trưởng: Tăng trưởng & Bán hàng). Đi trọn ba phòng Growth, Sales, Account. Đầu ra là một HỒ SƠ DOANH THU.

Bàn giao: giá sang Team Ops (FP&A) tính biên lợi nhuận, hợp đồng sang Team Ops (Legal), khách đã ký sang Team Digital, Creative, Product để làm. Bản đồ đầy đủ ở `Javis/quy-trinh-phong.md`.

## Quy trình team trong nhóm

- Chẩn đoán phễu đang rò (`chan-doan-pheu`)
- Dựng trang bán hàng (`dung-trang-ban-hang`)
- Chuỗi email sau tài liệu miễn phí (`chuoi-email-sau-lead-magnet`)
- Từ kỹ năng ra sản phẩm số (`y-tuong-thanh-san-pham-so`)
- Chăm khách sau mua (`cham-khach-sau-mua`)
- Kích hoạt lại danh sách nguội (`kich-hoat-lai-danh-sach`)
- Chấm điểm và chia khách tiềm năng (`qn-revenue-cham-diem-khach`)
- Viết đề xuất cho một khách (`qn-revenue-de-xuat-khach`)
- Gia hạn và bán thêm hằng quý (`qn-revenue-gia-han-ban-them`)
