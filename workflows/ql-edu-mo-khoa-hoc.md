---
type: workflow
name: 'Quy trình lớn Đào tạo: mở một khóa học marketing'
slug: ql-edu-mo-khoa-hoc
status: active
group: EDU_Training
description: Từ nhu cầu học viên đến chương trình, giá và hòa vốn, tuyển sinh, sản xuất nội dung, soát pháp lý, chăm học viên và cải tiến.
steps:
- agent: core-academy
  task: |
    Tiếp nhận đầu vào sau: {{input}}

    Lập HỒ SƠ KHÓA HỌC. NHU CẦU VÀ ĐẦU RA: ai học, đang kẹt gì, học xong làm được gì, đo bằng bài nào. Thiếu dữ liệu thì ghi "THIẾU", không bịa số.
- agent: core-academy
  task: |
    HỒ SƠ KHÓA HỌC hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. CHƯƠNG TRÌNH VÀ LÃI LỚP: đề cương từng buổi, bài thực hành, học phí đề xuất, điểm hòa vốn, lãi 3 mức sĩ số. Không lộ dữ liệu khách agency.
- agent: core-growth-sales
  task: |
    HỒ SƠ KHÓA HỌC hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. OFFER VÀ PHỄU TUYỂN SINH: gói học, tài liệu miễn phí, trang đích, chuỗi email, lịch mở đăng ký.
- agent: core-digital
  task: |
    HỒ SƠ KHÓA HỌC hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. QUẢNG CÁO: kênh, ngân sách đề xuất, chỉ số mục tiêu (ghi là mục tiêu), cách đo.
- agent: core-content-pr
  task: |
    HỒ SƠ KHÓA HỌC hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. NỘI DUNG: lịch bài và kịch bản video tuyển sinh.
- agent: core-legal
  task: |
    HỒ SƠ KHÓA HỌC hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. PHÁP LÝ: điều kiện mở lớp, việc dùng chữ chứng chỉ, chính sách hoàn phí, sự đồng ý dùng hình học viên; chưa chắc ghi CHƯA XÁC MINH.
- agent: core-account-cs
  task: |
    HỒ SƠ KHÓA HỌC hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. HỌC VIÊN: nhận lớp, nhắc lịch, khảo sát giữa và cuối khóa, xử lý hoàn phí, giới thiệu.
- agent: core-academy
  task: |
    HỒ SƠ KHÓA HỌC hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. KẾT LUẬN: mở hay chưa, mốc chốt trước khai giảng 5 ngày, việc, người, hạn, phần Sếp duyệt.
  verify_agent: core-critic
  max_retries: 1
updated: '2026-12-28'
---

Từ nhu cầu học viên đến chương trình, giá và hòa vốn, tuyển sinh, sản xuất nội dung, soát pháp lý, chăm học viên và cải tiến.

Quy trình của Team EDU_Training. Đầu ra là HỒ SƠ KHÓA HỌC.

## Quy trình team trong nhóm

- Soạn giáo án và học liệu một khóa (`qn-edu-giao-an`)
- Chiến dịch tuyển sinh một lớp (`qn-edu-tuyen-sinh`)
- Chăm học viên và tổng kết lớp (`qn-edu-cham-hoc-vien`)
