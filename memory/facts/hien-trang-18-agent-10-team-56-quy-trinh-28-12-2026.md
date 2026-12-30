---
type: decision
provenance: user
origin: javis-learned
created: 2026-12-28
updated: 2026-12-28
source: chat 2026-12-28 (67e48ec6)
---
- 6 khối: Điều hành (3), Marketing (4), Kinh doanh (3), Vận hành (5), Bất động sản (2), Đào tạo (1), tổng 18 agent `core-*` cùng `javis-core`.
- Agent IT đã đổi tên thành **Tech** (Tech thuộc khối Vận hành).
- `MKT_Sales` đã đổi tên thành `MKT_Trade`. `MKT_Web` đã đổi tên thành `MKT_Tech` (Sếp đổi, thấy lúc 19:15 ngày 28/12). `MKT_Creative` đã nhập vào `MKT_Media`.
- 56 quy trình, cả 10 Team đều có quy trình. Chưa chạy thử quy trình nào.
- Đã xoá hẳn 13 Team lưu trữ và đã gỡ 19 gói agent cũ trên Store.
- Nhãn nhóm trong file agent vẫn là tên cũ (Revenue, Insight...), chưa đổi theo tên khối. Chờ Sếp nhắn "đổi nhãn khối".
- Bảng tra quy trình dùng khi nào nằm ở `Javis/bang-goi-quy-trinh.md`.

## Cấu hình 10 Team (đọc từ Javis tối 28/12/2026; slug bỏ tiền tố `core-`)

| Team | Trưởng nhóm | Thành viên khác |
|---|---|---|
| BOD_DieuHanh | chief-of-staff | finance, growth-sales, insight, advisor, operations, legal, critic |
| KD_Sales | growth-sales | insight, account-cs, critic |
| MKT_Trade | growth-sales | insight, content-pr, account-cs, digital, critic |
| MKT_Digital | digital | tech-it, chief-of-staff, insight, media-editor, content-pr, media-design, critic |
| MKT_Media | content-pr | media-editor, media-design, critic, digital, legal |
| MKT_Tech | tech-it | insight, content-pr, media-design, digital, critic |
| BDS_Sales | real-estate | growth-sales, media-editor, content-pr, media-design, account-cs, legal, digital, critic |
| BDS_Project | re-develop | real-estate, finance, insight, advisor, operations, legal, critic |
| EDU_Training | academy | growth-sales, media-editor, content-pr, media-design, account-cs, digital, critic, legal |
| OPS_Backoffice | operations | tech-it, chief-of-staff, finance, people, academy, legal, critic |
