---
type: workflow
name: Chiến dịch tạo khách cho dự án
slug: qn-bds-chien-dich-tao-khach
status: active
group: BDS_Sales
description: Từ thông tin dự án ra mẫu quảng cáo, nội dung, hình, video và kịch bản gọi lead.
steps:
- agent: core-real-estate
  task: |
    Tiếp nhận đầu vào sau: {{input}}

    Lập HỒ SƠ CHIẾN DỊCH. Chốt sản phẩm, người mua, giá, điều được nói và không được nói. Thiếu dữ liệu thì ghi "THIẾU", không bịa số.
- agent: core-digital
  task: |
    HỒ SƠ CHIẾN DỊCH hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. Theo skill ads-chay-chuyen-doi-du-an-bds: kế hoạch kênh, Lead Form, ngân sách đề xuất, mã đo, ngưỡng tắt và tăng. Không tự bật quảng cáo.
- agent: core-content-pr
  task: |
    HỒ SƠ CHIẾN DỊCH hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. Theo skill plan-lap-media-du-an-bds: pillar, tuyến, lịch và bảng content. Theo skill content-kich-ban-video-bds: 1 kịch bản brand và 1 kịch bản chuyển đổi làm mẫu; chỉ làm cả bộ khi đầu vào ghi rõ mẫu đã được duyệt.
- agent: core-media-design
  task: |
    HỒ SƠ CHIẾN DỊCH hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. Brief key visual và danh sách kích thước ấn phẩm.
- agent: core-media-editor
  task: |
    HỒ SƠ CHIẾN DỊCH hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. Kế hoạch dựng video: cảnh quay cần có, phụ đề, độ dài.
- agent: core-legal
  task: |
    HỒ SƠ CHIẾN DỊCH hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. Soát claim, hình phối cảnh, giá và cam kết; đánh dấu chỗ phải bỏ.
- agent: core-real-estate
  task: |
    HỒ SƠ CHIẾN DỊCH hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. Bản chốt: tài liệu đã sửa theo soát pháp lý, kịch bản gọi trong 15 phút, phần Sếp duyệt ngân sách.
  verify_agent: core-critic
  max_retries: 1
updated: '2026-12-28'
---

Từ thông tin dự án ra mẫu quảng cáo, nội dung, hình, video và kịch bản gọi lead.

Quy trình của Team BDS_Sales. Đầu ra là HỒ SƠ CHIẾN DỊCH.
