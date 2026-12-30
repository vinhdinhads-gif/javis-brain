---
type: workflow
name: "Quy trình phòng MKT_Media: sản xuất video và thiết kế"
slug: ql-creative-san-xuat-noi-dung
status: active
group: MKT_Media
description: "Quy trình tổng của phòng MKT_Media: nhận hồ sơ nội dung hoặc brief, lập danh mục sản xuất video và ấn phẩm, làm key visual và thiết kế, bảng dựng, hậu kỳ, rà bản quyền, kiểm chứng rồi trình Sếp duyệt. Dùng khi cần sản xuất video hoặc thiết kế cho một dự án, khách hoặc chiến dịch."
steps:
- agent: core-content-pr
  task: |
    Bạn là trưởng phòng MKT_Media. Tiếp nhận hồ sơ nội dung (từ MKT_Content) hoặc brief sau: {{input}}

    Mở HỒ SƠ SẢN XUẤT gồm: tên và mã dự án, mục tiêu, khách mục tiêu, kênh, timeline, ngân sách, nhận diện thương hiệu, tư liệu đang có. Lập DANH MỤC SẢN XUẤT dạng bảng: mã, loại (video hoặc ấn phẩm), kịch bản hoặc nội dung gốc, kích thước hoặc thời lượng, số lượng, người làm, hạn giao. Chỗ nào chưa có thì ghi "THIẾU" kèm câu cần hỏi.
- agent: core-media-design
  task: |
    Hồ sơ sản xuất hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục KEY VISUAL VÀ HỆ HÌNH ẢNH: ý tưởng hình, bố cục, bảng màu, kiểu chữ, quy tắc dùng cho cả ấn phẩm và video.
- agent: core-media-design
  task: |
    Hồ sơ sản xuất hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục THIẾT KẾ ẤN PHẨM: theo từng mã ghi kích thước, bố cục, chữ trên hình, hình cần dùng, các bản đổi cỡ theo kênh và ảnh bìa video.
- agent: core-media-editor
  task: |
    Hồ sơ sản xuất hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục BẢNG DỰNG: theo từng mã video ghi thời gian, lời đọc, hình, chữ trên màn hình, SFX, nhịp cắt, nguồn hình. Bám kịch bản đã nhận, thiếu kịch bản thì ghi "THIẾU" và đề nghị MKT_Content viết. Video từ 1 phút 30 giây, video chuyển đổi tối đa 3 phút.
  verify_agent: core-critic
  max_retries: 1
- agent: core-media-editor
  task: |
    Hồ sơ sản xuất hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục QUAY VÀ HẬU KỲ: danh sách cảnh cần quay hoặc xin tư liệu, giọng đọc, nhạc, phụ đề, đồ họa chuyển động, quy cách xuất file theo kênh, quy tắc đặt tên file và hạn từng đợt.
- agent: core-content-pr
  task: |
    Hồ sơ sản xuất hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, soát độ khớp giữa danh mục, key visual, ấn phẩm và bảng dựng. Thêm mục RỦI RO (bản quyền hình, nhạc, phông chữ, người xuất hiện trong hình, lời hứa dễ sai sự thật, chỗ cần Pháp lý rà) và mục BÀN GIAO cho Digital để chạy. Cuối cùng viết 5 dòng tóm tắt cho Sếp: cần duyệt gì trước khi quay, in hoặc đăng.
updated: '2026-12-29'
---

Quy trình tổng của phòng MKT_Media (trưởng: Content), chuyên video và thiết kế. Đầu ra là một HỒ SƠ SẢN XUẤT, mỗi bước thêm một mục.

Nhận đầu vào từ quy trình MKT_Content (`ql-mkt-content`) hoặc brief trực tiếp. Phản biện kiểm bước Bảng dựng. Không đăng, không in khi Sếp chưa duyệt. Bản đồ ở `Javis/quy-trinh-phong.md`.

## Quy trình team trong nhóm

- Sản xuất mẫu quảng cáo (`qn-creative-mau-quang-cao`)
- Sản xuất video ngắn (`qn-creative-video-ngan`)
- Xử lý khủng hoảng truyền thông (`qn-creative-khung-hoang`)
