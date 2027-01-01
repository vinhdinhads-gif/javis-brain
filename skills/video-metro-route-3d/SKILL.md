---
name: video-metro-route-3d
description: "Làm video mô phỏng tuyến metro 3D trên ảnh vệ tinh từ file KML: tàu chạy hai chiều, đoạn ngầm và trên cao, dọc 9:16 hoặc ngang 16:9. Dùng khi có KML hoặc tên tuyến metro."
group: "Video"
---

## Lưu ý khi chạy trong Javis (ưu tiên hơn phần gốc bên dưới)
- Không tự cài thư viện hay công cụ. Cần thêm thì đối chiếu máy và Javis trước, rồi xin Sếp duyệt. faster-whisper đã có ở `C:\DuLieu\90_Cong-Cu\Whisper`.
- Đường dẫn tương đối (`scripts/`, `assets/`, `mau-ma/`) tính từ thư mục skill này. File sinh ra khi làm việc phải ghi ở thư mục dự án riêng trong vault, không ghi vào thư mục skill.
- Bước nào gọi công cụ riêng của app Claude desktop (trình duyệt tích hợp, device_commit_files...) mà phiên này không có thì nói rõ, không giả là đã chạy.
- Ảnh vệ tinh, dữ liệu bản đồ, phông chữ: chưa kiểm chứng quyền dùng thương mại.
- Skill mới đưa vào, chưa chạy thử lần nào trên máy này.
- Tên kênh `Đình Văn Discover` trong mã và hướng dẫn là thương hiệu của tác giả gốc. Không để xuất hiện trong video; hỏi Sếp muốn ghi tên gì.

# Metro Route 3D

## BƯỚC 0 — HỎI ĐỊNH DẠNG TRƯỚC KHI LÀM (bắt buộc)
Hỏi người dùng (AskUserQuestion): **video dọc 9:16 (1080×1920)** hay **video ngang 16:9 (1920×1080)**? Không tự đoán.
- Dọc: `createHud({orientation:'portrait'})` — cột thẻ bên trái, bản đồ nhỏ góc trên phải, chip + thống kê ở dưới.
- Ngang: `createHud({orientation:'landscape'})` — cột thẻ rộng 560 ở bên trái, bản đồ nhỏ góc trên phải, FOC 1500, sy0 .6.
- Cả hai dùng chung `createDraw3D` — truyền `W,H,FOC,sy0` và `cfg` lấy từ kết quả của `createHud`. Trước khi chạy exporter đặt `window.VW=h.W; window.VH=h.H;`.

Render trong khung trình duyệt của app Claude desktop (canvas 2D + WebCodecs VP8 -> WebM). Nền: Esri World_Imagery (tile cùng origin `/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}`).
Sandbox shell KHÔNG tới được server tile -> chỉ render được trong khung trình duyệt. Khung phải ở trạng thái `visible`.

