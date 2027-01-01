---
name: video-nguoi-quan-sat
description: "Dựng video dọc 9:16 phân tích bất động sản, đô thị kiểu kênh Người Quan Sát: intro đồ họa, footage thật, bản đồ vệ tinh có ranh dự án, thanh số liệu. Dùng khi gọi NQS hoặc Người Quan Sát."
group: "Video"
---

## Lưu ý khi chạy trong Javis (ưu tiên hơn phần gốc bên dưới)
- Không tự cài thư viện hay công cụ. Cần thêm thì đối chiếu máy và Javis trước, rồi xin Sếp duyệt. faster-whisper đã có ở `C:\DuLieu\90_Cong-Cu\Whisper`.
- Đường dẫn tương đối (`scripts/`, `assets/`, `mau-ma/`) tính từ thư mục skill này. File sinh ra khi làm việc phải ghi ở thư mục dự án riêng trong vault, không ghi vào thư mục skill.
- Bước nào gọi công cụ riêng của app Claude desktop (trình duyệt tích hợp, device_commit_files...) mà phiên này không có thì nói rõ, không giả là đã chạy.
- Ảnh vệ tinh, dữ liệu bản đồ, phông chữ: chưa kiểm chứng quyền dùng thương mại.
- Skill mới đưa vào, chưa chạy thử lần nào trên máy này.
- Đây là skill dựng video, khác agent `Người quan sát` của Javis.
- Phong cách theo kênh của người khác: không chép logo, tên kênh hay watermark của họ.

# Skill Người Quan Sát (`nguoi-quan-sat`)

Bộ quy trình, mã mẫu và quy tắc thực chiến để dựng video dọc `9:16` (`1080×1920` duyệt / `2160×3840` 4K xuất bản, `30 fps`) theo phong cách **Người Quan Sát (NQS)** — kết hợp Motion-Graphics báo chí, footage thực tế (MC/Flycam), và bản đồ vệ tinh phẳng kiểu GEOlayers có ranh giới đo thực tế chính xác đến từng tuyến đường.

---

## 1. Ngôn ngữ thị giác đặc trưng phong cách NQS

1. **Cảnh Intro Motion-Graphics (`mau-ma/canh-1.html`)**:
   - Nền lưới kỹ thuật tối (`#0b0e14`), đường lưới mờ + vignette điện ảnh.
   - Máy bay bay chéo kéo chữ vàng ở phía sau (ví dụ: `"Đô thị sinh thái"`); khi dòng chữ vào đúng chính giữa khung hình thì tự động **tách khỏi máy bay**, rớt xuống xoay ngang ngay hàng (`0°`) trong khi máy bay vẫn tiếp tục bay ra góc trên phải, sau đó 2 dòng tiêu đề phụ phía dưới lần lượt hiện lên (`mau-ma/canh-1-sala-tach-chu.html`).
   - Chuỗi ảnh Polaroid nghiêng có kẹp giấy kim loại nổi (`paperclip`), dùng ảnh phong cảnh/đô thị sạch 16:9 (tuyệt đối không cắt ảnh bị dính chữ/watermark từ video gốc).
   - Kết Intro: hiệu ứng làm mờ chiều sâu (DOF blur) toàn bộ nền + bật chữ tiêu đề lớn sắc nét có đổ bóng.

