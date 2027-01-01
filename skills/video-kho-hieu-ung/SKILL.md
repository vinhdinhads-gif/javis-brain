---
name: video-kho-hieu-ung
description: "Kho 15 hiệu ứng video bất động sản trên bản đồ (HyperFrames): radar, vòng bán kính, đường nối, callout, ghim vị trí, dòng giao thông, tô và dựng khối phân khu, đặt mô hình lên bản đồ, deep glow, toà mọc 3D, blueprint, kính mờ, HUD scanner, số đếm odometer. Dùng khi Sếp muốn làm hiệu ứng vị trí, tiện ích, liên kết vùng cho dự án."
group: "Video"
---

# Kho hiệu ứng video

Gốc: `C:\DuLieu\90_Cong-Cu\Video-Skills\giai-nen\b\KHO HIEU UNG`

| Thư mục | Hiệu ứng |
|---|---|
| 01-radar-pulse | Sóng radar từ vị trí |
| 02-radius-ring | Vòng bán kính |
| 03-trim-paths | Đường vẽ dần |
| 04-callout-tracking | Chú thích bám điểm |
| 05-pin-drop | Thả ghim |
| 06-traffic-flow | Dòng giao thông |
| 07-zone-highlight | Tô sáng khu đất |
| 08-zone-extrude | Dựng khối phân khu |
| 09-model-on-map | Đặt mô hình 3D lên bản đồ |
| 10-deep-glow | Phát sáng |
| 11-building-rise | Toà mọc 3D (xem skill video-toa-nha-moc-len-3d) |
| 12-blueprint-wipe | Quét bản vẽ |
| 13-glass-ui | Bảng kính mờ |
| 14-hud-scanner | Quét HUD |
| 15-odometer | Số đếm 3D theo tầng |

## Cách dùng
1. Hỏi dự án, vị trí (KML hoặc toạ độ), mô hình GLB nếu cần, khung hình, chữ và số liệu.
2. Sao chép thư mục hiệu ứng sang thư mục dự án mới, không sửa bản gốc.
3. Thay dữ liệu trong `index.html` hoặc `index-9x16.html` và `assets`. Không giữ số liệu, tên của dự án mẫu.
4. Làm theo skill video-hyperframes-cli: `npm run check`, xem khung hình, Sếp duyệt rồi mới `npm run render`.

## Lưu ý
- Không chạy `npm run publish` (đưa bài lên mạng) nếu Sếp chưa yêu cầu rõ.
- Lần chạy đầu `npx` tải hyperframes 0.9.88, trang còn tải GSAP, Three.js từ CDN.
- Bộ tải về không có `kho.py`, `INDEX.md`, `effects/` mà `README-KHO.md` nhắc tới (nằm trên máy tác giả). Không gọi các lệnh đó.
- Nền bản đồ vệ tinh Esri: ghi nguồn và kiểm tra điều kiện sử dụng trước khi chạy quảng cáo.
