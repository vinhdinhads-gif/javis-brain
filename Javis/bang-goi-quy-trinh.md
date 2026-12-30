# Bảng gọi quy trình

Tra bảng này trước khi chạy quy trình. Cập nhật 2026-12-28.

## Luật chọn
1. Việc cụ thể dùng quy trình nhỏ. Quy trình lớn (slug `ql-`) chỉ dùng khi mở mới hoặc cần đi trọn vòng.
2. Câu hỏi nhanh không chạy quy trình: trả lời thẳng hoặc hỏi một agent.
3. Thiếu đầu vào thì hỏi trước khi chạy.

## BOD_DieuHanh

| Dùng khi | Quy trình | Slug |
|---|---|---|
| Đầu tuần cần chốt việc cho các Team | Giao ban thứ Hai | `qn-dieu-hanh-giao-ban-thu-hai` |
| Sắp gửi báo giá hoặc cam kết lớn | Duyệt giá và cam kết với khách lớn | `qn-dieu-hanh-duyet-gia` |
| Cần cập nhật tin và số liệu mới | Gom tin và số liệu chung | `qn-chung-gom-tin-so-lieu` |
| Rà soát định kỳ, chốt ưu tiên công ty | Quy trình lớn Ban Điều hành: điều hành định kỳ | `ql-dieu-hanh-dinh-ky` |

## KD_Sales

| Dùng khi | Quy trình | Slug |
|---|---|---|
| Có danh sách khách, chưa biết gọi ai trước | Chấm điểm và chia khách tiềm năng | `qn-revenue-cham-diem-khach` |
| Vừa tư vấn xong, cần gửi đề xuất | Viết đề xuất cho một khách | `qn-revenue-de-xuat-khach` |
| Khách đang phục vụ sắp đến hạn | Gia hạn và bán thêm hằng quý | `qn-revenue-gia-han-ban-them` |
| Mở dịch vụ mới, thị trường mới, khách rất lớn | Quy trình lớn Revenue: từ tìm khách đến gia hạn | `ql-revenue-vong-doi-khach` |

## MKT_Trade

| Dùng khi | Quy trình | Slug |
|---|---|---|
| Có lead nhưng ít ra đơn | Chẩn đoán phễu đang rò | `chan-doan-pheu` |
| Cần bài bán hàng cho một sản phẩm | Dựng trang bán hàng | `dung-trang-ban-hang` |
| Có tài liệu miễn phí, cần email nuôi khách | Chuỗi email sau tài liệu miễn phí | `chuoi-email-sau-lead-magnet` |
| Muốn biến kỹ năng thành sản phẩm để bán | Từ kỹ năng ra sản phẩm số | `y-tuong-thanh-san-pham-so` |
| Khách vừa mua | Chăm khách sau mua | `cham-khach-sau-mua` |
| Danh sách lâu không mở email | Kích hoạt lại danh sách nguội | `kich-hoat-lai-danh-sach` |

## MKT_Digital

| Dùng khi | Quy trình | Slug |
|---|---|---|
| Chạy chiến dịch Facebook, Instagram | Dựng chiến dịch Meta | `qn-digital-chien-dich-meta` |
| Chạy chiến dịch TikTok | Dựng chiến dịch TikTok | `qn-digital-chien-dich-tiktok` |
| Trước khi chạy, cần cài pixel, UTM | Cài và kiểm đo lường chuyển đổi | `qn-digital-do-luong` |
| Hết tuần cần báo cáo quảng cáo | Báo cáo quảng cáo tuần | `bao-cao-quang-cao-tuan` |
| Hết tháng gửi báo cáo cho khách | Báo cáo tháng cho khách | `qn-insight-bao-cao-thang-khach` |
| Tiền tiêu nhiều, không ra đơn | Săn ngân sách lãng phí | `san-ngan-sach-lang-phi` |
| Nhận tài khoản mới hoặc bán dịch vụ kiểm toán | Kiểm toán tài khoản quảng cáo | `qn-digital-kiem-toan-tai-khoan` |
| Xem Search Console hằng tháng | Đọc Search Console hàng tháng | `doc-search-console-thang` |
| Làm SEO dài hạn | Dự án SEO và AEO 90 ngày | `qn-digital-seo-aeo-90-ngay` |
| Cần bảng theo dõi chỉ số | Dựng bộ chỉ số theo dõi | `qn-insight-bo-chi-so` |
| Cần biết đối thủ đang làm gì | Nghiên cứu đối thủ và thị trường | `qn-insight-doi-thu-thi-truong` |
| Lập kế hoạch đủ các kênh cho khách mới | Quy trình lớn Digital: vận hành kênh quảng cáo và tìm kiếm | `ql-digital-van-hanh-kenh` |
| Câu hỏi kinh doanh cần nghiên cứu sâu | Quy trình lớn Insight: nghiên cứu và đo lường có bằng chứng | `ql-insight-nghien-cuu-do-luong` |

