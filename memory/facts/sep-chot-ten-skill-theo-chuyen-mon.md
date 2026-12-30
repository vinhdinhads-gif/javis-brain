---
type: decision
provenance: user
origin: javis-learned
created: 2026-12-29
updated: 2026-12-29
---
Ngày 29/12/2026 Sếp bác các kiểu đặt tên theo Team, theo mảng, theo agent, vì một skill có thể dùng cho nhiều team, phòng ban và mảng. Sếp muốn tên đi theo chuyên môn, ví dụ `ads_meta`, `ads_google`, `video_talkinghead`.

Javis đề xuất công thức `chuyên môn-việc`, thêm đuôi ngành (như `-bds`) chỉ khi skill chỉ dùng được cho ngành đó. Dùng gạch nối thay gạch dưới vì chuẩn tên skill chỉ nhận gạch nối. Ví dụ: `plan-media-bds`, `video-kichban-bds`, `ads-lead-bds`.

**Vì sao:** skill là kho chung, không thuộc riêng team nào.
**Áp dụng:** đặt hoặc đổi tên skill công ty theo chuyên môn. Chưa đổi hàng loạt, Sếp còn duyệt bảng 355 skill và chốt skill để xuất bản.