2. **Cảnh Bản đồ Vệ tinh GEOlayers (`mau-ma/canh-2.html`)**:
   - **Nền vệ tinh sáng rõ**: đặt `g.mat.color.setScalar(0.62)` (sáng hơn bản đồ tối của video đất nền để các lớp màu phân khu nổi bật mà vẫn nhìn rõ mái nhà, kênh đào).
   - **Ranh tổng dự án**: Đa giác phẳng `makeFlatPoly` fill vàng mờ (`#f59e0b`, opacity `0.08`) + viền vàng sáng sắc nét (`#fbbf24`, `linewidth: 3.0`).
   - **Ghim trung tâm**: Ghim giọt nước trắng viền mảnh (`drawNqsPin`) tối giản, đổ bóng đen, chữ trắng viền đen đậm.
   - **3 thanh thông số đánh chữ (Typewriter Stat Bars)**: Nền đỏ gạch (`rgba(168, 28, 28, 0.94)`), bo góc `4px`, đặt góc trên trái, nhãn trắng + số liệu vàng `#ffd166` đánh chữ dần theo đúng nhịp voiceover.
   - **Lớp ranh phường / xã hành chính**: Dùng **hiệu ứng trộn màu `Color` blend** (`GLSL_COLOR_BLEND`: giữ nguyên độ sáng mái nhà/sông ngòi của ảnh vệ tinh, chỉ đổi Hue & Saturation theo màu phường: đỏ `#c82828`, xanh lá `#18b858`, tím `#5e3298`), KHÔNG vẽ viền đa giác cứng, dựng mask trên biên `ground-far.jpg` để ranh sông/đường không bị cắt cạnh.
   - **Lớp phân khu theo giai đoạn (CHUẨN 1:1 — KHÔNG fill đa giác lồi!)**:
     - Dựng **mặt nạ lõm bám sát từng tuyến đường biệt thự có đánh số** từ OSM (`build_color_masks.py`, loại bỏ đường trục chính không đánh số để không có dây nối thừa qua đại lộ), ghép 10 mặt nạ vào 3 ảnh RGBA (`mask_zones_0/1/2.png`).
     - Trộn màu bằng **shader `Color` blend thật (`GLSL_COLOR_BLEND`)**, **trong suốt hoàn toàn ngoài vùng phân khu (`if (maxA < 0.005) discard;`)** để không bao giờ lộ đường cắt chữ nhật trên nền vệ tinh.
     - **Xoay camera `yaw = -26°`** (hoặc đúng góc trục chính của dự án) khi vào phần phân khu để toàn bộ từng giai đoạn dựng thẳng đứng và lọt trọn 100% trong khung dọc `9:16`.
     - Mỗi phân khu gắn ghim giọt nước trắng đặc cỡ nhỏ (`sc = 0.64`) + tên in hoa sắc nét; ghim trung tâm đặt đúng vòng xuyến/trung tâm thoáng để không đè lên nhãn phân khu.
   - **Chốt hồi**: Phủ lớp tối nền (`rgba(10, 14, 22, 0.58)`) + bật số liệu lớn (ví dụ `3.000 CƯ DÂN / GIAI ĐOẠN 1`) với hiệu ứng `easeOutBack`.

3. **Quy tắc Bản đồ Giao thông & Tuyến đường 3D (`canh-4` / `canh-5`)**:
   - **Tuyến đường 1 chiều A→B chuẩn trục OSM/OSRM**: Trích đúng tim đường chính 1 chiều từ A đến B, tuyệt đối không để OSRM vòng U-turn hay lệch sang đường con; dựng dạng **dải băng 3D theo bề rộng thực tế (34–56m)** (`makeProgressiveRibbon`) để phủ kín mặt trục đường thật trên ảnh vệ tinh và vẽ chạy dần 1 chiều.
   - **Mạng lưới trục đường lớn toàn thành phố**: Tải toàn bộ `highway="motorway|trunk|primary"` từ OSM, vẽ lớp nền **màu xanh dương (`#3b82f6`), độ mờ `25%`** bên dưới các tuyến huyết mạch chính.
   - **Ánh sáng & Spotlight vùng khoanh**: Khi bắt đầu vẽ tuyến đường, **giảm độ sáng bản đồ nền khoảng `-1.5 EV`** (`0.64 → 0.24`), đồng thời **chiếu sáng nổi bật vùng khoanh dự án** (UV-map ảnh vệ tinh thật sáng `1.08` vào đúng đa giác dự án bên trong viền vàng).
   - **Nhãn tên tuyến đường cong bám sát trực tiếp TRÊN đường (`makeCurvedRoadLabel`)**:
     - Không đặt nhãn thẳng tách rời bên cạnh đường; luôn dựng lưới dải cong 3D bám sát đúng polyline của tuyến đường để chữ **nằm trực tiếp trên mặt đường và uốn cong theo đúng đường cong của tuyến** (tự đảo chiều nếu tuyến đi từ phải sang trái để chữ luôn đọc thuận chiều).
     - **Quy ước đặt tên gọn**: Đường thường bỏ chữ `"Đường"` (chỉ ghi `NGUYỄN CƠ THẠCH`), giữ danh từ phân cấp cho trục lớn (`ĐẠI LỘ MAI CHÍ THỌ`, `CAO TỐC TP.HCM – LONG THÀNH`, `CẦU BA SON`).
   - **Góc camera 3D nghiêng**: Khi góc top-down không ôm hết tuyến dài (như cao tốc nối vùng), nghiêng camera 3D (`el: 55°–68°`, xoay `yaw` linh hoạt) để thấy trọn từ dự án đến cuối tuyến.

