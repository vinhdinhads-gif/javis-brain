---
type: reference
status: active
created: 2026-12-27
updated: 2026-12-28
tags: [javis, cong-ty, quy-trinh, phong]
---

# Bản đồ quy trình phòng

Tầng trên cùng của hệ quy trình công ty: mỗi phòng (Team) một quy trình lớn, cộng một quy trình của Ban Điều hành. Danh sách chi tiết các quy trình team (tách ra từ các mục của quy trình phòng) xem ở `Javis/quy-trinh-team.md`. Sơ đồ người ở `Javis/so-do-phong-ban.md`.

Cả 7 quy trình phòng tạo ngày 27/12/2026 và đã bật `status: active` ngày 28/12/2026 để Sếp xem trực tiếp, sửa hoặc xoá trên trang **Cộng sự -> Quy trình**.

## Cách một quy trình phòng chạy

- Bước đầu nhận đầu vào và mở một **hồ sơ** (hồ sơ kênh, hồ sơ nội dung...). Mỗi bước sau giữ nguyên hồ sơ và thêm đúng một mục của mình, nên cuối quy trình là một tài liệu đầy đủ.
- Có 1 bước kiểm chứng ở chỗ ra sản phẩm quan trọng nhất. Kiểm không đạt thì làm lại 1 lần, vẫn hỏng thì quy trình dừng.
- Bước cuối luôn có 5 dòng tóm tắt cho Sếp: cần duyệt gì trước khi tiêu tiền, gửi khách hay đăng bài.

## Quy trình phòng

Ngày 29/12/2026 Sếp duyệt tách: MKT_Content làm nội dung, MKT_Media làm video và thiết kế.

| Phòng / Nhóm | File | Trưởng | Đầu ra | Kiểm chứng |
|---|---|---|---|---|
| Digital: vận hành kênh | `ql-digital-van-hanh-kenh` | Chiến lược gia chiến dịch PPC | Hồ sơ kênh | Kiểm chứng độc lập (quảng cáo) |
| MKT_Content: nội dung | `ql-mkt-content` | Content | Hồ sơ nội dung | Phản biện |
| MKT_Media: video và thiết kế | `ql-creative-san-xuat-noi-dung` | Content | Hồ sơ sản xuất | Phản biện |
| Revenue: tìm khách đến gia hạn | `ql-revenue-vong-doi-khach` | Chiến lược gia quản lý khách hàng | Hồ sơ doanh thu | Kiểm chứng độc lập (bán hàng) |
| Product: web và app | `ql-product-web-app` | Quản lý sản phẩm | Hồ sơ sản phẩm | Người duyệt chốt giao diện |
| Insight: nghiên cứu và đo lường | `ql-insight-nghien-cuu-do-luong` | Người tổng hợp nghiên cứu | Hồ sơ nghiên cứu và tóm tắt 1 trang | Người chấm chất lượng |
| Ops: vận hành dự án | `ql-ops-van-hanh-du-an` | Quản lý vận hành | Hồ sơ dự án | Người phản biện |
| Ban Điều hành: điều hành định kỳ | `ql-dieu-hanh-dinh-ky` | Chánh văn phòng | Bản quyết định và việc giao về Team | (Sếp duyệt) |

## Các phòng bàn giao cho nhau

```
Revenue (ký khách) ──> Ops (hồ sơ dự án, hợp đồng, ngân sách)
        │
        ├──> Insight (nghiên cứu trước chiến lược)
        │         │
        │         v
        ├──> Digital (hồ sơ kênh) ──yêu cầu mẫu QC──> Creative (hồ sơ nội dung)
        │         │                                        │
        │         └──────── trang đích, pixel ──> Product <┘
        │
        └──< Account giữ khách, gia hạn <── báo cáo tháng (Digital + Data)

6 Team ──báo cáo──> Ban Điều hành ──việc giao──> 6 Team
```

## Liên kết

- Quy trình team chi tiết (24 mới + 12 cũ, kèm agent phụ trách): `Javis/quy-trinh-team.md`
- Sơ đồ phòng ban: `Javis/so-do-phong-ban.md`

## Giới hạn đã biết

- Quy trình chạy lần lượt từng bước, mỗi bước chỉ thấy kết quả bước liền trước. Vì vậy mỗi bước phải giữ nguyên hồ sơ cũ khi thêm mục mới.
- Engine có sẵn phần chạy song song, chờ người duyệt và gọi quy trình con (`server/workflow_graph.py`), nhưng chưa xác minh được là file quy trình dùng được phần đó. Quy trình phòng chưa tự gọi quy trình team; mỗi quy trình chạy riêng.
- Giao diện tab **Cộng sự -> Quy trình** (`dashboard/workspace.js`) hiện chỉ liệt kê quy trình có `status: active`. Quy trình `status: 'off'` tạm ẩn trên danh sách đó cho tới khi Sếp bật.
- 12 quy trình cũ thuộc gói cài (`javis.ads-analytics` và các gói khác). Đã thêm dòng `group` vào file, nên khi gói ra bản mới, bản của Sếp được giữ và không tự cập nhật.
- Số liệu quảng cáo thật cần Meta Ads và TikTok Ads đã đăng nhập.
