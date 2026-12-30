---
type: workflow
name: "Quy trình lớn Digital: vận hành kênh quảng cáo và tìm kiếm"
slug: ql-digital-van-hanh-kenh
status: active
group: MKT_Digital
description: "Quy trình tổng của Team Digital: từ brief khách ra kế hoạch kênh quảng cáo và tìm kiếm hoàn chỉnh, có đo lường, kiểm toán trước khi chạy và nhịp báo cáo. Dùng khi nhận một khách hoặc một chiến dịch mới cần chạy quảng cáo Meta, TikTok, Google hoặc làm SEO, AEO."
steps:
- agent: core-digital
  task: |
    Bạn là trưởng Team Digital. Tiếp nhận brief sau: {{input}}

    Lập HỒ SƠ KÊNH gồm: mục tiêu kinh doanh, KPI chính (CPA, ROAS, số khách tiềm năng), ngân sách, thời gian, thị trường, sản phẩm, kênh dự kiến. Chỗ nào brief thiếu thì ghi rõ "THIẾU" và câu cần hỏi khách, không tự bịa số.
- agent: core-digital
  task: |
    Hồ sơ kênh hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục ĐO LƯỜNG: các sự kiện chuyển đổi phải đo, pixel và API chuyển đổi cần cài, cách gắn UTM, số liệu nền cần chốt trước khi chạy, rủi ro sai số.
- agent: core-digital
  task: |
    Hồ sơ kênh hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục TÌM KIẾM: nhóm từ khoá chính theo ý định mua, khoảng trống so với đối thủ, việc SEO kỹ thuật và nội dung ưu tiên, việc cần làm để được AI trích dẫn (AEO). Ghi rõ phần nào cần dữ liệu Search Console thật để xác nhận.
- agent: core-digital
  task: |
    Hồ sơ kênh hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục MẠNG XÃ HỘI TRẢ PHÍ cho Meta và TikTok: cấu trúc chiến dịch theo phễu (nhận biết, cân nhắc, chuyển đổi), tệp đối tượng, vị trí hiển thị, chiến lược giá thầu.
- agent: core-digital
  task: |
    Hồ sơ kênh hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục YÊU CẦU MẪU QUẢNG CÁO để bàn giao cho Team Creative: số mẫu theo từng tầng phễu, định dạng, thông điệp, móc câu 3 giây đầu, các biến thể để thử nghiệm.
- agent: core-digital
  task: |
    Hồ sơ kênh hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục KẾ HOẠCH TRUYỀN THÔNG TỔNG: bảng chia ngân sách theo kênh và theo tuần, KPI theo kênh, lịch thử nghiệm A/B, ngưỡng dừng và ngưỡng tăng ngân sách.
- agent: core-digital
  task: |
    Hồ sơ kênh hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục KIỂM TOÁN TRƯỚC KHI CHẠY: checklist từng kênh (đo lường, đối tượng, ngân sách, chính sách quảng cáo, trang đích), các lỗi phải sửa trước khi bật, và kết luận "sẵn sàng" hoặc "chưa sẵn sàng".
  verify_agent: core-critic
  max_retries: 1
- agent: core-digital
  task: |
    Hồ sơ kênh hiện có:

    {{prev}}

    Giữ nguyên hồ sơ trên, thêm mục NHỊP BÁO CÁO: chỉ số theo dõi hằng ngày, báo cáo tuần (quy trình bao-cao-quang-cao-tuan), săn ngân sách lãng phí (san-ngan-sach-lang-phi), đọc Search Console hằng tháng (doc-search-console-thang), và ai nhận báo cáo. Cuối cùng viết 5 dòng tóm tắt cho Sếp: kế hoạch này cần duyệt gì trước khi tiêu tiền.
updated: '2026-12-27'
---

Quy trình tổng của Team Digital (trưởng: Digital). Đầu ra là một HỒ SƠ KÊNH duy nhất, mỗi bước thêm một mục, không bước nào xoá phần trước.

Bàn giao: mục "Yêu cầu mẫu quảng cáo" sang Team Creative, mục "Đo lường" và "Nhịp báo cáo" sang Team Insight. Không bật chiến dịch tiêu tiền khi Sếp chưa duyệt. Bản đồ đầy đủ ở `Javis/quy-trinh-phong.md`.

## Quy trình team trong nhóm

- Báo cáo quảng cáo tuần (`bao-cao-quang-cao-tuan`)
- Săn ngân sách lãng phí (`san-ngan-sach-lang-phi`)
- Đọc Search Console hàng tháng (`doc-search-console-thang`)
- Cài và kiểm đo lường chuyển đổi (`qn-digital-do-luong`)
- Kiểm toán tài khoản quảng cáo (`qn-digital-kiem-toan-tai-khoan`)
- Dựng chiến dịch Meta (`qn-digital-chien-dich-meta`)
- Dựng chiến dịch TikTok (`qn-digital-chien-dich-tiktok`)
- Dự án SEO và AEO 90 ngày (`qn-digital-seo-aeo-90-ngay`)
