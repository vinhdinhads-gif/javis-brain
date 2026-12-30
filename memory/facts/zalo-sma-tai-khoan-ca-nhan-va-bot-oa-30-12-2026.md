---
type: business
provenance: user
origin: javis-learned
created: 2026-12-30
updated: 2026-12-30
source: chat 2026-12-30 (bdf261b4)
---
- **SMA** là tài khoản Zalo cá nhân của Sếp (trước đó nhãn là Smart Agency), đã nối vào Javis bằng QR qua Zalo Agent MCP ngày 30/12/2026. Tin gửi ra nhóm hiện dưới tên SMA.
- **Bot JavisOS Vĩnh** KHÔNG phải OA (trí nhớ cũ ghi sai, đã sửa 30/12/2026). Nó là **Zalo Bot nền tảng (Zalo Platform / Zalo Bot Creator)**, cùng loại với "Bot Cham Cong SG2" bên SGH - nhãn "Tài khoản Bot", danh mục Tiện Ích, mô tả "Bot thông báo trên Javis OS". Loại này THÊM ĐƯỢC vào nhóm và đăng tin trong nhóm hợp lệ. HIỆN CHƯA ráp vào nhóm và CHƯA nối token vào Javis (Javis đang chạy Zalo bằng tài khoản cá nhân SMA, một đường riêng).
- Kỹ thuật Zalo Bot nền tảng: tạo qua OA "Zalo Bot Manager" trong app Zalo, tên bắt đầu bằng "Bot", nhận Bot Token (không hết hạn tới khi reset). API base `https://bot-api.zaloplatforms.com/bot<TOKEN>/<method>` (token nằm trong path). sendMessage: chat_id + text (1-2000 ký tự), parse_mode markdown/html, có text_styles theo offset UTF-16. Nhận tin: getUpdates (long polling) HOẶC webhook, hai cái loại trừ nhau. Có hạn mức tin/tháng (chưa rõ số). QUAN TRỌNG: trong NHÓM, bot platform chỉ nhận tin khi bị **tag hoặc reply** nó, KHÔNG thấy mọi tin như tài khoản cá nhân SMA. chat.id trong getUpdates chính là id nhóm. Nguồn: docs.zaloplatforms.com/docs/BOT.
- Nhắn trực tiếp vào SMA thì không có ai trả lời. SMA chỉ hoạt động khi Javis điều khiển.
- Nhóm thử nghiệm: **Coming soon 🍀**. Loop trực nhóm do agent **core-observer** chạy, quét mỗi 2 phút, chỉ trả lời khi có người tag SMA, `notify: false`.
- Sếp chốt: SMA **trả lời ngay trên nhóm**, không nhắn riêng. Gặp câu hỏi dữ liệu mật thì đáp trong nhóm rằng đây là thông tin nội bộ, em xin chuyển anh Vĩnh xử lý, rồi dừng. Xem [[khong-tiet-lo-du-lieu-mat-ra-ngoai]].
- Hướng về sau khi SMA ở nhiều nhóm: một đầu mối trực chung do core-observer đảm nhiệm, mỗi nhóm một dòng cấu hình (bật/tắt, giọng, được tự trả lời hay chỉ báo Sếp). Chưa dựng.
- Lỗi Node/npx của tool Zalo đã hết sau khi Sếp reboot máy.
