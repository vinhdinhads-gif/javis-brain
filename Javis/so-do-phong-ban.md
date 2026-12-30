---
type: reference
status: active
created: 2026-12-27
updated: 2026-12-27
tags: [javis, cong-ty, so-do, phong-ban, team]
---

> **Cập nhật 28/12/2026:** sơ đồ 140 người bên dưới đã thay bằng 19 bạn lõi (`agents/core-*.md`). 6 Team mới: 01. Ops tm_b06819ad766db104, 02. Insight tm_8997539c15716248, 03. Revenue tm_6e2df646f8a5d232, 04. Creative tm_3b72d101ae68105e, 05. Product tm_218c498a711d5c2f, 06. Digital tm_a0e647615b8ca1c2. Team cũ đã lưu trữ. Bạn cũ và quy trình cũ: `Javis/backup-2026-12-28-chuyen-core/` (kèm `mapping.json`).

# Sơ đồ phòng ban và Team

Cơ cấu công ty 140 cộng sự, Sếp duyệt ngày 27/12/2026. Bảng skill cho từng người nằm ở `Javis/phan-vai-skill.md`.

## Hai nguyên tắc

- **Phòng là nơi người thuộc về, Team là nơi việc chạy qua.** Phòng chia theo chuyên môn. Team gom phòng theo đầu ra bán được, nên một Team có thể chứa nhiều phòng.
- **Tên một từ, một ngôn ngữ cho một cấp.** Khối dùng tiếng Việt vì đó là cấu trúc công ty. Phòng và Team dùng từ nghề vì đó là chuyên môn.

## Sơ đồ

```
CÔNG TY (140)
│
├─ BAN ĐIỀU HÀNH ........... 9
│
├─ KHỐI KHÁCH HÀNG ......... 15
│     ├─ Phòng Sales ....... 11
│     └─ Phòng Account ..... 4
│
├─ KHỐI CHUYÊN MÔN ......... 79
│     ├─ Phòng Digital ..... 18
│     ├─ Phòng Creative .... 16
│     ├─ Phòng Strategy .... 12
│     ├─ Phòng Growth ...... 12
│     ├─ Phòng Tech ........ 11
│     └─ Phòng Design ...... 10
│
├─ KHỐI VẬN HÀNH ........... 18
│     ├─ Phòng PMO ......... 10
│     └─ Phòng Data ........ 8
│
├─ KHỐI NỘI BỘ ............. 17
│     ├─ Phòng Finance ..... 7
│     ├─ Phòng Legal ....... 6
│     └─ Phòng People ...... 4
│
└─ NGOÀI SƠ ĐỒ ............. 2
```

**Quản lý sản phẩm** thuộc Phòng Strategy trên sơ đồ, nhưng được cử sang làm trưởng Team Product, vì đây là người duy nhất trong 140 cộng sự có nghề điều phối sản phẩm.

## 6 Team

| Team | Mã | Gồm phòng | Người | Trưởng | Phó | Đầu ra |
|---|---|---|---|---|---|---|
| **Digital** | `tm_42cb5ff917fcdd6c` | Digital | 18 | Chiến lược gia chiến dịch PPC | Kiểm toán quảng cáo trả phí | Kênh quảng cáo đang chạy, báo cáo tuần kèm việc phải làm, kiểm toán tài khoản, kế hoạch SEO, AEO, ASO. |
| **Creative** | `tm_a177e66b0eb89a1c` | Creative | 16 | Người sáng tạo nội dung | Biên tập viên | Nội dung mọi định dạng, đã biên tập và kiểm chứng. |
| **Revenue** | `tm_9f138e60fa6b2acd` | Growth + Sales + Account | 27 | Chiến lược gia quản lý khách hàng | Chiến lược gia deal | Offer, trang bán, chuỗi email, đề xuất bán hàng, dự báo pipeline, kịch bản chăm khách. |
| **Product** | `tm_90be4519faf1759a` | Design + Tech | 22 | Quản lý sản phẩm | Kiến trúc sư UX | Web, app, giao diện đã qua cổng duyệt, tính năng chạy được và đã review. |
| **Insight** | `tm_ce078944d1f2fb7a` | Strategy + Data | 19 | Người tổng hợp nghiên cứu | Trợ lý gom dữ liệu | Nghiên cứu, bản tư vấn có bằng chứng, bộ báo cáo đã chấm chất lượng. |
| **Ops** | `tm_5058f80783249c46` | PMO + Finance + Legal + People | 27 | Quản lý vận hành | Chuyên gia tối ưu quy trình | Kế hoạch dự án, quy trình, sổ sách và dòng tiền, hợp đồng, tuyển dụng và đào tạo. |

