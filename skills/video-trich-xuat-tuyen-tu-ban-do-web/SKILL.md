---
name: video-trich-xuat-tuyen-tu-ban-do-web
description: "Lấy tọa độ tuyến metro, đường sắt, vành đai hoặc đường bất kỳ từ ảnh hoặc bản đồ web, nối liền mạch kèm ga, xuất GeoJSON, KML, PNG. Dùng trước khi làm video bản đồ."
group: "Video"
---

## Lưu ý khi chạy trong Javis (ưu tiên hơn phần gốc bên dưới)
- Không tự cài thư viện hay công cụ. Cần thêm thì đối chiếu máy và Javis trước, rồi xin Sếp duyệt. faster-whisper đã có ở `C:\DuLieu\90_Cong-Cu\Whisper`.
- Đường dẫn tương đối (`scripts/`, `assets/`, `mau-ma/`) tính từ thư mục skill này. File sinh ra khi làm việc phải ghi ở thư mục dự án riêng trong vault, không ghi vào thư mục skill.
- Bước nào gọi công cụ riêng của app Claude desktop (trình duyệt tích hợp, device_commit_files...) mà phiên này không có thì nói rõ, không giả là đã chạy.
- Ảnh vệ tinh, dữ liệu bản đồ, phông chữ: chưa kiểm chứng quyền dùng thương mại.
- Skill mới đưa vào, chưa chạy thử lần nào trên máy này.
- Dữ liệu lấy từ web bản đồ của bên thứ ba: ghi nguồn và nhắc Sếp kiểm tra điều khoản trước khi dùng công khai.

# Trích xuất tuyến đường từ bản đồ web (từ ảnh hoặc từ trang)

Dùng khi người dùng cần tuyến đường (metro, đường sắt, vành đai, cao tốc) mà chỉ có một bức ảnh hoặc tên tuyến. Mục tiêu: có đường tuyến liền mạch, đúng tọa độ, kèm ga, lưu ra file dùng được cho video bản đồ (skill metro-route-3d, map-location-video).

Luôn trả lời tiếng Việt. Không bịa dữ liệu: nêu rõ nguồn, và nói rõ dữ liệu quy hoạch không phải số liệu chính thức.

## 0. Chọn nguồn (theo thứ tự ưu tiên)
1. Trang web có lớp vector (Mapbox GL): đọc trực tiếp hình học bằng querySourceFeatures. Chính xác nhất.
2. File KML/KMZ/GeoJSON người dùng gửi.
3. Google My Maps: thử /maps/d/kml?mid=...&forcekml=1. Nếu 403 thì chủ bản đồ đã khóa tải. Chỉ đọc được bbox/tâm ô ga trong window._pageData (không có hình dạng tuyến). Khi đó chỉ so ga được, không so đường được.
4. Chỉ có ảnh: dùng ảnh để NHẬN DIỆN tuyến (tên, vùng, hình dạng), tìm lớp tương ứng trên trang web ở mục 1, rồi lấy tọa độ từ lớp đó. Không dò đường từ ảnh nếu có lớp vector. Dò ảnh chỉ là cách cuối, phải nói rõ là ước lượng.

Hỏi người dùng thư mục lưu nếu chưa biết. Lưu bằng device_commit_files (stagedPath trong /mnt/user-data/outputs/, devicePath trên máy). Hỏi lại trước khi sang khu vực khác nếu người dùng đã dặn.

## 1. Mở trang và lấy đối tượng bản đồ
- Dùng trình duyệt tích hợp. Trang Mapbox GL: tìm window.__m. Nếu không có, bọc các hàm của mapboxgl.Map.prototype (_render, getCenter, jumpTo...) để gán window.__m = this, rồi dispatch sự kiện resize.
- Xem nguồn và lớp: map.getStyle().sources và layers (lọc theo source tileset). Ví dụ Biggee (biggee.vn/dinh-gia-nha-dat): tileset-metro (source-layer NHA_GA_METRO_ALL-6m3y2k, thuộc tính group, m_type, name; maxzoom 13), tileset-caotoc (a8abfbbd01f14e881560; đường sắt cao tốc và TP.HCM–Cần Thơ, group duong-sat-tphcm-can-tho, duong-sat-toc-do-cao-bac-nam; maxzoom 12), tileset-vanhdai (VANH_DAI_ALL-a5xb9j; tên như Vành Đai 3 Hà Nội, Vành Đai 3 HCMC; maxzoom 10).
- Liệt kê tên/group có trong vùng bằng cách jumpTo vài điểm rồi đếm thuộc tính của querySourceFeatures. Xác định đúng tuyến cần lấy.

