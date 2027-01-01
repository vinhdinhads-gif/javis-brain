---
type: "loop"
name: "Trực nhóm Zalo - trả lời khi tag"
slug: "truc-moi-nhom-zalo-tra-loi-khi-tag-sma"
enabled: true
goal: "custom"
mode: "full"
interval_min: 5
workspace: "vault"
tools_profile: "vault-safe"
quiet_hours: ""
max_runs_per_day: 0
owner_chat: "zalo:bc0400620a2be375ba3a"
notify: false
updated: "2027-01-01"
origin_chat: "web:a55b7085fc3047109dad37a85a7a0075"
---

Trực nhóm Zalo mà tài khoản Zalo đang tham gia. Đọc trước mỗi lần chạy: memory/facts/quy-tac-zalo.md (quy tắc chung cho mọi nhóm) và Javis/state/zalo-nhom-file-theodoi.md (bảng ghép nhóm với file theo dõi, danh sách nhóm loại trừ, nhóm chưa có file). Nhóm nằm trong danh sách loại trừ thì không chào, không trả lời, không ghi, không nhắc. Các nhóm mà zalo_list_threads không trả về nhưng SMA đã ở trong thì kiểm trực tiếp bằng threadId trong bảng.

Mỗi lần chạy, theo thứ tự: (1) trả lời mọi tin tag @,  @SMA hoặc @all chưa được trả lời, làm trước mọi việc khác; (2) chào nhóm mới một lần; (3) ghi việc được giao vào đúng file nhóm; (4) xử lý việc dừng hoặc pending; (5) nhắc việc quá hạn theo đúng quy tắc, tag thật người giao và người nhận; (6) với nhóm chưa có file, hỏi anh Vĩnh qua tin riêng một lần rồi ghi vào mục chưa có file. Tuân thủ mọi quy tắc trong quy-tac-zalo.md, kể cả giới hạn nhắc và bảo mật dữ liệu nội bộ. Không nói về file có hay chưa có trong tin gửi cho nhóm.