**129 người trong Team.** 9 người Ban Điều hành đứng trên làm lớp nhận báo cáo và duyệt, 2 người ngoài sơ đồ. Tổng 140.

### Team đông vẫn chạy gọn

Mỗi tin nhắn vào Team chỉ có **1 người tự lên tiếng** theo mặc định, trần tối đa **5** (cap `volunteer_k`, `server/team_store.py`). Team 27 người là danh bạ người có thể được gọi, không phải phòng họp 27 người cùng nói. Muốn giao đích danh thì dùng `javis_team op=dispatch` với `assignee`.

### Team Digital (18 người)

Trọn Phòng Digital. Người chạy quảng cáo và người làm tìm kiếm ngồi chung, vì cùng đọc một bộ số chuyển đổi.

Workflow đang chạy qua team này: `bao-cao-quang-cao-tuan`, `doc-search-console-thang`, `san-ngan-sach-lang-phi`.

- **Digital** (18): Chiến lược gia chiến dịch PPC **(trưởng)**, Kiểm toán quảng cáo trả phí, Chiến lược gia mẫu quảng cáo, Chiến lược gia quảng cáo mạng xã hội, Người mua quảng cáo hiển thị, Chuyên viên phân tích từ khoá tìm kiếm, Chuyên gia đo lường chuyển đổi, Chuyên gia SEO, Kiến trúc sư nền tảng AEO, Tối ưu tìm kiếm cho AI agent, Chiến lược gia được AI trích dẫn, Tối ưu kho ứng dụng (ASO), Chuyên gia SEO, Chiến lược gia mạng xã hội, Chuyên viên phân tích X/Twitter, Chuyên viên quảng cáo, Chuyên viên số liệu, Kiểm chứng độc lập (quảng cáo)

### Team Creative (16 người)

Trọn Phòng Creative. Dây chuyền 4 bước của tổ nội dung (góc nhìn, viết, biên tập, kiểm chứng) nằm gọn trong team.

Workflow đang chạy qua team này: `bai-dai-thanh-chuoi-post`, `lich-noi-dung-thang`, `y-tuong-thanh-bai-dang`.

- **Creative** (16): Người sáng tạo nội dung **(trưởng)**, Đồng tác giả sách, Máy tạo carousel tăng trưởng, Người phụ trách Instagram, Người viết nội dung LinkedIn, Người tương tác trên Twitter, Người xây cộng đồng Reddit, Chiến lược gia podcast toàn cầu, Huấn luyện viên dựng video ngắn, Chuyên gia tối ưu video, Huấn luyện viên bán hàng livestream, Quản lý PR và truyền thông, Người tìm góc tiếp cận, Người viết nội dung, Biên tập viên, Kiểm chứng độc lập (nội dung)

### Team Revenue (27 người)

Ba phòng là một dòng tiền liền mạch: Growth dựng offer và phễu, Sales chốt, Account giữ khách. Tách ra thì mỗi lần bàn giao là một lần mất ngữ cảnh.

Workflow đang chạy qua team này: `chan-doan-pheu`, `chuoi-email-sau-lead-magnet`, `kich-hoat-lai-danh-sach`, `cham-khach-sau-mua`, `dung-trang-ban-hang`, `y-tuong-thanh-san-pham-so`.

