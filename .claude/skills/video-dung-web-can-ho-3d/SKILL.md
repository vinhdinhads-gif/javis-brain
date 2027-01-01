---
name: video-dung-web-can-ho-3d
description: "Dựng web tương tác xem căn hộ 3D từ link dự án: định vị bản đồ, dựng tháp, chọn tầng và căn, ngày đêm, kiểm thử. Dùng khi cần web mô phỏng căn hộ 3D."
group: "Video"
---

## Lưu ý khi chạy trong Javis (ưu tiên hơn phần gốc bên dưới)
- Không tự cài thư viện hay công cụ. Cần thêm thì đối chiếu máy và Javis trước, rồi xin Sếp duyệt. faster-whisper đã có ở `C:\DuLieu\90_Cong-Cu\Whisper`.
- Đường dẫn tương đối (`scripts/`, `assets/`, `mau-ma/`) tính từ thư mục skill này. File sinh ra khi làm việc phải ghi ở thư mục dự án riêng trong vault, không ghi vào thư mục skill.
- Bước nào gọi công cụ riêng của app Claude desktop (trình duyệt tích hợp, device_commit_files...) mà phiên này không có thì nói rõ, không giả là đã chạy.
- Ảnh vệ tinh, dữ liệu bản đồ, phông chữ: chưa kiểm chứng quyền dùng thương mại.
- Skill mới đưa vào, chưa chạy thử lần nào trên máy này.

# Dựng web mô phỏng căn hộ 3D

Bắt đầu được chỉ với một link. Hỏi thêm dữ liệu ở bước cần dùng. Nếu tiếp quản dự án đang làm, đối chiếu đầu ra và quyết định đã duyệt để tiếp tục đúng bước. Ghi các lần duyệt bằng [phiếu duyệt](assets/phieu-duyet.md).

1. **Đọc hồ sơ dự án.** Từ website và tài liệu liên kết, lập danh mục tổng mặt bằng, phối cảnh, danh sách tháp, mặt bằng tầng và bản vẽ căn. Ghi URL hoặc tên tệp, phiên bản và phạm vi áp dụng. Nếu hai bản vẽ mâu thuẫn, chỉ ra chi tiết khác nhau và hỏi khách bản nào có hiệu lực.
2. **Xin vị trí.** Nếu hồ sơ chưa đủ để định vị, hỏi khách gửi ghim, tọa độ hoặc ranh KML/KMZ. Ghi hệ tọa độ, hướng Bắc và đơn vị. Ghim đơn lẻ chỉ xác định vị trí sơ bộ. Hỏi khoảng cách gần nhất khách muốn quan sát để chọn nguồn ảnh phù hợp ngay từ đầu.
3. **Căn mặt bằng và duyệt vị trí.** Ưu tiên bản nhìn thẳng từ trên. Đặt mặt bằng lên bản đồ bằng các mốc chung phân bố quanh khu đất, ví dụ góc ranh, lối vào và giao lộ. Dành một mốc độc lập để kiểm sai lệch khi có thể. So lại thứ tự tháp, mặt tiền và hướng nhìn với phối cảnh. Xuất ảnh chồng bán trong suốt có ranh, hướng Bắc, tên tháp, mốc và sai lệch hoặc phần ước lượng. Xin duyệt trước khi dựng chi tiết.
4. **Dựng kiến trúc.** Dựng khối thử từng tháp theo mặt bằng và cao độ, tách đế, các nhóm tầng, tầng chuyển tiếp và mái. Chồng hình chiếu bằng lên bản vẽ rồi mới thêm mặt đứng, hốc cửa, ban công, khung, lam và lan can. Tách đối tượng theo tháp, tầng và cấu kiện để web cắt tầng được. Lưu mô hình chỉnh sửa được. Kiểm mặt khuất, pháp tuyến, trùng mặt và tỷ lệ ở nhiều góc.
5. **Duyệt ngoại thất.** Làm kính, tường, đá và kim loại theo ảnh tham chiếu. Kiểm tỷ lệ vân, phản xạ, độ nhám, độ trong của kính dưới cùng ánh sáng. Xuất GLB thử, nhập lại vào cảnh trống, rồi chụp toàn tháp và cận mặt đứng từ chính web. Duyệt hình khối và vật liệu trước khi nhân rộng chi tiết.
6. **Chốt phạm vi nội thất.** Hỏi khách muốn làm toàn bộ hay danh sách căn cụ thể nếu họ chưa chốt. Điền [bảng tháp–tầng–căn](assets/bang-thap-tang-can.csv). Mỗi căn trong phạm vi phải truy được về tháp, tầng và phiên bản bản vẽ. Đối chiếu diện tích theo cùng cách tính, kích thước, vị trí lõi, cửa và chiều căn. Chỉ dùng chung mô hình khi các đặc điểm này phù hợp. Tách cấu hình cho tầng đặc biệt và biến thể đối xứng. Với tầng thiếu hồ sơ, xin bản bổ sung hoặc ghi rõ mức mô phỏng khách duyệt.
7. **Làm mẫu trọn luồng và duyệt nội thất.** Chọn một căn đủ hồ sơ. Gắn sàn đúng cao độ và vị trí trên tháp, dựng vách, khoảng mở, cửa, ban công, khu ướt, bếp, thiết bị và nội thất. Hiệu chỉnh vật liệu gỗ, gạch, kính và vải ở cự ly xem thực. Cho khách đi từ tổng thể vào tận căn mẫu. Dùng hình chiếu bằng chồng bản vẽ để duyệt tường và cửa, kèm ảnh cận vật liệu. Sau khi mẫu đạt, triển khai phần còn lại. Mỗi cấu hình khác nhau có ảnh duyệt và ghi rõ phần nội thất diễn họa.
8. **Hoàn thiện thao tác web.** Rê chuột để sáng tháp, chạm hoặc bấm để chọn. Khi chọn tầng, ẩn phần phía trên, giữ các tầng dưới, đặt mặt bằng lên thân tháp và duy trì nền bản đồ khi xoay. Ánh xạ vùng chọn tới đúng mã căn và mở mô hình tại vị trí đó. Khi quay lại, khôi phục tháp, tầng và góc nhìn. Thử luồng bằng chuột và cảm ứng.
9. **Hoàn thiện nền vệ tinh, ánh sáng và âm thanh.** Căn ảnh theo phạm vi tọa độ và ghi nguồn, năm ảnh, quyền sử dụng. Đo mét/pixel bằng chiều rộng thực của khu vực chia cho chiều rộng ảnh nguồn. Chụp tại khoảng cách khách yêu cầu, kiểm ảnh thực tế được trình xem nạp và ghi cả kích thước khung hình lẫn chi tiết nguồn. Nếu ảnh cận thiếu nét, tìm ảnh có độ phân giải mặt đất phù hợp và báo rõ phạm vi phủ. Kiểm ngày/đêm ở cả góc xa và bên trong căn. Nếu khách chọn Lo-fi, dùng bản nhạc có quyền sử dụng, mặc định tắt, có nút bật/tắt và chỉnh âm lượng.
10. **Nghiệm thu và bàn giao.** Dùng [danh sách kiểm thử](assets/kiem-thu.md). Bàn giao bản web mở được, file 3D chỉnh sửa được và GLB, dữ liệu địa lý, bản vẽ, vật liệu, nguồn và giấy phép, ảnh duyệt, các giả định còn hiệu lực, hướng dẫn mở và dựng lại. Dùng đường dẫn tương đối. Chép gói sang thư mục sạch, mở từ điểm khởi động và kiểm lại một luồng hoàn chỉnh trước khi giao.
