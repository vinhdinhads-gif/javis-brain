---
name: finance-ke-toan-misa
description: "Làm việc kế toán doanh nghiệp Việt Nam dùng MISA: đối chiếu công nợ phải thu và phải trả, dòng tiền, rà soát trước khi khóa sổ, kiểm hóa đơn và thuế suất, từ file Excel xuất ra từ MISA. Dùng khi nhắc đến MISA, công nợ, sổ cái, khóa sổ, hóa đơn điện tử, thuế GTGT."
group: Kế toán
---

# Kế toán với MISA

## Nguyên tắc
- Nguồn số là file xuất từ MISA (Excel) hoặc dữ liệu đã nối trực tiếp. Chưa có file thì hỏi xin, không bịa số.
- Chỉ đọc và đề xuất. Không tự ghi sổ, không lập chứng từ, không chuyển tiền, không gửi thư nhắc nợ khi chưa được duyệt.
- Hỏi trước: công ty dùng bản nào (AMIS Kế toán online hay MISA SME cài máy), chế độ kế toán, phương pháp tính thuế GTGT.

## Cần xin file gì
| Việc | Báo cáo xuất từ MISA |
|---|---|
| Phải thu | Tổng hợp và chi tiết công nợ phải thu, tuổi nợ |
| Phải trả | Tổng hợp công nợ phải trả, hạn thanh toán |
| Dòng tiền | Sổ quỹ tiền mặt, sổ tiền gửi ngân hàng, sao kê ngân hàng |
| Khóa sổ | Bảng cân đối phát sinh, sổ cái các tài khoản |
| Thuế | Bảng kê hóa đơn bán ra và mua vào |

## Quy trình
1. Ghi rõ kỳ, đơn vị tiền, tên file nguồn.
2. Kiểm tra tổng: tổng chi tiết phải khớp tổng hợp; lệch thì báo trước khi phân tích.
3. Công nợ: chia tuổi nợ 0-30, 31-60, 61-90, trên 90 ngày; nêu khoản lớn và quá hạn; soạn nháp thư nhắc nợ.
4. Trước khóa sổ: quỹ âm, số dư bất thường, tạm ứng treo, hóa đơn thiếu chứng từ, sao kê chưa khớp, khấu hao và phân bổ chưa chạy.
5. Trả kết quả: bảng số, 3 điểm cần chú ý, việc cần người làm trong MISA.

## Mốc pháp lý (ghi ngày 27/12/2026, phải kiểm lại văn bản gốc trước khi dùng)
- Thông tư 99/2025/TT-BTC thay Thông tư 200, áp dụng cho năm tài chính bắt đầu từ 01/01/2026. Doanh nghiệp theo chế độ khác (ví dụ SME) thì kiểm riêng.
- Hóa đơn điện tử: Nghị định 254/2026/NĐ-CP và Thông tư 91/2026/TT-BTC, từ 01/07/2026.
- Giảm 2% thuế GTGT hết hiệu lực từ 01/01/2027: nhiều nhóm hàng từ 8% trở lại 10%. Kiểm cấu hình thuế suất, mẫu hóa đơn, báo giá, hợp đồng.

## Nối trực tiếp (chưa cài)
MISA có Open API cho AMIS Kế toán. Các MCP server trên mạng là của bên thứ ba, không phải MISA: cần rà bảo mật và hỏi chủ trước khi cài.