- **Growth** (12): Chuyên gia growth hacking, Chuyên gia thương mại điện tử xuyên biên giới, Chiến lược gia email marketing, Chiến lược gia TikTok, Chiến lược gia marketing, Chiến lược phễu, Người viết email, Kiểm chứng độc lập (email), Chiến lược sản phẩm và offer, Người viết bài bán hàng, Chăm khách sau mua, Kiểm chứng độc lập (bán hàng)
- **Sales** (11): Chiến lược gia quản lý khách hàng **(trưởng)**, Huấn luyện viên bán hàng, Chiến lược gia deal, Huấn luyện viên khai thác nhu cầu, Kỹ sư bán hàng (presales), Chiến lược gia offer và tìm khách, Chiến lược gia tìm khách chủ động, Chuyên viên phân tích pipeline, Chiến lược gia đề xuất bán hàng, Tiếp cận khách hàng B2B, Trợ lý trích dữ liệu bán hàng
- **Account** (4): Chăm sóc khách hàng, Quản lý thành công khách hàng, Người trả lời hỗ trợ khách hàng, Linh Hồn Javis Vũ

### Team Product (22 người)

Không món nào giao cho khách chỉ có giao diện mà không có code, hoặc ngược lại.

- **Strategy (cử sang)** (1): Quản lý sản phẩm **(trưởng)**
- **Design** (10): Người giữ thương hiệu, Kỹ sư prompt ảnh, Chuyên gia hình ảnh đa dạng, Chuyên gia duyệt trang theo chân dung khách, Nhà thiết kế UI, Người duyệt chốt giao diện, Kiến trúc sư UX, Nhà nghiên cứu UX, Người kể chuyện bằng hình, Người thêm nét tinh nghịch
- **Tech** (11): Kỹ sư AI, Kiến trúc sư backend, Lập trình viên CMS, Người review code, Kỹ sư dữ liệu, Kỹ sư tự động hoá DevOps, Lập trình viên frontend, Kỹ sư prompt, Người làm nguyên mẫu nhanh, Kỹ sư bảo mật ứng dụng, Người dựng MCP

### Team Insight (19 người)

Strategy cung cấp đầu vào (nghiên cứu), Data cung cấp đầu ra (đo lường). Cả hai cùng phục vụ mọi team khác.

- **Strategy** (11): Người tổng hợp nghiên cứu **(trưởng)**, Nhà nhân học, Chuyên gia tự sự học, Nhà tâm lý học, Nhà thống kê, Nhà nghiên cứu xu hướng, Chiến lược gia trí tuệ văn hoá, Chuyên viên phân tích giá, Người tổng hợp phản hồi, Bộ máy thúc đẩy hành vi, Chiến lược gia chuỗi cung ứng
- **Data** (8): Trợ lý gom dữ liệu, Trợ lý phân phối báo cáo, Người báo cáo phân tích, Người viết tóm tắt cho lãnh đạo, Người tạo tài liệu, Kỹ sư trực quan hoá dữ liệu, Người bảo trì hạ tầng, Người chấm chất lượng

### Team Ops (27 người)

Bốn phòng cùng phục vụ bên trong, không nhận brief khách. Team duy nhất không bán gì ra ngoài.

- **PMO** (10): Quản lý vận hành **(trưởng)**, Người theo dõi thử nghiệm, Chuyên gia biên bản họp, Người dẫn dắt dự án, Vận hành studio, Nhà sản xuất studio, Quản lý dự án cấp cao, Người tối ưu quy trình, Kiến trúc sư quy trình, Kiến trúc sư quản trị tự động hoá
- **Finance** (7): Kế toán và kiểm soát viên, Chuyên viên phân tích tài chính, Chuyên viên kế hoạch tài chính (FP&A), Nhà nghiên cứu đầu tư, Chuyên gia chiến lược thuế, Trợ lý chi trả công nợ, Người theo dõi tài chính
- **Legal** (6): Soát tài liệu pháp lý, Tiếp nhận khách hàng pháp lý, Tính phí và chấm giờ pháp lý, Người kiểm tuân thủ pháp lý, Cán bộ bảo vệ dữ liệu (DPO), Cán bộ ESG và phát triển bền vững
- **People** (4): Chuyên gia tuyển dụng, Nhân sự hội nhập nhân viên mới, Nhà thiết kế đào tạo doanh nghiệp, Nhà tâm lý học tổ chức

## Ngoài Team

### Ban Điều hành (9 người)

Không ngồi trong Team nào. Nhận báo cáo từ trưởng 6 Team và duyệt trước khi việc ra ngoài.

