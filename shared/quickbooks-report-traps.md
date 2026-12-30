# QuickBooks report traps

- Trap 1: gọi chi tiết công nợ phải trả bị tràn khi sổ lớn. Truyền `due_before` = ngày chạy
  thanh toán, rồi lọc `vendor_name` từng nhà cung cấp. Tổng phải trả lấy từ dòng A/P trên
  bảng cân đối, không cộng từ bảng tuổi nợ.
- Trap 2: `totalExpenses` trong tóm tắt lãi lỗ có thể bằng 0. Dùng các dòng tổng
  hoặc `monthlyBreakdown`.
- Trap 3 đến 5: [Chưa rõ] Không có dữ liệu. Không tự suy đoán.
- Trap 6: tóm tắt tuổi nợ trừ cả tín dụng nhà cung cấp, có thể ra quá hạn âm.
  Đọc bản chi tiết và các dòng tổng.
