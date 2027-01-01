---
type: decision
created: 2027-01-01
updated: 2027-01-01
source: chat 2027-01-01 (73a72c79)
---
Sếp yêu cầu mỗi ngày mở một phiên chat mới trên Javis và làm theo đề xuất của em để giảm token (phiên cũ quá dài, mỗi lượt gửi lại toàn bộ lịch sử).

**Vì sao:** mỗi lượt đốt token theo độ dài phiên; Sếp thấy token tăng mạnh khi chat kéo dài.

**Áp dụng:**
- Mỗi ngày Sếp bấm "Chat mới" và đặt tên theo ngày. Em không tự mở được chat mới, chỉ nhắc Sếp.
- Đầu chat mới, em đọc file này và các việc dở dưới đây trước khi trả lời.
- Việc dở lúc 01/01/2027 12:12:
  - Checklist TATILAND: đã tick AA cho toàn bộ dòng "Duyệt" (tổng 380 dòng). Chưa tick các dòng Chưa duyệt, Dừng hoặc chưa có cột L. Sếp cần quyết về stt 429, 430 (Chưa duyệt, quá hạn 11h 31/12 ở MEDIA_MKT_TATILAND) và 7 việc tháng 10 còn Chưa duyệt.
  - Loop "Trực nhóm Zalo - trả lời khi tag": lệnh đổi 1 phút đã gửi 2 lần nhưng lịch vẫn hiện "mỗi 5 phút". Cần kiểm tra lại bằng javis_schedule op=list.
  - Sheets đang kết nối qua Composio. Gemini báo lỗi 429, Ollama báo lỗi 400: Sếp cần kiểm tra hạn mức và chọn lại model.
