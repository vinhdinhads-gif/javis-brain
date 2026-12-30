---
type: workflow
name: "Quy trình lớn Product: dựng web và app cho khách"
slug: ql-product-web-app
status: active
group: MKT_Tech
description: "Quy trình tổng của Team Product: từ yêu cầu khách ra bản mô tả sản phẩm, nghiên cứu người dùng, luồng UX, giao diện qua cổng duyệt, kiến trúc kỹ thuật, kế hoạch dựng, soát bảo mật, tiêu chí nghiệm thu và kế hoạch phát hành. Dùng khi khách cần website, trang đích, app hoặc công cụ nội bộ."
steps:
- agent: core-tech-it
  task: |
    Bạn là trưởng Team Product. Tiếp nhận yêu cầu sau: {{input}}

    Lập HỒ SƠ SẢN PHẨM gồm: vấn đề cần giải, người dùng, mục tiêu đo được, phạm vi làm và KHÔNG làm, tiêu chí nghiệm thu, ràng buộc (thời gian, ngân sách, nền tảng). Thiếu thì ghi "THIẾU".
- agent: core-insight
  task: |
    Hồ sơ sản phẩm hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục NGHIÊN CỨU NGƯỜI DÙNG: 2 đến 3 chân dung, việc họ cần làm, điểm nghẽn, giả thuyết cần kiểm và cách kiểm nhanh.
- agent: core-media-design
  task: |
    Hồ sơ sản phẩm hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục KIẾN TRÚC UX: sơ đồ trang, luồng chính, các trạng thái (trống, lỗi, đang tải), ưu tiên nội dung trên từng trang.
- agent: core-media-design
  task: |
    Hồ sơ sản phẩm hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục GIAO DIỆN: hệ màu, chữ, khoảng cách, thành phần dùng chung, mô tả bố cục các trang chính, yêu cầu trên điện thoại và khả năng tiếp cận.
  verify_agent: core-critic
  max_retries: 1
- agent: core-tech-it
  task: |
    Hồ sơ sản phẩm hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục KIẾN TRÚC KỸ THUẬT: nền tảng (CMS, web tĩnh, app), dữ liệu, tích hợp (form, CRM, pixel quảng cáo), nơi chạy, chi phí vận hành ước tính.
- agent: core-tech-it
  task: |
    Hồ sơ sản phẩm hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục KẾ HOẠCH DỰNG: chia việc theo đợt, ước lượng công, thứ tự dựng, điểm demo cho khách.
- agent: core-tech-it
  task: |
    Hồ sơ sản phẩm hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục BẢO MẬT: rủi ro chính (form, đăng nhập, dữ liệu khách, khoá API), việc bắt buộc trước khi phát hành.
- agent: core-tech-it
  task: |
    Hồ sơ sản phẩm hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục NGHIỆM THU: checklist review code, kiểm thử, tốc độ, SEO kỹ thuật, đo lường; điều kiện để coi là xong.
- agent: core-tech-it
  task: |
    Hồ sơ sản phẩm hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục PHÁT HÀNH VÀ BÀN GIAO: kế hoạch lên sóng, tài liệu bàn giao cho khách, bảo trì sau phát hành, phần bàn giao cho Team Digital (pixel, trang đích). Cuối cùng viết 5 dòng tóm tắt cho Sếp: cần duyệt gì.
updated: '2026-12-27'
---

Quy trình tổng của Team Product (trưởng: Tech). Gồm phòng Design và Tech. Đầu ra là một HỒ SƠ SẢN PHẨM: bản mô tả và kế hoạch, chưa phải code. Phần dựng thật sẽ tách thành quy trình team.

Không món nào giao khách chỉ có giao diện mà không có code, hoặc ngược lại. Bản đồ đầy đủ ở `Javis/quy-trinh-phong.md`.

## Quy trình team trong nhóm

- Dựng trang đích nhanh (`qn-product-trang-dich-nhanh`)
- Dựng website trọn gói (`qn-product-website-tron-goi`)
- Review code và phát hành (`qn-product-review-phat-hanh`)
