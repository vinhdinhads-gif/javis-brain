---
name: video-talking-head
description: "Dựng clip Talking Head dọc tiếng Việt: Style 1 chữ cam theo cụm và zoom bám người, Style 2 Typography + Zoom chữ hồng nhảy sau nhân vật, có SFX, và quy trình toàn cảnh. Dùng khi Sếp muốn dựng video người nói trước máy, thêm chữ và hiệu ứng âm thanh."
group: "Video"
---

# Video Talking Head (V11)

Gốc mã: `C:\DuLieu\90_Cong-Cu\Video-Skills\giai-nen\a` (gọi là GỐC). Không sửa file trong GỐC, kết quả đặt ở thư mục dự án riêng.

## Quy trình
1. Video mới mà chưa chọn kiểu thì hỏi một lần: Style 1 bình thường hay Style 2 Typography + Zoom. Đợi trả lời rồi mới dựng.
2. Đọc `GỐC\talking-head-v4\SKILL.md` và làm theo. Yêu cầu rõ "toàn cảnh" hoặc "toàn người" thì đọc `GỐC\talking-head\references\toan-canh.md`.
3. Chạy `--preview`, gửi ảnh duyệt, được duyệt mới xuất.

## Lưu ý trên máy này
- Cần thư viện theo `talking-head-v4\requirements.txt`. Tính đến 31/12/2026 Python chung còn thiếu scipy, soundfile, opencv-python, onnxruntime. Kiểm tra bằng `scripts/check.py`; thiếu thì hỏi Sếp trước khi cài.
- Nhận giọng: dùng faster-whisper có sẵn ở `C:\DuLieu\90_Cong-Cu\Whisper`, không cài lại. Đặt biến `TALKING_HEAD_MODEL` trỏ tới mô hình large-v3-turbo trong `Whisper\models`.
- Quyền sử dụng phông chữ, SFX (nhất là AMANFX) chưa được xác minh. Nhắc Sếp trước khi chạy quảng cáo.
- `scripts/openverse_sfx.py` tải âm thanh từ mạng, chỉ chạy khi Sếp cần.