## 2. Quét toàn tuyến
- Chỉ querySourceFeatures cho ô đã tải. jumpTo từng điểm, đợi sự kiện idle (timeout 3-4 s) rồi mới query.
- Dùng ĐÚNG một mức zoom cho cả lượt quét (metro 13.2, đường sắt 12.2, vành đai 10.5). Trộn zoom khác nhau cho đường song song bị tổng quát hóa khác nhau và làm đường sai.
- Đi dọc tuyến (nội suy điểm từ đầu đến cuối, bước nhỏ hơn bề rộng khung nhìn) hoặc lưới. Khử trùng theo khóa đoạn. Sau đó đi theo các đầu mút nằm ngoài vùng đã quét (frontier) cho đến khi hết.
- Script async chạy nền (javascript_tool có timeout ~45 s): khởi chạy rồi hỏi trạng thái window.__st. Chờ bằng sleep trong Bash (tối đa ~120 s mỗi lần).
- Không return object chứa DOM; chỉ JSON.stringify dữ liệu thuần.

## 3. Dựng thành một đường liền
- Dữ liệu bị cắt theo ô nên rời rạc và chồng lấp. Dựng đồ thị: cạnh là đoạn liên tiếp, thêm cạnh gần nhau (bán kính 9 m cho metro, 100-120 m cho ô thưa), trọng số d*3+3. Nối các thành phần rời bằng cặp điểm gần nhất. Đường chính = đường kính đồ thị (hai lượt DFS/Dijkstra). Khi tuyến chạy đơn từ đầu đến cuối, Dijkstra từ đầu mút cũng được.
- Vành đai (vòng): gộp đỉnh trùng, sắp theo góc quanh tâm thử nhiều tâm, chọn tâm cho chu vi nhỏ nhất, sửa bằng 2-opt và or-opt (TSP đóng), rồi cắt ở cạnh dài nhất. Vòng kín thì nối lại điểm đầu. Vòng hở thì giữ hở, không tự nối.
- Giản lược Douglas-Peucker: 3 m metro, 5 m đường sắt, 10 m cho vùng rộng. Đoạn thẳng dài hàng km là dữ liệu gốc chấm thưa, không phải lỗi.
- Liệt kê mọi cầu nối đã tự thêm (mét). Khoảng hở lớn bất thường (vài km) nghĩa là còn ô chưa quét: quét lại quanh chỗ đó cùng zoom, dựng lại từ đầu.
- Ga: lấy điểm Point cùng group, tên trong thuộc tính name. Nếu tên chỉ là mã (S1, S2) thì ghi 'Tuyến X - S1', không bịa tên.

## 4. Chuyển dữ liệu từ trình duyệt sang shell
Shell không thấy trình duyệt. Mã hóa trong trang rồi gõ lại bằng heredoc.
- Bảng ký tự AL='0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_'. Giá trị round(tọa độ*1e5), lấy hiệu với điểm trước (delta), zigzag, chia khối 5 bit, bit tiếp 32.
- In kèm số điểm và checksum = tổng(round(lon*1e5)+round(lat*1e5)). Trong shell giải mã rồi đối chiếu cả hai. Sai thì gõ lại. Không bỏ qua bước kiểm tra này.

## 5. Kiểm tra trước khi giao
- Vẽ PNG matplotlib (nền tối, đường + ga + nhãn) và đọc lại bằng Read để xem tuyến liền, không có đường cắt ngang, không đảo ngược.
- Khoảng cách ga đến tuyến: dùng khoảng cách điểm-đến-ĐOẠN (không phải điểm-đến-đỉnh, sẽ báo xa giả). Báo trung vị và lớn nhất.
- So hai bộ dữ liệu: lấy mẫu 50 m trên đường A, tính phần trăm điểm nằm trong 150 m và 300 m của đường B (hai chiều), và so vị trí ga. Nhớ nêu khác biệt về nguồn (bản fan-made khác bản quy hoạch).
- Có thể phủ canvas lên trang bản đồ để so bằng mắt (cần chiếu Mercator đúng, container đúng), nhưng chỉ là kiểm tra thô, không thay cho số đo.

## 6. Xuất file
Tạo trong thư mục con riêng, tên không dấu:
- <ten>.geojson (LineString tuyến, Point ga, thuộc tính name, group, length_km, closed)
- <ten>.kml (màu theo tuyến, ga là Placemark)
- tong-quan-<ten>.png
- tung-tuyen/ một KML mỗi tuyến

## 7. Báo cáo cuối (ngắn)
Nói: nguồn, số tuyến/số ga, độ dài, các cầu nối còn lại (lớn nhất bao nhiêu mét), điểm chưa chắc (đoạn thiếu, vòng hở, ga chỉ có mã, dữ liệu quy hoạch chưa đối chiếu nguồn chính thức), đường dẫn thư mục đã lưu. Hỏi việc tiếp theo bằng một câu.
