---
type: workflow
name: Soạn giáo án và học liệu một khóa
slug: qn-edu-giao-an
status: active
group: EDU_Training
description: Từ chuẩn đầu ra ra đề cương, bài thực hành, tiêu chí đạt, slide và video.
steps:
- agent: core-academy
  task: |
    Tiếp nhận đầu vào sau: {{input}}

    Lập BỘ HỌC LIỆU. Chuẩn đầu ra, đề cương từng buổi, bài thực hành, tiêu chí đạt. Thiếu dữ liệu thì ghi "THIẾU", không bịa số.
- agent: core-content-pr
  task: |
    BỘ HỌC LIỆU hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. Dàn slide, ví dụ, tài liệu phát, kịch bản video bài giảng.
- agent: core-media-design
  task: |
    BỘ HỌC LIỆU hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. Brief mẫu slide và ấn phẩm lớp học.
- agent: core-media-editor
  task: |
    BỘ HỌC LIỆU hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. Kế hoạch quay dựng video bài giảng: cảnh, âm thanh, phụ đề.
- agent: core-academy
  task: |
    BỘ HỌC LIỆU hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. Bản chốt và danh sách việc còn thiếu trước khai giảng.
  verify_agent: core-critic
  max_retries: 1
updated: '2026-12-28'
---

Từ chuẩn đầu ra ra đề cương, bài thực hành, tiêu chí đạt, slide và video.

Quy trình của Team EDU_Training. Đầu ra là BỘ HỌC LIỆU.
