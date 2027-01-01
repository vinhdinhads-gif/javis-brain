---
name: video-dung-mo-hinh-du-an-3d
description: "Dựng mô hình 3D dự án bất động sản từ một ảnh hoặc link, đối chiếu mặt bằng từng khối, duyệt vật liệu và xuất Blender/GLB kèm năm góc camera. Dùng khi cần dựng hoặc chỉnh mô hình 3D dự án."
group: "Video"
---

## Lưu ý khi chạy trong Javis (ưu tiên hơn phần gốc bên dưới)
- Không tự cài thư viện hay công cụ. Cần thêm thì đối chiếu máy và Javis trước, rồi xin Sếp duyệt. faster-whisper đã có ở `C:\DuLieu\90_Cong-Cu\Whisper`.
- Đường dẫn tương đối (`scripts/`, `assets/`, `mau-ma/`) tính từ thư mục skill này. File sinh ra khi làm việc phải ghi ở thư mục dự án riêng trong vault, không ghi vào thư mục skill.
- Bước nào gọi công cụ riêng của app Claude desktop (trình duyệt tích hợp, device_commit_files...) mà phiên này không có thì nói rõ, không giả là đã chạy.
- Ảnh vệ tinh, dữ liệu bản đồ, phông chữ: chưa kiểm chứng quyền dùng thương mại.
- Skill mới đưa vào, chưa chạy thử lần nào trên máy này.

# Dựng mô hình dự án từ ảnh hoặc link

## Bắt đầu và duyệt từng bước

Một ảnh hoặc một link đủ để bắt đầu. Nếu chỉ nhận tư liệu, xác định dự án từ phần nhìn thấy, đề xuất bước đầu là đọc nguồn và khoanh khối, rồi hỏi người dùng có muốn tiến hành. Trước mỗi bước mới, nói rõ sẽ làm gì, xuất gì và chờ xác nhận. Khi người dùng đã yêu cầu hoặc duyệt đúng bước đó, thực hiện ngay. Một lời “ok” chỉ duyệt đề xuất đang chờ. Muốn chỉnh bản chính hoặc xuất GLB phải có sự đồng ý sau khi người dùng xem ảnh thử. Lưu phiên bản riêng; ghi lại ảnh nguồn, phần đã duyệt, giả định và việc còn chờ để tiếp tục được ở lần sau.

## Từ nguồn đến khối nhà

1. Với link, mở trang và xem cả ảnh mặt bằng, sơ đồ tầng, phối cảnh ở độ phân giải gốc nếu có. Với ảnh, phân biệt ảnh nhìn từ trên, mặt bằng có chú thích và phối cảnh. Dùng tổng mặt bằng cho vị trí và góc xoay; bản có chú thích cho danh tính, cánh và đường bao từng tòa; phối cảnh cho cao độ, tầng, mặt đứng và vật liệu. Nếu thiếu dữ liệu, đánh dấu phần ước lượng. Chỉ hỏi bổ sung khi thiếu thông tin quyết định bước tiếp theo.
2. Khoanh từng tòa bằng màu riêng, ghi đúng tên, giữ nguyên hướng ảnh nguồn. Đặt cả cao tầng và thấp tầng chung một hệ tọa độ. Đối chiếu đầu cánh, góc gấp, khoảng sân, lối vào với các mốc dễ nhận biết. Xuất ảnh khoanh để duyệt trước khi dựng. Áp dụng hình dạng thực của từng dự án; hai tòa Sensa là ví dụ riêng.
3. Trên bản thử Blender, canh bản vẽ tầng bằng các góc nhà tương ứng, giữ đúng tỷ lệ và chiều. Chồng bản vẽ bán trong suốt lên hình chiếu bằng trực giao của mô hình. Kiểm tra từng cánh, khoảng lùi và chỗ đổi khối ở từng nhóm tầng. Phân biệt phần đua ban công có trên bản vẽ với lỗi tràn đường bao. Nếu lệch, sửa và xuất lại ảnh chồng lớp trước khi render phối cảnh. Chỉ ghi kích thước thực khi có mốc đo.
4. Dựng riêng đế, tầng điển hình, tầng đặc biệt, mái; đối chiếu số tầng và nhịp cửa từng mặt. Dùng hình học cho ban công, khung đứng, lam, lan can, mái che và khung mái. Giữ vị trí logo nếu nhìn rõ. Phần khuất dùng khối tạm tối thiểu và ghi rõ. Tách đối tượng và vật liệu theo tòa, cấu kiện; kiểm tra pháp tuyến, UV, mặt trùng gây mái đen và silhouette khi xoay 360°. Dùng texture PBR độ phân giải phù hợp, ưu tiên nguồn 4K–8K khi cần cận cảnh và có tư liệu. Lưu bản Blender chỉnh sửa được.

## Phạm vi và ảnh duyệt

Mặc định bàn giao các khối cao tầng và thấp tầng trong ranh dự án. Dùng đường, sông và công trình ngoài ranh làm mốc canh, loại chúng khỏi file xuất. Xác minh các dãy thấp tầng thuộc dự án trước khi đưa vào. Chỉ đưa tiện ích, sân vườn nội khu vào bản xuất theo phạm vi người dùng duyệt. Chụp trước góc thẳng từ trên và góc từ thấp tầng nhìn về cao tầng trên nền trung tính. Nêu rõ khu nào còn là khối sơ bộ.

## Vật liệu và chống cháy sáng

Đối chiếu màu đá, tấm ốp, kim loại và kính riêng với phối cảnh nguồn. Khi mô hình quá sáng trong trình xem, hạ màu nền của mái, tường và khung ngay trên vật liệu PBR; giữ độ phân biệt giữa ô kính và khung. Với kính, giảm roughness từng bước, tinh chỉnh lớp phủ và độ nhám lớp phủ để có phản xạ bóng với độ mờ nhẹ theo mẫu. Giữ ánh sáng, camera và phơi sáng cố định khi chụp ảnh trước–sau; kèm ảnh cắt cùng vùng mặt đứng. Kiểm tra vùng sáng còn chi tiết và vùng tối còn thấy nhịp cửa. Chờ người dùng duyệt mức sáng, tương phản và độ bóng trước khi xuất.

## Xuất và kiểm tra

Xuất GLB từ danh sách đối tượng được duyệt, nhúng texture. Loại nền studio, đèn thử, ảnh tham chiếu và cảnh ngoài ranh. Lưu năm camera có mục đích khác nhau: toàn cảnh từ lối vào, góc đối diện, trực giao từ trên, thấp tầng nhìn về tháp và cận mặt đứng kiểm tra kính. Canh khung theo kích thước dự án và xuất ảnh từng camera khi người dùng yêu cầu.

Mở GLB trong cảnh trống. Kiểm tra tên khối, số camera, texture, màu nền, roughness, clearcoat, hướng mặt và giới hạn mô hình. Với đá hoặc kim loại có texture đã nhân hệ số giảm sáng, xác minh GLB giữ cả baseColorTexture và hệ số baseColorFactor hoặc texture đã bake tương đương. Nếu mất hệ số, sửa rồi nhập lại. So với ảnh duyệt. Nếu có trang xem đích và quyền thử, kiểm tra thêm trong chính môi trường đó; chỉ báo kết quả đã kiểm chứng. Bàn giao link GLB, ảnh kiểm tra và các phần còn ước lượng.
