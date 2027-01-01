---
name: video-gan-mo-hinh-3d-len-ban-do
description: "Gắn mô hình GLB của toà nhà lên bản đồ vệ tinh đúng đường khoanh KML, dựng camera 3D và xuất video dọc 9:16. Dùng khi có file GLB và KML vị trí."
group: "Video"
---

## Lưu ý khi chạy trong Javis (ưu tiên hơn phần gốc bên dưới)
- Không tự cài thư viện hay công cụ. Cần thêm thì đối chiếu máy và Javis trước, rồi xin Sếp duyệt. faster-whisper đã có ở `C:\DuLieu\90_Cong-Cu\Whisper`.
- Đường dẫn tương đối (`scripts/`, `assets/`, `mau-ma/`) tính từ thư mục skill này. File sinh ra khi làm việc phải ghi ở thư mục dự án riêng trong vault, không ghi vào thư mục skill.
- Bước nào gọi công cụ riêng của app Claude desktop (trình duyệt tích hợp, device_commit_files...) mà phiên này không có thì nói rõ, không giả là đã chạy.
- Ảnh vệ tinh, dữ liệu bản đồ, phông chữ: chưa kiểm chứng quyền dùng thương mại.
- Skill mới đưa vào, chưa chạy thử lần nào trên máy này.

# Gắn mô hình 3D (GLB) lên bản đồ vệ tinh

Tệp đi kèm: `scripts/` (decode.mjs, tex.mjs, render_w.py, common.py, video4.py, fetch_mosaic.js) và `vi-du-bcons/` (GLB + KML mẫu).

## 1. Nhận dữ liệu và xác nhận
1. Cần 2 tệp: GLB tòa nhà và KML vị trí (hình chữ nhật khu đất/đường khoanh). Thiếu thì hỏi, không bịa.
2. Hỏi người dùng: chiều cao thật, hướng mặt tiền (đang giả định mặt tiền quay Nam). Chưa có thì ghi rõ trên màn hình 'LÀ GIẢ ĐỊNH'.
3. Render vài ảnh tĩnh để duyệt trước; chỉ xuất video sau khi người dùng nói OK.

## 2. Giải nén GLB (thường nén meshopt + KTX2)
- `npm i @gltf-transform/core @gltf-transform/extensions meshoptimizer three` (three chỉ để lấy basis_transcoder).
- `node scripts/decode.mjs <tệp.glb>` -> pos.f32, uv.f32, nor.f32, idx.u32, tex0/1.ktx2.
- `node scripts/tex.mjs` -> tex0/1.rgba + .json; đổi sang PNG (numpy reshape theo w,h) thành tex0.png/tex1.png. Texture màu gốc thường là tex1; kiểm tra bằng cách xem ảnh.

## 3. Đặt vị trí (georef)
- Tâm KML là gốc mét cục bộ (Web Mercator, mpp = 156543.03·cos(lat)/2^z, z19). Hàm `enu(lon,lat)` trong render_w.py.
- Trục dài tòa nhà song song cạnh dài hình chữ nhật KML (góc th), mặt tiền vuông góc, đúng chiều tay phải, không lật gương.
- Tỉ lệ cố định theo KML: bề ngang mô hình = cạnh dài - 1 m (chừa lề); chiều cao tính theo cùng tỉ lệ. Kiểm tra tòa nhà nằm TRỌN trong đường khoanh, nếu không thì chỉnh tỉ lệ.
- Tòa nhà luôn ở tâm khung hình; camera chỉ xoay quanh và zoom.

## 4. Nền bản đồ
- Ảnh vệ tinh Esri World_Imagery: shell thường không tải được, dùng `scripts/fetch_mosaic.js` trong trình duyệt của app (ghép tile, tải về, rồi device_stage_files; file tải có tên GUID .tmp, tìm theo dung lượng).
- Nhiều lớp độ phân giải để zoom xa không lộ viền: z19 quanh dự án (làm tối nhẹ ngoài đường khoanh, giữ sáng trong), z16, z15, z13 (và z10, z7 nếu bay từ rất cao); lớp lớn mờ dần ở mép; vùng biển lấy từ lớp thấp (tile biển z10 màu tối).
- Đường khoanh khu đất vẽ viền vàng; tòa nhà đổ bóng.

## 5. Camera và xuất
- Keyframe (t, az, el, log dist) nội suy PCHIP; chậm-nhanh-chậm, không bao giờ đứng yên; mặt phẳng near/far theo khoảng cách. Orbit ví dụ: video4.py.
- Kết xuất ngoại tuyến moderngl (EGL, MSAA 4x) -> JPEG -> ffmpeg libx264 CRF 20 yuv420p, 1080x1920, chạy 2 tiến trình song song cho nhanh.
- Âm thanh làm cuối cùng; chưa có thì nói video chưa có tiếng.

## 6. Báo cáo cuối
Nêu giả định (chiều cao, hướng mặt tiền), nguồn ảnh (Esri, Maxar), phần chưa làm.