---

## 2. Quy trình 7 bước chuẩn (từ kịch bản/video mẫu đến bản xuất)

### Bước 1: Tách âm thanh & xác định mốc thời gian chính xác
- Nếu dựng bản **Hybrid 1-1** từ video mẫu: tách đúng file `voice.mp3` gốc và `voice_16k.wav` bằng `ffmpeg`, sau đó chạy `faster-whisper` lấy `transcript.json` có timestamp chính xác từng câu.
- **Lưu ý lỗi PyAV**: Không truyền đường dẫn file trực tiếp vào `model.transcribe()` nếu gặp `TypeError: metadata_errors`; đọc `voice_16k.wav` qua `wave` + `numpy` (`int16 -> float32 / 32768.0`) rồi truyền thẳng mảng PCM vào `model.transcribe(pcm, language='vi', vad_filter=True)`.

### Bước 2: Tải nền vệ tinh Esri đa tầng (`ground-wide/far/mid/near.jpg` + `ground.json`)
- Tải 4 tầng `z=11, 13, 15, 17` quanh tâm dự án `(LAT0, LON0)` và lưu biên ENU vào `canh/assets/ground.json`.

### Bước 3: Đo ranh thực tế & đối chiếu vệ tinh (Kế thừa chuẩn `dat-nen-tinh`)
- **Tuyệt đối không ước lượng đa giác bằng tay 4–6 điểm.** Luôn lấy tọa độ thật theo thứ tự ưu tiên:
  1. **OpenStreetMap / Overpass API** (`mau-ma/fetch_osm_vhr.py` + `mau-ma/build_vhr_map_json.py`):
     - Lấy đa giác ranh tổng dự án (`way["name"="..."]` hoặc `relation`).
     - Lấy ranh hành chính phường/xã (`relation["boundary"="administrative"]`), nối các đoạn `outer` bằng `chain_ways(segs, tol=15)`.
     - Lấy toàn bộ đường nội khu (`way["highway"]["name"]`) của từng phân khu để dựng đa giác bao thực tế (`convex_hull` + `expand_poly` + bộ lọc tọa độ `pt_filter` loại điểm nhiễu trùng tên).
  2. **Bản đồ quy hoạch Guland** (`mau-ma/lay_quy_hoach.py` & `mau-ma/tao_kml_tu_quy_hoach.py`):
     - Dùng khi cần soi ranh thửa địa chính (`thuadat` z18) hoặc lớp quy hoạch sử dụng đất (`sdd` z17) ở khu vực OSM chưa có chi tiết đường nội khu.
- **Bước đối chiếu BẮT BUỘC**: Luôn xuất 2 ảnh kiểm chứng vẽ đè ranh lên nền vệ tinh thật (`doi_chieu_final_zones.jpg` và `doi_chieu_final_wards.jpg`) và kiểm tra trực quan bằng mắt trước khi đưa vào `canh-2.html`.

### Bước 4: Căn tâm camera theo tâm hình học thực của dự án
- Luôn tính `master_bbox_center = [(minX+maxX)/2, (minY+maxY)/2]` của đa giác ranh tổng làm tâm `ox, oy` mặc định cho camera — không đặt cứng `(0, 0)` kẻo dự án bị lệch khỏi khung hình dọc `9:16`.
- Khi lia qua từng giai đoạn (GĐ1, GĐ2, GĐ3), đặt `ox, oy` đúng trọng tâm cụm phân khu của giai đoạn đó để mọi nhãn đều nằm gọn trong vùng an toàn.

### Bước 5: Chụp ảnh duyệt `1080×1920` (CHƯA xuất video)
- Chạy HTTP server trên **cổng riêng sạch** (ví dụ `5198`, tránh cổng `5173/5174` dễ đụng dự án khác đang chạy ngầm):
  ```powershell
  python -m http.server 5198 --directory "<thư-mục-dự-án>"
  ```
