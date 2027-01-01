---
name: video-toa-nha-moc-len-3d
description: "Dựng video dọc 9:16 toà nhà mọc từ mặt bằng lên trên ảnh vệ tinh, hiệu ứng pixel-dissolve, camera xoay quanh, từ mô hình GLB và đa giác đất KML (HyperFrames + Three.js). Dùng khi Sếp muốn video toà nhà mọc lên 3D cho dự án bất động sản."
group: "Video"
---

# Toà nhà mọc lên 3D

Mẫu gốc: `C:\DuLieu\90_Cong-Cu\Video-Skills\giai-nen\c\11-building-rise-9x16`

1. Xin mô hình toà nhà (GLB) và ranh đất (KML). Thiếu thì nói rõ, không lấy của dự án mẫu.
2. Sao chép mẫu sang thư mục dự án mới, không sửa bản gốc.
3. Đọc `PROMPT.md` trong mẫu để giữ đúng diễn biến 10 giây, 1080x1920, 30 fps. Thay GLB, ranh đất và ảnh nền trong `assets` và `index.html`.
4. `npm run check`, chụp khung cho Sếp duyệt, rồi `npm run render`. Không chạy `publish`.
5. Ghi nguồn ảnh vệ tinh Esri. Hình dựng là phối cảnh minh hoạ, ghi chú như vậy khi quảng cáo.
