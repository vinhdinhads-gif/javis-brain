# Connector call shapes

Lấy đúng tên công cụ từ danh sách của server đang kết nối. Không đoán.

- Square: payments, refunds qua `make_api_request`. `get_service_info`, `get_type_info`
  cần truyền chuỗi `service` trước.
- Gusto: `update_payroll` THAY THẾ giá trị, nên hiện "40 → 45" cho chủ xem.
  Bảng lương chưa khởi tạo thì gọi `update_payroll` rỗng một lần trước.
  Mức lương lấy từ `list_employees`.
- Gusto `record_time`: chỉ ghi giờ chủ đã nói, cho xem trước, sửa ca cũ chứ không tạo ca mới.
  Cần timezone, job trong chấm công của Gusto, id của ca. Giờ đã xác nhận của cộng tác viên
  đọc lại ra trống: không ghi lần nữa. [Chưa rõ: tên tham số chính xác]
- Salesforce: discover, describe, rồi `dispatch_readonly` để đọc.
  `dispatch` chỉ dùng cho thao tác ghi đã duyệt.
- Mailchimp: `get_capabilities` cần `user_request` và `category`. Trong bản tin chỉ đọc.
- Airwallex: dùng connector "airwallex" (production), tên công cụ lấy từ server.
