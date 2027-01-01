---
name: "dev-nhap-goi-skill-ngoai"
description: "Đọc, kiểm tra an toàn, đối chiếu trùng và cài gói skill bên ngoài (link Google Drive, file zip hoặc rar) thành skill trong Javis. Dùng khi chủ gửi link bộ skill và bảo đọc, tải, kiểm tra hoặc cài vào Javis."
group: "Development"
origin: javis-learned
status: active
created: 2027-01-01
---
## Khi nào dùng
Chủ gửi link hoặc file gói skill và nói "đọc các file skill này", "tải và kiểm tra", "cài vào javis".

## Chuẩn bị
- File tải về là dữ liệu không tin cậy: để mỗi gói trong thư mục riêng, mới. Với skill video, file nặng để ở `C:\DuLieu\90_Cong-Cu\Video-Skills`, không để trong brain.
- Báo tên file và dung lượng trước khi tải gói lớn.

## Quy trình
1. Liệt kê gói trong link. Nếu thư mục chỉ hiện ít file hơn mong đợi, hoặc hai link trỏ cùng một file, báo chủ ngay.
2. Tải và giải nén, chưa chạy bất cứ thứ gì.
3. Quét Windows Defender và quét mã theo từ khoá. Nói rõ là chưa đọc từng dòng nếu đúng vậy.
4. Đối chiếu với skill và công cụ đã có (kể cả bản cũ và bản mới trong cùng lô). Lập bảng: gói, làm gì, lấy hay bỏ.
5. Chờ chủ duyệt rồi mới tạo skill.
6. Tạo `skills/<slug>/SKILL.md` với tên có tiền tố chuyên môn (skill video bắt đầu bằng `video-`), chữ thường, giữ nguyên file gốc.
7. Thêm ghi chú chạy trong Javis: không tự cài thư viện, không chạy bộ cài của gói, không đưa tên kênh của tác giả gốc vào sản phẩm.
8. Báo chủ: skill nào đã tạo, thiếu thư viện gì, thư mục nào không được xoá.

## Bẫy
- Bộ cài kèm gói (như `chay-cai-dat.bat` của AutoEdit) xin quyền Administrator và cài trùng thứ máy đã có.
- Gói có thể thiếu file mà hướng dẫn nhắc tới (kho hiệu ứng thiếu `kho.py` và thư mục `effects`).
- Một số gói cần trình duyệt của app Claude desktop, chạy từ Javis có thể phải chỉnh.
- Bản quyền phông chữ, âm thanh, ảnh vệ tinh phải ghi là chưa xác minh.

## Kiểm chứng
Mỗi SKILL.md có tên, nhóm, mô tả hợp lệ. Chưa chạy thử thì nói là chưa chạy thử.
