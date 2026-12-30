---
type: workflow
name: "Quy trình phòng MKT_Content: từ brief ra bộ nội dung và phương án chạy"
slug: ql-mkt-content
status: active
group: MKT_Content
description: "Quy trình tổng của phòng MKT_Content: nhận brief hoặc dự án, chia tuyến và pillar, lập lịch có mã, viết bài và kịch bản, đề bài thiết kế, phương án dựng, phương án quảng cáo và đo lường, kiểm chứng rồi trình Sếp duyệt. Dùng khi cần triển khai nội dung cho một dự án, khách hoặc chiến dịch."
steps:
- agent: core-content-pr
  task: |
    Bạn là trưởng phòng MKT_Content. Tiếp nhận brief sau: {{input}}

    Mở HỒ SƠ NỘI DUNG gồm: tên và mã dự án (mã 3 chữ + ddmmyy), mục tiêu, khách mục tiêu, sản phẩm, điểm bán chính, kênh, timeline, ngân sách, giọng thương hiệu. Chỗ nào brief chưa có thì ghi "THIẾU" kèm câu cần hỏi, không tự bịa số liệu.
- agent: core-content-pr
  task: |
    Hồ sơ hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục TUYẾN VÀ PILLAR dạng bảng: tuyến, pillar, angle, khách nhắm tới, văn phong, số bài hoặc kịch bản đề xuất kèm lý do. Với dự án bất động sản dùng 2 tuyến gốc (thị trường, sản phẩm). Tách rõ 2 dạng văn phong: brand và chuyển đổi.
- agent: core-content-pr
  task: |
    Hồ sơ hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục LỊCH NỘI DUNG dạng bảng theo tuần và giai đoạn: mã bài, tuyến, pillar, tiêu đề, định dạng, kênh, người làm (Content, Designer, Editor, Digital), hạn nộp.
- agent: core-content-pr
  task: |
    Hồ sơ hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục BÀI VÀ KỊCH BẢN MẪU: viết hoàn chỉnh cho pillar quan trọng nhất 1 bài brand, 1 bài chuyển đổi có lời kêu gọi để lại thông tin, và 1 kịch bản video theo bảng dựng (thời gian, lời đọc, hình, chữ trên màn hình, SFX, nguồn). Video từ 1 phút 30 giây, video chuyển đổi tối đa 3 phút.
  verify_agent: core-critic
  max_retries: 1
- agent: core-media-design
  task: |
    Hồ sơ hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục ĐỀ BÀI THIẾT KẾ: hướng key visual, bố cục, màu và chữ, danh sách ấn phẩm theo mã bài (kích thước, số lượng, hạn), tư liệu cần xin thêm.
- agent: core-media-editor
  task: |
    Hồ sơ hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục PHƯƠNG ÁN DỰNG: theo từng mã video ghi cảnh quay hoặc nguồn hình cần có, nhịp cắt, phụ đề, nhạc, tỉ lệ khung theo kênh và hạn giao file.
- agent: core-digital
  task: |
    Hồ sơ hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục QUẢNG CÁO VÀ ĐO LƯỜNG: bài nào chạy quảng cáo, kênh, đối tượng, form hoặc trang đích, mã đo, chỉ số theo dõi, cách chia ngân sách. Chưa có ngân sách hoặc số liệu thật thì ghi "THIẾU", không ước đại.
- agent: core-content-pr
  task: |
    Hồ sơ hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, soát độ khớp giữa lịch, bài, thiết kế, dựng và quảng cáo. Thêm mục RỦI RO (câu chữ hoặc lời hứa dễ sai sự thật, vi phạm chính sách quảng cáo, chỗ cần Pháp lý rà). Cuối cùng viết 5 dòng tóm tắt cho Sếp: cần duyệt gì trước khi đăng bài hoặc tiêu tiền.
updated: '2026-12-29'
---

Quy trình tổng của phòng MKT_Content (trưởng: Content, cùng Digital, Editor, Designer). Đầu ra là một HỒ SƠ NỘI DUNG, mỗi bước thêm một mục.

Phản biện kiểm bước Bài và kịch bản mẫu. Không đăng bài, không chạy quảng cáo khi Sếp chưa duyệt.

## Quy trình team trong nhóm

- Từ ý tưởng ra bài đăng (`y-tuong-thanh-bai-dang`)
- Lịch nội dung một tháng (`lich-noi-dung-thang`)
- Bẻ bài dài thành chuỗi post (`bai-dai-thanh-chuoi-post`)
