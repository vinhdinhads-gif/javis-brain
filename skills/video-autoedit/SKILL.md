---
name: video-autoedit
description: "Dựng video dọc 9:16 tiếng Việt từ video thô (bộ AutoEdit v8): cắt khoảng lặng, chia cảnh, chọn hiệu ứng, storyboard, xuất MP4. Dùng khi Sếp gọi AutoEdit hoặc đưa video kèm phụ đề cần dựng storyboard."
group: "Video"
---

# AutoEdit v8

Xưởng dựng nằm ở `C:\DuLieu\90_Cong-Cu\Video-Skills\bo-11\giai-nen\AutoEditv8\AutoEdit`.

## Cách làm
1. Đọc `CLAUDE.md` trong xưởng (quy trình đầy đủ), `effects/CATALOG.md` và mẫu `presets/khung.md` hoặc `presets/toan_canh.md`.
2. Mỗi video làm trên một bản sao của xưởng đặt trong thư mục dự án, giữ nguyên bản gốc. Video vào `input/`, thành phẩm ra `output/`.
3. Dừng ở storyboard chờ Sếp chốt rồi mới dựng.

## Lưu ý trong Javis
- KHÔNG chạy `cai-dat/chay-cai-dat.bat`: nó xin quyền Administrator và cài lại nhiều thứ máy đã có.
- Không tự cài thư viện. Thiếu thì đối chiếu máy trước rồi xin Sếp duyệt. faster-whisper và mô hình large-v3-turbo đã có ở `C:\DuLieu\90_Cong-Cu\Whisper`.
- Đường dẫn thư viện phông, hiệu ứng âm thanh, nhạc trong `CLAUDE.md` còn để trống: hỏi Sếp.
- Quyền dùng phông kèm theo chưa kiểm chứng. Chưa dựng thử lần nào trên máy này.