- Chụp các mốc khung hình trọng yếu qua `mau-ma/chup_khung.mjs`:
  ```powershell
  $env:PORT="5198"; node chup_khung.mjs 2 7.0 "preview_07.png"
  ```
- **Quy tắc bắt buộc**: Trong suốt giai đoạn chỉnh sửa hình ảnh, **chỉ xuất ảnh PNG `1080×1920` để người dùng duyệt — tuyệt đối không tự xuất video MP4** cho đến khi người dùng xác nhận chốt bản dựng.

### Bước 6: Ghép bản Hybrid & xuất video (chỉ sau khi người dùng xác nhận)
- Render từng cảnh `canh-1.html`, `canh-2.html`, ... ở `30 fps` (`1080×1920` cho bản duyệt nhanh hoặc `2160×3840` cho bản 4K).
- Cắt các đoạn footage MC / Flycam gốc theo đúng timestamp từ `transcript.json`, scale/crop đồng bộ khung `9:16` `30 fps`.
- Ghép nối các đoạn bằng `ffmpeg` + mux đúng bản `voice.mp3` gốc (và SFX / nhạc nền ducking nếu yêu cầu).
- Kiểm tra thành phẩm bằng `ffprobe` và trích ít nhất 3 khung ảnh trực tiếp từ file MP4 xuất ra để xác nhận không lỗi đen/lệch tiếng.

---

## 3. Danh mục lỗi đã gặp & cách xử lý triệt để

| # | Lỗi thực tế đã gặp | Nguyên nhân | Cách xử lý triệt để |
|---|---|---|---|
| 1 | `faster-whisper` báo `TypeError: metadata_errors` | Xung đột phiên bản mới của `PyAV` | Đọc `voice_16k.wav` bằng `wave` + `numpy` float32 rồi truyền mảng PCM vào `transcribe()` |
| 2 | Chụp PNG ra hình dự án khác (Phước An – Đồng Nai) | Trùng cổng `5173` / `5174` với server dự án cũ đang chạy nền | Chạy `http.server` trên cổng riêng (`5198`) và luôn truyền `$env:PORT="5198"` |
| 3 | PowerShell báo lỗi `The term '...' is not recognized` khi chạy `python -c` | Ký tự `\|` (regex Overpass) trong chuỗi ngoặc kép bị PowerShell hiểu là pipe | Luôn ghi script ra file `.py` rồi chạy `python -X utf8 script.py` |
| 4 | Overpass API trả về `502 Bad Gateway` hoặc rỗng | Server chính `overpass-api.de` quá tải | Xoay vòng danh sách mirror (`lz4.overpass-api.de`, `z.overpass-api.de`, `overpass-api.de`) kèm retry |
| 5 | Ảnh Polaroid cắt từ video gốc dính chữ vàng / kẹp giấy cũ | Crop trực tiếp từ khung đã burn-in đồ họa | Tạo/tải ảnh phong cảnh sạch `16:9` riêng rồi ghép khung Polaroid + kẹp giấy bằng code |
| 6 | Đa giác phân khu bị kéo dài chồng đè sang phân khu khác (VD: `Hoa Phượng` đè `Hoa Sữa` & `Symphony`) | Có 1 nhánh đường trùng tên nằm tách biệt (VD: `Hoa Phượng 8`) | Dùng bộ lọc tọa độ `pt_filter` loại điểm ngoại lai + tách vùng `Symphony` riêng và kiểm chứng qua `doi_chieu_final_zones.jpg` |
| 7 | OSM thiếu ranh phường cũ do sáp nhập hành chính 2025 (VD: thiếu `Phúc Đồng`) | Dữ liệu OSM đã gộp `Phúc Đồng` vào `Phúc Lợi` | Cắt bán mặt phẳng (`clip_halfplane` Sutherland-Hodgman) trên đa giác OSM dọc đúng trục đường ranh lịch sử (Chu Huy Mân – Sài Đồng) để giữ đủ 3 phường không khe hở |
| 8 | Ghim trung tâm `KĐT VINHOMES RIVERSIDE` đè lên tên phân khu giữa bản đồ (`HOA ANH ĐÀO`) | Ghim để hiển thị tới cuối cảnh | Đặt ghim trung tâm đúng vòng xuyến/vùng thoáng (hoặc `pinFade` trước khi bật phân khu) |
| 9 | Ranh quận/huyện hoặc tuyến đường huyết mạch vẽ ước lượng hoặc bị lem luốc 2 làn/nhánh rẽ | Vẽ tay hoặc dùng raw Overpass `way` dính làn ngược chiều, nút giao, mảnh rời | **Bắt buộc**: (a) Ranh quận hợp nhất các phường OSM bằng `shapely.ops.unary_union`; (b) Đường huyết mạch lấy **1 tim đường đơn liên tục qua OSRM** (`build_osrm_roads.py`, bắt điểm đầu/cuối đúng node `trunk/motorway` trên OSM để không vòng vào đường nhánh), nét mảnh `2.4–3.4px` vẽ chạy dần (`progressive draw-in`), luôn kiểm chứng trên `doi_chieu_osrm_roads.jpg` trước khi dựng cảnh |

