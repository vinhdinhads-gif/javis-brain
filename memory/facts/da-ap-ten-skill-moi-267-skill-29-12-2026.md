---
type: decision
provenance: user
origin: javis-learned
created: 2026-12-29
updated: 2026-12-29
source: chat 2026-12-29 (19c28a51)
---
Ngày 29/12/2026 Sếp chốt áp ngay quy cách tên skill theo tiền tố chuyên môn, không đợi chốt frontmatter. Javis đã đổi 267 skill (tổng vẫn 355), đồng bộ sang agent, quy trình, bản `.claude/skills`, bộ nhớ và các nháp. Sao lưu ở `Javis/backup-doi-ten-skill-2026-12-29.zip`.

**Vì sao:** Sếp muốn bản vá, bản nháp và bản lưu thật đều dùng tên mới, đồng bộ từ skill đến agent và quy trình.

**Áp dụng:** Mọi việc sửa skill từ nay dùng tên mới. Đổi tên thì phải sửa cùng lúc ở agent, quy trình, đường dẫn giữa các skill. Nếu gói skill cập nhật làm tên cũ xuất hiện lại thì rà lại. Khi bắt đầu việc mới, nhắc Sếp các việc cũ còn treo: (1) chốt frontmatter và markdown rồi làm theo tên mới, (2) nhóm tài chính (`finance-close-month`, `finance-payroll-prep`, `finance-tax-prep`...) chưa có tiền tố `finance-`, (3) `seo-page` còn thiếu bước cài `seo setup`, (4) skill ads còn thiếu thư viện Python (Pillow, requests, playwright). Việc nào cần cài thì đối chiếu trước.
