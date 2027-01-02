---
type: decision
created: 2027-01-02
updated: 2027-01-02
source: chat 2027-01-02 (35acd5ed)
---
Sếp duyệt ngày 02/01/2027: Linh (agent `tro-ly-sma-zalo`, tên hiển thị Linh_ZaloBot) đọc tin đã quét trong thư mục `tin-tuc/` của brain khi có câu hỏi về tin tức, kinh tế, thị trường, bất động sản, du lịch, thế giới.

**Vì sao:** lịch quét tin 07:00 mỗi sáng ghi file vào `tin-tuc/`, nhưng agent Linh không có chỉ dẫn đọc thư mục này nên trả lời không được [[linh-pham-vi-kien-thuc-mo-rong-01-01-2027]].

**Áp dụng:** lấy file tin mới nhất trong `tin-tuc/`, trích nguồn và ngày đăng, giữ nguyên ghi chú "cần kiểm chứng". Không có file thì nói chưa có tin đã quét, không bịa. Chỉ dẫn đã ghi trong `agents/tro-ly-sma-zalo.md`.