## Quy tắc bắt buộc
1. **Cầu có sẵn**: toàn bộ cầu cạn + trụ hiện đủ từ khung hình đầu. KHÔNG quay animation xây cầu (tuỳ chọn `bridge`/`pierLead`/`noB` chỉ dùng khi người dùng yêu cầu rõ). Chỉ ray đỏ được vẽ dần SAU tàu. Animation = tàu A từ ga đầu tới ga cuối, tàu B ngược lại.
2. **Cầu cạn chỉ MỘT trụ ở giữa** (chữ T: trụ + xà ngang). Không làm 2 trụ.
3. **Cửa hầm**: nhãn "CỬA HẦM" (cyan, glow) + vòng mảnh tại điểm chuyển ngầm -> cao.
4. **Đoạn ngầm tô sáng**: hành lang cyan sáng phủ toàn đoạn ngầm (rộng ~32 px thế giới) + 2 viền sáng; tàu trong hầm ánh cyan, mờ, có glow. Ray ngầm đỏ đậm (#c4231f) nét đứt, vẽ dần sau tàu. Đoạn trên cao: dải cầu xám trắng, ray đỏ (#e8403a).
5. **Tàu 5 toa**, mỗi toa quay theo dây cung -> uốn mượt qua khúc cua. Tuyến mượt: Catmull-Rom hướng tâm -> lấy mẫu 2 px -> trung bình trượt (w=22, 3 lượt).
6. **Bóng cầu vẽ từng đoạn ngắn** (độ dày theo khoảng cách). Vẽ 1 nét dài sẽ ra mảng xám khổng lồ.
7. **Chữ luôn nằm trong khung**: lề 2 bên >= 64 px; nhãn ga kẹp trong lề, ẩn nếu rơi vào vùng tiêu đề/chú giải (y<250) hoặc sát đáy; tiêu đề tự co chữ vừa khung. Chú giải vẽ bằng nét (không dùng ký tự ┄ ━ vì thiếu glyph).
8. **Camera không bao giờ đứng yên**: xoay yaw ±38°, nghiêng 30–34°, cuối kéo lùi toàn cảnh (D 270->430, alpha->40, ahead -70->+130). Không CTA.
9. Header: "● CHỦ ĐỀ" trái, "Đình Văn Discover" phải. Dòng nguồn nhỏ dưới đáy.
10. Trước khi xuất video đầy đủ: dựng 3 ảnh tĩnh (ga đầu, đoạn ngầm gần cửa hầm, đoạn trên cao) cho người dùng duyệt nếu họ chưa xem mô hình.

## Kiểu "tàu dừng từng ga" (scripts/timeline_stops.js)
Bắt đầu ở ga đầu; tới ga kế tàu **dừng lại**, băng rôn ga (số thứ tự, tên Việt–Anh, ngầm/trên cao, 'Ga n/N') **trượt xuống phía trên**, camera đẩy nhẹ vào; hết thời gian dừng băng rôn biến mất và tàu chạy tiếp, lần lượt tới ga cuối rồi kéo lùi. Đặt `window.VT=<tổng giây>` rồi nạp file; exporter dùng `TL.frame(t)` và `N=VT*30`. Video dài (≥2 phút): đặt bitrate 5 Mbps và ghép Blob từ mảng cluster (không nối thành 1 mảng lớn) để khỏi hết bộ nhớ; tốc độ ~40 khung/s (150 s ≈ 2 phút).

## Thẻ giao diện (hud.js) — phong cách video mẫu GeoTransit
- Thẻ sáng trắng mờ, chữ tối, nhấn màu tuyến; **song ngữ Việt (trên) – Anh (dưới, nhỏ hơn)**.
- Gồm: bộ đếm năm lật số + lưu ý, thẻ tuyến (ô số tuyến + trạng thái + tên), bản đồ nhỏ có chấm vị trí 2 tàu, hàng chip Đi ngầm/Trên cao, thẻ thống kê (số ga, chiều dài), huy hiệu ga bám bản đồ, nhãn CỬA HẦM.
- **Quy tắc canh lề: ba thẻ (đếm năm, thẻ tuyến, thống kê) và hàng chip luôn CÙNG BỀ RỘNG (`h.CW`) và thẳng mép trái.** Hai chip chia đều đúng bề rộng đó. Không để thẻ nào dài/ngắn hơn thẻ khác.
- Chữ tự co (`tx()`) để luôn nằm trọn trong thẻ; nhãn ga tự né mọi thẻ và bản đồ nhỏ (danh sách `avoid`), kẹp trong lề 64 px.
- Số liệu mặc định là MẪU (năm 2024, 'đang khai thác', 14 ga, 18,8 km…). Luôn thay bằng dữ liệu người dùng cung cấp qua tham số `createHud({year, statusVN, statusEN, nameVN, nameEN, underStat, elevStat, stations, lengthInt, lengthDec, stationsEN, accent,...})`; thiếu dữ liệu thì ghi '—', không tự bịa.
- **Không ghi 'hướng tuyến/nhà ga có thể thay đổi, chưa xác nhận'.** Ghi: 'Mô phỏng minh họa — không đảm bảo chính xác hướng tuyến, nhà ga.' (mặc định của hud.js). Khi có dữ liệu chính thức thì dùng `noteVN/noteEN` để thay.
- **Video ngang 16:9: camera phải thấy TRỌN đoàn tàu 5 toa, góc cao hơn** — dùng `TL.frameLandscape(t)` (yaw ~-62°, alpha ~40°, D~330) và truyền `cx:h.cx` vào createDraw3D.
- Màu nhấn mặc định đỏ (#d93a2f) — đổi bằng `accent`.

## Thông tin cần xin người dùng cho mỗi video
Định dạng (dọc/ngang) · phạm vi + kịch bản/SRT · KML từng tuyến · số hiệu/tên tuyến (Việt–Anh) · màu tuyến · trạng thái (Việt–Anh) · năm mốc · chiều dài/số ga (+ phân theo trạng thái) · đoạn ngầm/trên cao + cửa hầm · danh sách ga (tên Việt–Anh, mã, lat/lon, trung chuyển) · địa danh · mô hình .glb (vị trí, chiều cao, hướng).

## Quy trình
1. Nhận KML (`<coordinates>` lon,lat,0 ...) + danh sách ga (tên, lat, lon) + chỉ số cửa hầm. Ga/cửa hầm chỉ gần đúng -> nói rõ với người dùng. Mẫu: `scripts/stations_example.json`.
2. Font: nếu người dùng gửi .otf/.ttf (ví dụ BT Danta Bold), subset bằng `pyftsubset` (TÙY CHỌN MẶC ĐỊNH — bỏ `--layout-features=` rỗng và `--no-hinting`, Chrome từ chối "Invalid font data"), xuất woff2 -> base64 -> dán vào khung trình duyệt theo mảnh 400–2400 ký tự, kiểm checksum từng mảnh (`sum=(x)=>[...x].reduce((a,c,j)=>a+c.charCodeAt(0)*(j%7+1),0)%65521`), rồi `new FontFace(name, bytes, {weight:'700'})`, `document.fonts.add`. Truyền tên font vào `createDraw3D(R,{font:name})`. Bộ ký tự cần gồm toàn bộ chuỗi tiếng Việt trên giao diện.
3. Mở khung: nếu "No browser pane is open" -> `navigate` tới `https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/2/1/1` (origin này cho fetch tile cùng-origin). Mọi biến toàn cục mất khi điều hướng.
4. Dán `scripts/route.js` rồi chạy:
   ```js
   const kml = `...nội dung KML...`;
   window.RT = MetroRoute.buildRoute(MetroRoute.parseKML(kml), STATIONS, {reverse:true, portalBetween:[2,.3]});
   ```
   `reverse:true` khi KML chạy từ cuối tuyến về đầu. `RT.len` = chiều dài (px thế giới zoom 16, ~2.35 m/px ở lat 10.8). Tuyến Bến Thành–Suối Tiên: len≈8006, 89 điểm KML.
5. Dán `scripts/metro3d.js` và `scripts/hud.js`: `const h=createHud({orientation:'portrait'}); window.draw3D = createDraw3D(RT,{font:'TênFont',W:h.W,H:h.H,FOC:h.FOC,sy0:h.sy0,...h.cfg}); window.VW=h.W; window.VH=h.H;` rồi thử 1 khung: `const c = await draw3D(200, 7800, {yaw:-38, alpha:32}); img.src=c.toDataURL('image/jpeg',.85)` để xem trước.
6. Dán `scripts/exporter.js` (sửa N, tên file, dòng thời gian trong `frame(t)`). Chạy async, poll `ST` bằng `await new Promise(r=>setTimeout(()=>r(JSON.stringify(ST)),30000))`. Tốc độ quan sát ~43 khung/s (900 khung ≈ 21 s).
7. Kiểm tra: `ST.vis==='visible'`, `ST.dur`≈ thời lượng, số khung đủ. Báo người dùng bấm nút "TẢI VIDEO" ngay (video chỉ nằm trong khung).

## Tuỳ chọn draw3D(sA,pB,o)
- `sA`: đầu tàu A (chạy tới, 0->len). `pB`: đầu tàu B (chạy ngược). 
- `o.yaw` (độ), `o.alpha` (độ, mặc định 34), `o.D` (270), `o.ahead` (-70, tâm nhìn so với đầu tàu A), `o.cs` (ép tâm nhìn tại vị trí cung).
- Tuỳ chọn hiếm: `o.bridge` (cầu chỉ dựng tới vị trí này), `o.pierLead`, `o.noB` (ẩn tàu B). Mặc định KHÔNG dùng.

## Điểm cần nói với người dùng khi giao
- Ga + cửa hầm gần đúng (KML chỉ có đường tuyến). Nhãn có thể bị ẩn khi lọt vùng tiêu đề.
- 30 s cho cả ~18,8 km -> tàu rất nhanh; muốn thong thả thì kéo dài video.
- Ảnh vệ tinh Esri/Maxar chỉ minh hoạ.


## Cập nhật: header, thống kê chạy, cảnh kết bay lên toàn tuyến
- Mặc định KHÔNG vẽ header 'CHỦ ĐỀ / Đình Văn Discover' (bật lại bằng `showHeader:true`). Các thẻ dời lên sát mép trên.
- Thẻ thống kê nhận `o.stats={n,km}` mỗi khung: 'Số ga' nhảy 1→14, 'Chiều dài (km)' chạy theo vị trí tàu (hiển thị `/14`, `/18.8`).
- 18 s cuối (`scripts/camera_end_overview.js`): bay lên cao thấy ga cuối, rồi cao hơn nữa thấy cả tuyến ga đầu → ga cuối (tuyến nằm ngang màn hình, chỉnh `E_D`, `E_A`).
- draw3D tự chọn mức zoom tile theo độ cao camera (z16→z13) nên cảnh toàn tuyến vẫn nhanh; `R.tile(x,y,z)` nhận thêm z; nhãn ga ẩn khi camera quá xa.

## Quy tắc làm việc (bổ sung)
- Chỉ xuất/gửi file skill (ZIP) khi người dùng YÊU CẦU; còn lại chỉ cập nhật nội dung skill, không gửi ZIP.
- Trước khi làm video LUÔN hỏi 1 câu: xuất video luôn, hay xem trước các cảnh (ảnh tĩnh) để duyệt rồi mới xuất.
- Các thẻ thông tin thu nhỏ ~50% (`cardScale` mặc định .5; băng rôn ga `bannerScale` .75), xếp gọn góc trên trái; bản đồ nhỏ góc trên phải. Bản ngang dùng `cx:1000`, `E_D≈7000` cho cảnh toàn tuyến.
