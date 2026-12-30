---
type: reference
status: active
created: 2026-12-28
updated: 2026-12-28
tags: [javis, team, snapshot, trưởng-phó, backup]
---

# Snapshot: Cấu trúc Trưởng/Phó 6 Teams (28/12/2026 09:10)

**Mục đích:** Lưu lại cấu trúc hiện tại. Nếu có thay đổi sau này, Sếp báo em để cập nhật.

**Ngày tạo:** 2026-12-28 09:10 Asia/Ho_Chi_Minh  
**Người tạo:** Javis Linh (em)  
**Trạng thái:** Active (sử dụng)

## 6 Teams

### 1. Team Digital

| Trường | Giá trị |
|---|---|
| Tên | Digital |
| Mã | `tm_42cb5ff917fcdd6c` |
| Số người | 18 |
| **Trưởng nhóm (Team Lead)** | Chiến lược gia chiến dịch PPC |
| **Phó nhóm (Vice Lead)** | Kiểm toán quảng cáo trả phí |
| Đầu ra | Kênh quảng cáo đang chạy, báo cáo tuần, kiểm toán tài khoản, kế hoạch SEO, AEO, ASO |

### 2. Team Creative

| Trường | Giá trị |
|---|---|
| Tên | Creative |
| Mã | `tm_a177e66b0eb89a1c` |
| Số người | 16 |
| **Trưởng nhóm (Team Lead)** | Người sáng tạo nội dung |
| **Phó nhóm (Vice Lead)** | Biên tập viên |
| Đầu ra | Nội dung mọi định dạng, đã biên tập và kiểm chứng |

### 3. Team Revenue

| Trường | Giá trị |
|---|---|
| Tên | Revenue |
| Mã | `tm_9f138e60fa6b2acd` |
| Số người | 27 |
| **Trưởng nhóm (Team Lead)** | Chiến lược gia quản lý khách hàng |
| **Phó nhóm (Vice Lead)** | Chiến lược gia deal |
| Đầu ra | Offer, trang bán, chuỗi email, đề xuất bán hàng, dự báo pipeline, chăm khách |

### 4. Team Product

| Trường | Giá trị |
|---|---|
| Tên | Product |
| Mã | `tm_90be4519faf1759a` |
| Số người | 22 |
| **Trưởng nhóm (Team Lead)** | Quản lý sản phẩm |
| **Phó nhóm (Vice Lead)** | Kiến trúc sư UX |
| Đầu ra | Web, app, giao diện qua duyệt, tính năng chạy được và review |

### 5. Team Insight

| Trường | Giá trị |
|---|---|
| Tên | Insight |
| Mã | `tm_ce078944d1f2fb7a` |
| Số người | 19 |
| **Trưởng nhóm (Team Lead)** | Người tổng hợp nghiên cứu |
| **Phó nhóm (Vice Lead)** | Trợ lý gom dữ liệu |
| Đầu ra | Nghiên cứu, bản tư vấn có bằng chứng, báo cáo đã chấm |

### 6. Team Ops

| Trường | Giá trị |
|---|---|
| Tên | Ops |
| Mã | `tm_5058f80783249c46` |
| Số người | 27 |
| **Trưởng nhóm (Team Lead)** | Quản lý vận hành |
| **Phó nhóm (Vice Lead)** | Chuyên gia tối ưu quy trình |
| Đầu ra | Kế hoạch dự án, quy trình, sổ sách, dòng tiền, hợp đồng, tuyển dụng, đào tạo |

## Tổng hợp

**Tổng Trưởng: 6 người**
1. Chiến lược gia chiến dịch PPC (Digital)
2. Người sáng tạo nội dung (Creative)
3. Chiến lược gia quản lý khách hàng (Revenue)
4. Quản lý sản phẩm (Product)
5. Người tổng hợp nghiên cứu (Insight)
6. Quản lý vận hành (Ops)

**Tổng Phó: 6 người**
1. Kiểm toán quảng cáo trả phí (Digital)
2. Biên tập viên (Creative)
3. Chiến lược gia deal (Revenue)
4. Kiến trúc sư UX (Product)
5. Trợ lý gom dữ liệu (Insight)
6. Chuyên gia tối ưu quy trình (Ops)

**Total: 12 người (Trưởng/Phó) + 128 agent khác = 140 người**

## Cách triển khai trong Javis

Dùng `javis_team op=set_leader` để gắn Trưởng (nếu chưa set). Phó chỉ cần là member của team (do Trưởng biết).

## Lưu ý

- File này là **snapshot** - nếu Sếp muốn thay đổi Trưởng/Phó, cập nhật file này + so-do-phong-ban.md + team-lead-structure.md
- Không xoá file này, dùng làm backup nếu cần phục hồi
- Nếu sau này có quy trình nào cần thay đổi Trưởng/Phó, Sếp báo em để cập nhật

