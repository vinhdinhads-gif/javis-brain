---
type: preference
provenance: user
origin: javis-learned
created: 2026-12-30
updated: 2026-12-30
source: chat 2026-12-30 (73a72c79)
---
Sếp nhận thấy mỗi lần nhắn trong cùng một cuộc trò chuyện dài thì tốn quá nhiều token, và muốn Javis chủ động chuyển sang cuộc trò chuyện mới để tiết kiệm.

**Vì sao:** chi phí token tăng theo độ dài cuộc trò chuyện (Sếp nêu ngày 30/12/2026).

**Áp dụng:** khi cuộc chat dài, Javis nhắc Sếp mở chat mới. Trước khi nhắc, Javis ghi vào bộ nhớ việc đang treo, quyết định đã chốt và nhóm nào đang trực, để chat mới tiếp tục đúng mạch. Javis không tự mở được chat mới, Sếp là người bấm.
