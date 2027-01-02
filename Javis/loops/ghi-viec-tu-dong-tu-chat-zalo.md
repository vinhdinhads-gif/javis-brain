---
type: loop
name: Ghi việc tự động từ chat Zalo
slug: ghi-viec-tu-dong-tu-chat-zalo
enabled: true
goal: custom
mode: full
interval_min: 30
workspace: vault
tools_profile: vault-safe
quiet_hours: ''
max_runs_per_day: 0
owner_chat: web:5ef58514e2ed4f538843274b4b51e558
notify: true
updated: '2027-01-02'
origin_chat: web:5ef58514e2ed4f538843274b4b51e558
agent: tro-ly-sma-zalo
---

Loop ghi việc tự động từ chat Zalo (cộng sự Linh, agent Linh_ZaloBot). Chỉ quét và ghi file, KHÔNG gửi bất kỳ tin nào vào nhóm hay riêng ai, kể cả tin hỏi link file. Mọi phần trả lời, phản hồi, nhận việc, xác nhận đều do bot Linh làm; loop chỉ quét và ghi.

Khung giờ: chỉ chạy từ 6h đến 23h59, đúng theo prompt của Linh. Ngoài khung thì dừng ngay, không đọc tin, không ghi file.

Các bước:
1. Đọc file cấu hình bằng đường dẫn tuyệt đối: `C:\Users\Admin\javis-os\brains\Brain Default\memory\facts\quy-tac-zalo.md` và `C:\Users\Admin\javis-os\brains\Brain Default\Javis\state\zalo-nhom-file-theodoi.md` (bảng ghép nhóm với file Checklist). Không tìm trong thư mục `.claude`.
2. Với từng nhóm đã có file Checklist, đọc tin mới kể từ lần quét trước (zalo_get_history, dùng threadId, không dùng tên nhóm). Số nhóm trong báo cáo lấy từ bảng ghép, đếm đủ các nhóm có file, không đếm tay. Ngay trước khi viết báo cáo, quét lại tin mới của các nhóm đã quét; nếu có tin mới thì xử lý trước khi báo cáo.
3. Chỉ ghi việc có trong một tin GIAO VIỆC thật trên Zalo, người giao và người nhận là tên Zalo thật. Thiếu người giao hoặc người nhận thì vẫn ghi, ở cột Phụ trách ghi "chưa rõ" phần thiếu, và bot Linh tự phán đoán hỏi lại trong nhóm để người ta nêu tên Zalo (Sếp quyết 02/01/2027). Ghi đúng file của nhóm đó (việc SGH chỉ vào file SGH, TATILAND chỉ vào file TATILAND). Người giao không nói hạn: ghi hạn tạm 24 giờ theo quy tắc Zalo, không coi là hạn chính thức.
Mỗi dòng ghi mới phải điền cột "Nhóm" (H; tài liệu/mô tả chỉ ghi ở G) theo nhóm có tin giao việc, xem mục cột Nhóm trong Javis/state/zalo-nhom-file-theodoi.md.
4. Không ghi giờ tương đối ("lát nữa", "5 phút nữa") thành giờ chót; không lưu mật khẩu, số điện thoại hay thông tin nhạy cảm từ tin nhóm.
5. Ghi xong thì đọc lại file để kiểm đúng dòng vừa ghi. Chỉ được báo "đã ghi" khi đã đọc lại và khớp. Nếu connector Google Sheets gốc (mcp__claude_ai_Google_Sheets__*) lỗi hoặc không đọc lại được, thử đường dự phòng qua Composio (app `googlesheets`, tìm bằng javis_search_tools rồi chạy qua composio__COMPOSIO_SEARCH_TOOLS và composio__COMPOSIO_MULTI_EXECUTE_TOOL). Nếu cả hai đều không được, lưu nháp vào drafts/ trong vault và báo rõ "chưa ghi được", không được báo "đã ghi".
6. Nhóm chưa có file Checklist: KHÔNG ghi file và không tự tạo file. Bot Linh tự ghi nhớ việc được giao và trả lời trong nhóm; loop chỉ ghi vào nhật ký để anh Vĩnh xem (Sếp quyết 02/01/2027).
7. Ghi nhật ký lượt chạy vào Javis/loop-log/<ngày>.md: đã đọc nhóm nào, đã ghi gì, việc nào bị bỏ qua và lý do.

Không hứa việc gì với nhóm. Không đụng tiền, đơn hàng, quảng cáo, đăng bài.
