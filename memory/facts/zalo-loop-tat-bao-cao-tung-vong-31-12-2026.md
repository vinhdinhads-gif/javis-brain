---
type: decision
provenance: user
origin: javis-learned
created: 2026-12-31
updated: 2026-12-31
---
Ngày 31/12/2026 Sếp chốt tắt báo cáo từng vòng của loop "Trực nhóm Zalo" (`notify: false`), giữ chu kỳ 5 phút, và chưa cần thêm câu dặn báo riêng vào nội dung loop. Lý do: Sếp bị nhận quá nhiều thông báo.

Hệ quả (Javis đọc mã): tắt như vậy cũng tắt luôn báo cáo khi vòng lỗi hoặc loop tự tạm dừng. Loop từng tự dừng từ 13:12 ngày 31/12 sau 3 vòng không đạt kiểm chứng, sau đó đã bật lại.

**Áp dụng:** khi Sếp hỏi vì sao tag không được trả lời, hoặc trước khi nói loop đang chạy, đọc `Javis/loop-state.json`. Xem [[zalo-loop-tu-tam-dung]].
