---
type: state
name: Bảng ghép nhóm Zalo - file theo dõi công việc
updated: '2026-12-30'
---

Bảng ghép mỗi nhóm Zalo với FILE theo dõi công việc tương ứng. Báo cáo việc tồn đọc file này
để biết việc giao trong một nhóm thì ghi vào file nào, tab nào.

QUY TẮC:
- Nhóm CÓ trong bảng: khi có người giao việc trong nhóm (dù nói nhỏ lẻ, gửi ảnh/link/ngụ ý),
  SMA dùng tri thức suy ra đủ các trường rồi GHI một dòng mới vào đúng file + tab bên dưới.
- Nhóm CHƯA có trong bảng: KHÔNG tự đoán file. SMA nhắn hỏi anh Vĩnh "nhóm này theo dõi việc
  vào file nào ạ?", anh trả lời thì thêm một dòng vào bảng này.
- Các trường của một dòng việc (theo tab Checklist của file TTL): Dự án | Nhiệm vụ chính |
  Trọng số | Phụ trách (có thể nhiều người) | Tài liệu/Mô tả | Timeline (Bắt đầu / Kết thúc /
  Giờ chót) | Trạng thái (mặc định "Lên lịch").
- Thành viên hợp lệ lấy ở tab "Set up" của CHÍNH file ứng với nhóm đó (mỗi file một danh sách
  khác nhau). Map tên trong tab Set up với thành viên nhóm Zalo để tag thật.
  - File TATILAND: Lê Huyền, Đỗ Hà, Khánh Ngân, Kiều Trâm, Tiến Việt, Thanh Toàn, Quang Trường, Nguyệt Ánh.
  - File SGH: Minh Huyền, Thúy Vi, Hoàng Ngân, Lam Ngọc, Ngọc Long, Thành Phương, Thanh Trúc, Duy Phúc, Quyền Linh, Thanh Thư.

## Bảng ghép

| Nhóm Zalo | threadId | Spreadsheet ID | Tab (gid) |
|---|---|---|---|
| 🍀MARKETING_TATILAND | 2953741078755421430 | 1j-sjtosm0QS72eVDHMV_5KyaCmPefV7CjWQajpjgTXc | Checklist (1548491598) |
| 🍀DIGITAL_MKT_TATILAND | 8530544869988527465 | 1j-sjtosm0QS72eVDHMV_5KyaCmPefV7CjWQajpjgTXc | Checklist (1548491598) |
| 🍀LEADER_MKT_TATILAND | 8065538862840183013 | 1j-sjtosm0QS72eVDHMV_5KyaCmPefV7CjWQajpjgTXc | Checklist (1548491598) |
| 🍀DESIGN_MEDIA_TATILAND | 156185745717350689 | 1j-sjtosm0QS72eVDHMV_5KyaCmPefV7CjWQajpjgTXc | Checklist (1548491598) |
| 🍀MEDIA_MKT_TATILAND | 2226042791236076527 | 1j-sjtosm0QS72eVDHMV_5KyaCmPefV7CjWQajpjgTXc | Checklist (1548491598) |
| 🍀SGH \| Marketing inhouse | 7563658463229404924 | 1iqmrwr78mtVYCEdEZzWbel7Xw0H83L5aVdh_Zfre20c | Checklist (1548491598) |
| 🍀SGH \| Team Digital | 4934697636054845040 | 1iqmrwr78mtVYCEdEZzWbel7Xw0H83L5aVdh_Zfre20c | Checklist (1548491598) |
| Học AI_FM | 3254496674479898145 | 1Panz-CSVEJJJjAMApxN62AqW_0PElC-AUSe8ldYrco8 | Checklist (1548491598) |
| SMA \| Học làm AI | 790641747763923955 | 12Fos74wTrx2yPcHDLrGWYCXe4QQyjN_LZJUdMTyhT60 | Checklist (1548491598) |
| 🎯SGL_BO & Admin | 3369339038026634697 | 1h8nEXv0-pigQtXg1fYxYg0TlxzB-_6a9_m2XQcEB79I | Checklist (1548491598) |

File SGL (Sếp chốt 02/01/2027): tab "Set up" đã có 3 tên (Mỹ Sen, Tran Long, Vĩnh Đinh, điền 02/01/2027); tab Checklist đã tách cột H "Nhóm" ngày 02/01/2027 (danh sách chọn: SGL_BO & Admin), lúc tách chưa có dòng việc nào. Ghi việc thì điền cột H theo nhóm, tên người lấy đúng tên Zalo trong nhóm (Mỹ Sen, Tran Long, Vĩnh Đinh).
Lưu ý: zalo_list_threads không trả về hai nhóm LEADER_MKT_TATILAND và DESIGN_MEDIA_TATILAND, nhưng SMA đã ở trong. Luôn kiểm trực tiếp hai nhóm này bằng threadId trong bảng.

## Cột "Nhóm" (02/01/2027, cột H của tab Checklist, mọi file trong bảng ghép)
- File mới gắn vào bảng ghép mà chưa có cột "Nhóm" ở H thì báo anh Vĩnh để tách.
- Cột G là "Tài liệu/Mô tả" (không còn gộp G:H). Tài liệu, mô tả chỉ ghi vào G.
- Ghi việc: điền cột H bằng đúng tên trong danh sách chọn của file (tên nhóm trong bảng trên, bỏ biểu tượng 🍀).
- Nhắc và báo cáo: mỗi nhóm chỉ nhận dòng có cột H là nhóm đó.
- Cột H để trống: file TATILAND báo về MARKETING_TATILAND, file SGH báo về SGH | Marketing inhouse, file một nhóm báo về nhóm đó.

## Loại trừ (không chào, không trả lời, không ghi, không nhắc)

- (trống) Anh Vĩnh bỏ loại trừ ngày 01/01/2027.

## Chưa có file (chờ anh Vĩnh cho link)

- 984718817854774945 (Coming soon)
- 8011201898194221862 (GREEN SKYLINE)


> Bot Linh_ZaloBot KHÔNG đọc được file này (bot bị chặn thư mục Javis/). Thêm hay đổi nhóm, ID file thì sửa cả bảng trong `agents/tro-ly-sma-zalo.md`, mục "Tổng hợp đầu việc".
