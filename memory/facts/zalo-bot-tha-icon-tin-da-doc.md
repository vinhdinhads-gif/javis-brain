---
type: preference
created: 2027-01-02
updated: 2027-01-02
source: chat 2027-01-02 (c35fcbce)
---
Sếp dặn (02/01/2027): tin Zalo đã đọc thì thả icon. Sếp chốt 12:28: chọn icon theo nội dung tin (like, heart, haha, wow, cry, angry), không cố định 👍; bot chỉ dùng được 6 icon này. Sếp chốt cùng ngày (12:16): CHỈ bot Linh_ZaloBot thả, cả chat cá nhân lẫn nhóm mà bot phục vụ; KHÔNG ghi vào loop ghi việc. Không thả vào dòng báo thả cảm xúc; không thả bù tin cũ. Sếp dặn thêm 12:17: áp dụng cho bất cứ nhóm nào và tin cá nhân thường. Bot đã để audience "all" trong server/chatbots.json nên nhóm mới tự được tính, không cần thêm từng nhóm. Còn hở: tin bị bộ phán xử loại trước khi gọi model thì không được thả (cần sửa mã mới thả đủ).

**Vì sao:** để người gửi biết tin đã được đọc.

**Áp dụng:** đã ghi vào agents/tro-ly-sma-zalo.md và thêm bài học cho bộ phán xử của bot. Thả cảm xúc không thay câu trả lời khi anh Vĩnh dặn việc hoặc khi được tag.
