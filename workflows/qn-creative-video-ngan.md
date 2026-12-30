---
type: workflow
name: Sản xuất video ngắn
slug: qn-creative-video-ngan
status: active
group: MKT_Media
description: Từ chủ đề ra kịch bản video ngắn chia cảnh, hướng dẫn dựng và tối ưu theo nền tảng. Dùng được cho video AI bất động sản.
steps:
- agent: core-content-pr
  task: 'Tìm 3 góc cho video ngắn về: {{input}}. Chọn góc mạnh nhất và nói vì sao.'
- agent: core-media-editor
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Viết kịch bản 30 đến 60 giây chia cảnh: hình, lời thoại, chữ trên hình, âm thanh, nhịp cắt, móc câu 3 giây đầu.'
- agent: core-content-pr
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Tối ưu theo nền tảng (TikTok, Reels, Shorts): độ dài, tiêu đề, mô tả, thẻ, ảnh bìa, giờ đăng.'
- agent: core-content-pr
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Biên tập lại kịch bản cho chắc và đúng giọng. Cuối cùng 3 dòng cho Sếp.'
  verify_agent: core-critic
  max_retries: 1
updated: '2026-12-27'
---

Từ chủ đề ra kịch bản video ngắn chia cảnh, hướng dẫn dựng và tối ưu theo nền tảng. Dùng được cho video AI bất động sản.

Quy trình team của MKT_Media. Danh mục ở `Javis/quy-trinh-team.md`.