---

## 4. Cấu trúc bộ mã mẫu đi kèm (`mau-ma/`)

- **Lõi render & chụp ảnh**: `engine.js`, `common.js`, `dat-nen-3d.js`, `ui.css`, `chup_khung.mjs` (hỗ trợ cả cảnh 1 canvas 2D và 2 canvas 3D+Overlay), `render_full.mjs` (render tự động 9 cảnh + ghép footage gốc Hybrid 1:1).
- **Trọn bộ 9 cảnh mẫu NQS**:
  - `canh-1.html`: Intro NQS (nền lưới tối, máy bay kéo chữ vàng, 3 Polaroid kẹp giấy, DOF blur tiêu đề).
  - `canh-2.html`: Bản đồ vệ tinh **Color-blend 1:1** (ranh tổng vàng gold, ghim giọt nước trắng đặc, 3 thanh đỏ đánh chữ, 3 phường Color-blend, xoay `-26°` ôm trọn 10 phân khu mặt nạ lõm bám đường biệt thự, chốt hồi tối nền).
  - `canh-3.html`: Biểu đồ lịch sử giá bán `batdongsan.com.vn` (vẽ dần 3 đường, zoom đỉnh `303,3 tr/m²`, banner chốt giá).
  - `canh-4.html` & `canh-7.html`: Bài báo (`Đầu tư ONLINE`, `VnExpress`) quét bút highlight vàng.
  - `canh-5.html`: Bản đồ quận/huyện (hợp nhất phường OSM bằng `shapely`) + tuyến huyết mạch **tim đường đơn OSRM vẽ chạy dần** + ghim cầu lớn.
  - `canh-6.html`: So sánh mật độ cây xanh 2 thẻ ảnh trượt mượt.
  - `canh-8.html`: Collage Polaroid hệ thống tiện ích đồng bộ.
  - `canh-9.html`: Thẻ an ninh khép kín 3 lớp `24/24`.
- **Bộ script đo ranh, trích đường & trộn SFX thực tế**:
  - `fetch_osm_vhr.py` & `build_vhr_map_json.py`: Truy xuất Overpass đa mirror + tách phường + dựng ranh tổng dự án.
  - `build_color_masks.py`: Dựng mặt nạ lõm bám đường biệt thự đánh số + ảnh đối chiếu Color-blend.
  - `fetch_exact_p2.py`, `build_osrm_roads.py` & `fetch_city_arterials.py`: Hợp nhất ranh quận bằng `shapely.ops.unary_union`, trích tim đường 1 chiều sạch + tải mạng lưới trục đường lớn toàn thành phố (`motorway/trunk/primary`, xanh dương `25%`).
  - `canh-1-sala-tach-chu.html` & `canh-4-giao-thong-3d-chu-cong.html`: Mẫu mới nhất cho Intro máy bay tách chữ rớt ngang và bản đồ giao thông 3D (dải đường phủ kín mặt đường, map `-1.5 EV`, spotlight vùng khoanh dự án, chữ tên đường uốn cong bám trực tiếp trên tuyến đường).
  - `mix_sfx_full.py`: Script trộn giọng đọc + hệ thống SFX đồng bộ theo mốc thời gian bằng `ffmpeg`.
  - `lay_quy_hoach.py` & `tao_kml_tu_quy_hoach.py`: Soi lớp quy hoạch Guland & xuất KML đối chiếu vệ tinh kế thừa từ `dat-nen-tinh`.
