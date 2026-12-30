---
type: workflow
name: "Quy trình lớn Ops: vận hành một dự án từ ký đến đóng"
slug: ql-ops-van-hanh-du-an
status: active
group: OPS_Backoffice
description: "Quy trình tổng của Team Ops: từ một hợp đồng hoặc dự án mới ra kế hoạch dự án, soát hợp đồng, bảo vệ dữ liệu, ngân sách và biên lợi nhuận, nhân lực, thu tiền, nhịp kiểm tra và rút kinh nghiệm khi đóng dự án. Dùng khi vừa ký khách mới hoặc mở một dự án nội bộ."
steps:
- agent: core-operations
  task: |
    Bạn là trưởng Team Ops. Tiếp nhận dự án sau: {{input}}

    Lập HỒ SƠ DỰ ÁN gồm: khách, phạm vi đã ký, giá trị hợp đồng, thời hạn, Team tham gia, người chịu trách nhiệm chính, rủi ro đã thấy. Thiếu thì ghi "THIẾU".
- agent: core-operations
  task: |
    Hồ sơ dự án hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục KẾ HOẠCH DỰ ÁN: các giai đoạn, mốc bàn giao, bảng phân vai (ai làm, ai duyệt, ai được hỏi, ai được báo), lịch họp với khách, cách xử lý thay đổi phạm vi.
- agent: core-legal
  task: |
    Hồ sơ dự án hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục HỢP ĐỒNG: điều khoản phạm vi, thanh toán, sở hữu sản phẩm, bảo mật, chấm dứt; điểm rủi ro và cách sửa. Đây là soát sơ bộ, không thay luật sư.
- agent: core-legal
  task: |
    Hồ sơ dự án hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục DỮ LIỆU: dữ liệu khách nào công ty sẽ giữ (tài khoản quảng cáo, danh sách khách, mật khẩu), cách cấp và thu hồi quyền truy cập, yêu cầu theo luật bảo vệ dữ liệu cá nhân.
- agent: core-finance
  task: |
    Hồ sơ dự án hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục NGÂN SÁCH: chi phí dự kiến theo Team và theo tháng, biên lợi nhuận dự kiến, ngưỡng cảnh báo vượt chi phí.
- agent: core-finance
  task: |
    Hồ sơ dự án hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục THU TIỀN: lịch xuất hoá đơn theo mốc, điều kiện thanh toán, cách nhắc nợ, cách ghi sổ.
- agent: core-operations
  task: |
    Hồ sơ dự án hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục NHỊP KIỂM TRA: báo cáo tiến độ hằng tuần gửi Ban Điều hành, chỉ số sức khoẻ dự án (tiến độ, chi phí, hài lòng khách), điểm leo thang khi trễ.
- agent: core-operations
  task: |
    Hồ sơ dự án hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục ĐÓNG DỰ ÁN: checklist nghiệm thu với khách, thu hồi quyền truy cập, buổi rút kinh nghiệm, cách đưa bài học vào quy trình. Cuối cùng viết 5 dòng tóm tắt cho Sếp: cần duyệt gì.
  verify_agent: core-critic
  max_retries: 1
updated: '2026-12-27'
---

Quy trình tổng của Team Ops (trưởng: Điều phối & Vận hành). Gồm PMO, Finance, Legal, People. Đầu ra là một HỒ SƠ DỰ ÁN.

Tuyển dụng, đào tạo và đóng sổ tháng là quy trình nội bộ riêng, sẽ tách thành quy trình team. Bản đồ đầy đủ ở `Javis/quy-trinh-phong.md`.

## Quy trình team trong nhóm

- Nhận khách và họp khởi động (`qn-ops-nhan-khach-khoi-dong`)
- Soát hợp đồng (`qn-ops-soat-hop-dong`)
- Đóng sổ tháng và dòng tiền (`qn-ops-dong-so-thang`)
- Tuyển dụng và hội nhập (`qn-ops-tuyen-dung-hoi-nhap`)
- Soát tuân thủ dữ liệu hằng quý (`qn-ops-tuan-thu-du-lieu`)