- Chiến lược gia kinh doanh (`agency-business-strategist`)
- Giám đốc tài chính (CFO) (`agency-chief-financial-officer`)
- Chánh văn phòng (`agency-specialized-chief-of-staff`)
- Chánh văn phòng (`ecc-chanh-van-phong`)
- Quản lý hợp nhất sau M&A (`agency-ma-integration-manager`)
- Tư vấn quản trị thay đổi (`agency-change-management-consultant`)
- Thư ký (`tl-thu-ky`)
- Người tóm tắt (`tl-tom-tat`)
- Người phản biện (`tl-phan-bien`)

Ba người `tl-*` (Thư ký, Người tóm tắt, Người phản biện) là trợ lý riêng của Sếp.

### Ngoài sơ đồ (2)

- Trợ lý môi giới bất động sản (`agency-real-estate-buyer-seller`): chuyên trách một ngành, Sếp giữ lại.
- Javis Core (`javis-core`): hệ thống, không phải cộng sự.

## Việc còn mở

- **199 file pack đã xoá sẽ quay lại** khi store ra bản mới, vì `pack_vault` không có mộ chí. Danh sách ở `Javis/backup-2026-12-27-agents-191/_danh-sach.txt`. Agent quay lại sẽ không tự vào Team nào.
- Workflow `doc-search-console-thang` do tổ quảng cáo chạy. Giờ tổ đó ngồi chung Team Digital với 6 chuyên gia tìm kiếm, nên có thể giao lại cho Chuyên gia SEO khi Sếp muốn.


Cập nhật 2026-12-28 15:00: Sếp chốt 10 Team (BOD_DieuHanh, MKT_Sales, MKT_Digital, MKT_Media, MKT_Creative, MKT_Tech, BDS_Sales, BDS_Project, EDU_Training, OPS_Backoffice). 6 Team cũ đã lưu trữ, 43 quy trình đã chuyển group (bản trước: Javis/backup-2026-12-28-truoc-10-team). Thêm quy trình qn-chung-gom-tin-so-lieu ghi vào Javis/ban-tin-chung.md, chưa chạy, chưa gắn lịch. Còn thiếu: quy trình BĐS và Đào tạo (trình Sếp duyệt trước khi tạo).

Cập nhật 2026-12-28 15:16: Sếp gộp Nội dung & PR + Video & Social thành Content (slug core-content-pr), còn 18 agent lõi. Tên hiển thị mới: Digital, Content, Designer, Editor, CSKH, IT (slug giữ nguyên). Bản trước khi sửa: Javis/backup-2026-12-28-truoc-gop-content.

Cập nhật 2026-12-28 15:20: khối Sản xuất đổi thành Marketing (Digital, Content, Designer, Editor); khối Khách & Thị trường đổi thành Kinh doanh (Tăng trưởng & Bán hàng, CSKH, Chiến lược & Nghiên cứu); IT chuyển sang khối Vận hành.

Cập nhật 2026-12-28 15:24: MKT_Creative nhập vào MKT_Media (gồm Content trưởng, Designer, Editor, Digital, Pháp lý, Phản biện), còn 9 Team. MKT_Creative đã lưu trữ.

Cập nhật 2026-12-28 15:40: agent IT đổi tên thành Tech (slug giữ core-tech-it); Team MKT_Sales đổi thành MKT_Trade (bản trước: Javis/backup-2026-12-28-truoc-doi-ten-tech-trade).

Cập nhật 2026-12-28 15:45: lập Team KD_Sales (khối Kinh doanh; trưởng Tăng trưởng & Bán hàng; CSKH, Chiến lược & Nghiên cứu, Phản biện); chuyển 4 quy trình ql-revenue và qn-revenue-* từ MKT_Trade sang.

Cập nhật 2026-12-28 15:50: thêm 12 quy trình (BDS_Sales, BDS_Project, EDU_Training), tổng 56; EDU_Training thêm Pháp lý. Chưa chạy thử.

Cập nhật 2026-12-28 15:55: theo xác nhận của Sếp, đã xóa hẳn 13 Team lưu trữ (kèm hội thoại của chúng). Còn đúng 10 Team đang hoạt động.

Cập nhật 2026-12-28 16:04: Sếp đã gỡ đủ 19 gói agent cũ trên Store; kiểm lại còn 18 agent + javis-core, 56 quy trình không đổi, đủ 126 skill đang gắn.
