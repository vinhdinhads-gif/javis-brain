---
type: workflow
name: Thẩm định dự án và dựng giỏ hàng
slug: qn-bds-nhan-du-an-gio-hang
status: active
group: BDS_Sales
description: Quyết định có nhận bán một dự án không, rồi lập giỏ hàng và bảng theo dõi.
steps:
- agent: core-real-estate
  task: |
    Tiếp nhận đầu vào sau: {{input}}

    Lập HỒ SƠ NHẬN DỰ ÁN. Lãi 3 kịch bản, điều kiện hoa hồng, rủi ro công nợ với chủ đầu tư. Thiếu dữ liệu thì ghi "THIẾU", không bịa số.
- agent: core-legal
  task: |
    HỒ SƠ NHẬN DỰ ÁN hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. Điều kiện bán và hợp đồng phân phối: điểm chặn, điểm cần sửa.
- agent: core-real-estate
  task: |
    HỒ SƠ NHẬN DỰ ÁN hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. Cấu trúc giỏ hàng (mỗi căn một trạng thái, người giữ, hạn giữ), ngày và nguồn bảng giá, đề xuất nhận hay không.
  verify_agent: core-critic
  max_retries: 1
updated: '2026-12-28'
---

Quyết định có nhận bán một dự án không, rồi lập giỏ hàng và bảng theo dõi.

Quy trình của Team BDS_Sales. Đầu ra là HỒ SƠ NHẬN DỰ ÁN.
