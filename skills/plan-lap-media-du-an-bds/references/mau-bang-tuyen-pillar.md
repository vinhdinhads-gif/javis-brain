# Bảng tuyến, pillar, ba dạng video (Sếp yêu cầu đóng gói 29/12/2026)

Mỗi ô ghi số bài đề xuất kèm angle, mã bài nếu đã có nháp. Ô không làm ghi "-". Số bài không có mặc định, Sếp chốt.

| Tuyến | Pillar | Brand phim | Brand social | Chuyển đổi |
|---|---|---|---|---|
| Thị trường | Vĩ mô | | | |
| Thị trường | Quy hoạch | | | |
| Thị trường | Hạ tầng | | | |
| Thị trường | Vi mô | | | |
| Thị trường | Yếu tố tác động (mặt bằng giá...) | | | |
| Sản phẩm | USP | | | |
| Sản phẩm | Vị trí | | | |
| Sản phẩm | Chủ đầu tư | | | |
| Sản phẩm | Tiện ích | | | |
| Sản phẩm | Mặt bằng, layout | | | |
| Sản phẩm | Chính sách | | | |
| Sản phẩm | Giá bán | | | |
| Sản phẩm | Giá thuê | | | |
| Sản phẩm | Lý do nên mua | | | |

Cuối bảng ghi tổng từng cột, và pillar nào thiếu dữ liệu nào, ai cung cấp.

## Phân tích chi tiết từng căn
Nằm ở tuyến Sản phẩm, pillar Mặt bằng, layout. "Từng căn" hiểu là từng loại căn; muốn làm theo mã căn (tầng, hướng, view) thì cần bảng giá và mặt bằng từng căn.

| Loại căn (theo bảng hàng dự án) | Brand social | Chuyển đổi |
|---|---|---|
| Mỗi loại một dòng | Đi từng phòng trên mặt bằng: công năng, hợp với ai, điểm được và chưa được | Theo luật chuyển đổi của skill `content-kich-ban-video-bds` |

- Có thể thêm 1 bài social "cách đọc mặt bằng".
- Loại căn đã có bài chuyển đổi ở pillar khác (ví dụ Giá bán) thì trỏ mã bài đó, không đếm hai lần.
- Chưa có mặt bằng và diện tích đã chốt thì để trống, chưa viết.
