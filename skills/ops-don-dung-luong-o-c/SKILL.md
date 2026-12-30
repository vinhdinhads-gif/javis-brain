---
name: ops-don-dung-luong-o-c
description: "Đo dung lượng ổ C, dọn cache tái tạo được (cache Chrome, cache Zalo, file dump khi app lỗi, file tạm cũ hơn 1 ngày), liệt kê thư mục chiếm nhiều chỗ như ZaloData, Downloads, phần mềm cài cũ và Thùng rác, rồi đề xuất mục cần chủ duyệt. Chỉ xoá mục Sếp đã chọn và đo lại để báo kết quả trước và sau."
group: "Chung"
origin: javis-learned
status: active
created: 2026-12-27
---
## Khi nào dùng
- Sếp hỏi ổ C còn bao nhiêu, máy đầy, hoặc muốn giải phóng dung lượng.

## Chuẩn bị
- Đo ổ C trước: tổng dung lượng, còn trống, đã dùng.
- Không đụng đăng nhập, lịch sử chat hoặc file cá nhân của Sếp.

## Cách chạy
1. Đo ổ C và ghi lại con số ban đầu.
2. Liệt kê cache tái tạo được: cache Chrome (cache web, mã, GPU), cache Zalo, file dump khi app lỗi, file tạm cũ hơn 1 ngày. Chỉ xoá khi Sếp đã đồng ý trong lượt này.
3. Liệt kê thư mục chiếm nhiều chỗ, kèm dung lượng, ví dụ AppData\Roaming\ZaloData, Downloads, C:\phan mem, Thùng rác, hiberfil.sys.
4. Các mục cần duyệt (Thùng rác, phần mềm cài cũ, cache web app, dữ liệu web Chrome, ngủ đông, model Ollama, dữ liệu Zalo) chỉ liệt kê, không xoá. Hỏi Sếp chọn số mục.
5. Chỉ xoá mục Sếp đã chọn.

## Bẫy
- Windows đếm trùng thư mục Zalo: báo 178 GB nhưng dung lượng thật khoảng 117 GB. Nói rõ điều này khi báo số.
- Dữ liệu web Chrome có thể chứa bản nháp chưa đồng bộ: không xoá cả loạt.
- Xoá Thùng rác là mất hẳn: luôn hỏi trước.
- `powercfg /h off` tắt ngủ đông, mất chế độ Hibernate và Fast Startup: chỉ làm khi Sếp đồng ý.
- Dữ liệu Zalo chỉ dọn trong phần quản lý dữ liệu của app Zalo, không xoá tay trong thư mục.

## Kiểm chứng
- Đo lại ổ C sau khi xoá, báo dung lượng trước, sau và phần đã giải phóng.
