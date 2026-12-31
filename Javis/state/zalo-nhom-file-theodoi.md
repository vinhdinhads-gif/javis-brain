---
type: state
name: Bảng ghép nhóm Zalo - file theo dõi công việc
updated: '2026-12-30'
---

Bảng ghép mỗi nhóm Zalo với FILE theo dõi công việc tương ứng. Loop trực nhóm đọc file này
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

Lưu ý: zalo_list_threads không trả về hai nhóm LEADER_MKT_TATILAND và DESIGN_MEDIA_TATILAND, nhưng SMA đã ở trong. Luôn kiểm trực tiếp hai nhóm này bằng threadId trong bảng.

## Loại trừ (không chào, không trả lời, không ghi, không nhắc)

- 984718817854774945 (Coming soon)
- 8011201898194221862 (GREEN SKYLINE)

## Chưa có file (chờ anh Vĩnh cho link)

- (trống)