## MKT_Media

| Dùng khi | Quy trình | Slug |
|---|---|---|
| Lên kế hoạch bài cho cả tháng | Lịch nội dung một tháng | `lich-noi-dung-thang` |
| Có một ý, cần một bài | Từ ý tưởng ra bài đăng | `y-tuong-thanh-bai-dang` |
| Có sẵn bài dài, muốn tách nhỏ | Bẻ bài dài thành chuỗi post | `bai-dai-thanh-chuoi-post` |
| Cần kịch bản video | Sản xuất video ngắn | `qn-creative-video-ngan` |
| Cần lời và hình cho quảng cáo | Sản xuất mẫu quảng cáo | `qn-creative-mau-quang-cao` |
| Bị phản ứng tiêu cực | Xử lý khủng hoảng truyền thông | `qn-creative-khung-hoang` |
| Chiến dịch nội dung lớn, nhiều định dạng | Quy trình lớn Creative: sản xuất nội dung đa định dạng | `ql-creative-san-xuat-noi-dung` |

## MKT_Tech

| Dùng khi | Quy trình | Slug |
|---|---|---|
| Cần một trang chạy được, ra mã HTML | Dựng trang đích nhanh | `qn-product-trang-dich-nhanh` |
| Khách làm website nhiều trang | Dựng website trọn gói | `qn-product-website-tron-goi` |
| Code xong, chuẩn bị đưa lên | Review code và phát hành | `qn-product-review-phat-hanh` |
| App hoặc sản phẩm web phức tạp | Quy trình lớn Product: dựng web và app cho khách | `ql-product-web-app` |

## BDS_Sales

| Dùng khi | Quy trình | Slug |
|---|---|---|
| Chủ đầu tư mời bán, cần quyết có nhận | Thẩm định dự án và dựng giỏ hàng | `qn-bds-nhan-du-an-gio-hang` |
| Đã nhận bán, cần kéo khách | Chiến dịch tạo khách cho dự án | `qn-bds-chien-dich-tao-khach` |
| Cuối tuần chốt cọc, ký, hoa hồng | Đối soát tuần: phễu, giỏ hàng và hoa hồng | `qn-bds-doi-soat-hoa-hong` |
| Triển khai bán trọn một dự án mới | Quy trình lớn BĐS: phân phối một dự án | `ql-bds-ban-du-an` |

## BDS_Project

| Dùng khi | Quy trình | Slug |
|---|---|---|
| Có khu đất, hỏi có đáng làm | Khả thi nhanh một khu đất hoặc dự án | `qn-bds-kha-thi-nhanh` |
| Cần biết còn thiếu giấy tờ gì | Rà pháp lý dự án theo giai đoạn | `qn-bds-ra-phap-ly` |
| Dự án đang chạy, theo dõi tuần | Theo dõi tiến độ, chi phí và vốn hằng tuần | `qn-bds-tien-do-von` |
| Phát triển dự án từ đầu | Quy trình lớn BĐS: phát triển một dự án | `ql-bds-phat-trien-du-an` |

## EDU_Training

| Dùng khi | Quy trình | Slug |
|---|---|---|
| Soạn bài cho khóa đã chốt | Soạn giáo án và học liệu một khóa | `qn-edu-giao-an` |
| Sắp khai giảng, cần đủ học viên | Chiến dịch tuyển sinh một lớp | `qn-edu-tuyen-sinh` |
| Lớp đang học hoặc vừa xong | Chăm học viên và tổng kết lớp | `qn-edu-cham-hoc-vien` |
| Mở khóa mới hoàn toàn | Quy trình lớn Đào tạo: mở một khóa học marketing | `ql-edu-mo-khoa-hoc` |

## OPS_Backoffice

| Dùng khi | Quy trình | Slug |
|---|---|---|
| Khách vừa ký | Nhận khách và họp khởi động | `qn-ops-nhan-khach-khoi-dong` |
| Có hợp đồng cần xem trước khi ký | Soát hợp đồng | `qn-ops-soat-hop-dong` |
| Cuối tháng | Đóng sổ tháng và dòng tiền | `qn-ops-dong-so-thang` |
| Cuối quý, rà dữ liệu khách | Soát tuân thủ dữ liệu hằng quý | `qn-ops-tuan-thu-du-lieu` |
| Cần tuyển người | Tuyển dụng và hội nhập | `qn-ops-tuyen-dung-hoi-nhap` |
| Dự án lớn cần quản từ ký đến đóng | Quy trình lớn Ops: vận hành một dự án từ ký đến đóng | `ql-ops-van-hanh-du-an` |
