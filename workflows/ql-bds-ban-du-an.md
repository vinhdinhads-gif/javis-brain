---
type: workflow
name: 'Quy trình lớn BĐS: phân phối một dự án'
slug: ql-bds-ban-du-an
status: active
group: BDS_Sales
description: 'Đi trọn vòng bán một dự án: thẩm định và tính lãi, soát pháp lý, bộ bán hàng, tiếp thị tạo khách, chăm khách giữ chỗ đến ký, đối soát hoa hồng. Dùng khi nhận một dự án mới.'
steps:
- agent: core-real-estate
  task: |
    Tiếp nhận đầu vào sau: {{input}}

    Lập HỒ SƠ DỰ ÁN BÁN. THẨM ĐỊNH: ghi dự án thuộc loại nào (chủ đầu tư khác hay công ty đứng tên), điều kiện bán, mức hoa hồng, điều kiện chi trả, lãi 3 kịch bản. Thiếu dữ liệu thì ghi "THIẾU", không bịa số.
- agent: core-legal
  task: |
    HỒ SƠ DỰ ÁN BÁN hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. PHÁP LÝ: giấy tờ đã có và còn thiếu, điều kiện được nhận cọc, điều khoản hợp đồng phân phối cần sửa. Nêu văn bản luật và ngày hiệu lực; điều chưa tra được ghi CHƯA XÁC MINH.
- agent: core-growth-sales
  task: |
    HỒ SƠ DỰ ÁN BÁN hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. BỘ BÁN HÀNG: chân dung người mua, thông điệp bán, kịch bản gọi, câu trả lời phản đối, cách chia lead cho sale. Không hứa điều ngoài tài liệu chủ đầu tư.
- agent: core-digital
  task: |
    HỒ SƠ DỰ ÁN BÁN hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. KẾ HOẠCH TẠO KHÁCH: kênh, ngân sách đề xuất, số lead cần theo từng tỉ lệ phễu (ghi là giả định), cách đo. Tài khoản và dữ liệu khách ghi riêng mảng bất động sản.
- agent: core-content-pr
  task: |
    HỒ SƠ DỰ ÁN BÁN hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. NỘI DUNG: trụ nội dung, 10 góc bài, 3 kịch bản video ngắn, các claim cần Pháp lý duyệt.
- agent: core-account-cs
  task: |
    HỒ SƠ DỰ ÁN BÁN hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. CHĂM KHÁCH: các mốc từ giữ chỗ, cọc, ký đến bàn giao; ai liên hệ, khi nào; xử lý hủy cọc và khiếu nại.
- agent: core-real-estate
  task: |
    HỒ SƠ DỰ ÁN BÁN hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. KẾT LUẬN: nên nhận, nhận có điều kiện hay không nhận; việc, người, hạn; phần Sếp cần duyệt; dữ liệu còn thiếu.
  verify_agent: core-critic
  max_retries: 1
updated: '2026-12-28'
---

Đi trọn vòng bán một dự án: thẩm định và tính lãi, soát pháp lý, bộ bán hàng, tiếp thị tạo khách, chăm khách giữ chỗ đến ký, đối soát hoa hồng. Dùng khi nhận một dự án mới.

Quy trình của Team BDS_Sales. Đầu ra là HỒ SƠ DỰ ÁN BÁN.

## Quy trình team trong nhóm

- Thẩm định dự án và dựng giỏ hàng (`qn-bds-nhan-du-an-gio-hang`)
- Chiến dịch tạo khách cho dự án (`qn-bds-chien-dich-tao-khach`)
- Đối soát tuần: phễu, giỏ hàng và hoa hồng (`qn-bds-doi-soat-hoa-hong`)
