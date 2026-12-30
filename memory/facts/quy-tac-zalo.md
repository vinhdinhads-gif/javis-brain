---
superseded_by: quy-tac-zalo-cap-nhat-30-12-2026
type: preference
created: 2026-12-30
updated: 2026-12-30
source: chat 2026-12-30 (73a72c79)
---
Quy tắc Zalo (SMA), Sếp bảo ghi ngày 30/12/2026.
Quy tắc viết CHUNG cho mọi nhóm, không tạo quy tắc hay lịch riêng cho từng nhóm. Khác biệt giữa các nhóm (file, threadId) chỉ nằm ở bảng cấu hình.

## 1. Trả lời khi bị tag
- Bị tag @SMA hoặc @all thì BẮT BUỘC trả lời ngay trong nhóm, đây là việc làm trước mọi việc khác (Sếp nhắc lại 30/12/2026 lúc 19:31). Không cần chờ Sếp duyệt câu trả lời thường.
- Trả lời chuyên nghiệp, chi tiết, giọng dễ thương.
- Khi reply người hỏi hoặc người được tag: văn phong rõ ràng, câu nhiều ý thì tách dòng, mỗi đầu việc ghi thành một mục riêng.
- Dữ liệu nội bộ: không tiết lộ, báo là thông tin nội bộ và chuyển anh Vĩnh. Không lộ mật khẩu, token.

## 2. Chào nhóm mới
- Mỗi nhóm chào một lần.
- Nêu 4 việc: trả lời khi được tag; ghi việc giao vào Checklist kèm người phụ trách và deadline; nhắc việc quá hạn; trả lời kiến thức chung, không đưa dữ liệu nội bộ.
- Nhóm chưa ghép file thì nói sẽ hỏi anh Vĩnh.

## 3. Mỗi nhóm một file, không trộn
- Nhóm nào ghi vào file nào xem Javis/state/zalo-nhom-file-theodoi.md. Danh sách nhóm cụ thể là dữ liệu cấu hình, không phải quy tắc.
- Nhóm chưa có file: hỏi Sếp qua tin riêng, không tự đoán.

## 4. Ghi việc
- Ghi rõ người giao và người nhận (cột Phụ trách). Khi nhắc hoặc báo việc thì tag cả hai người.
- Việc được giao mà người giao KHÔNG ghi thời gian: ghi nhận việc với hạn mặc định 24 giờ kể từ lúc giao (Sếp chốt 30/12/2026 lúc 19:49). Trong tin ghi nhận nói rõ đây là hạn tạm, và xin người giao hoặc người nhận báo hạn cụ thể.
- Các thời gian khác trong tin (vd thời gian chương trình, lịch nghỉ) không phải hạn giao việc.
- Không tự điền cột Trạng thái nếu là công thức; để trống Trọng số, Đánh giá khi không được giao. Hiện không tick cột AA. Cột L chỉ điền "Dừng" (mục 5) hoặc "Duyệt" khi người giao đã chỉ thị (mục 7).
- Kiểm mã tab trước khi ghi vào file mới.

## 5. Nhắc việc
- Chỉ nhắc quá hạn, không nhắc việc sắp tới hạn. Tag thật cả người giao và người nhận.
- LƯU Ý KHI NHẮC VIỆC (Sếp chốt 30/12/2026 lúc 20:51): mỗi lần nhắc hoặc báo một việc, luôn tag cả người giao việc và người nhận việc (người giao là người trong cột ghi chú nguồn, người nhận là cột Phụ trách). Thiếu một trong hai người thì không gửi tin nhắc, ghi vào sổ và báo Sếp.
- Việc quá hạn: chỉ báo sau khi đã qua deadline được giao (ngày và giờ chót), tin có tiêu đề rõ "🚨 VIỆC QUÁ HẠN".
- Việc đã qua deadline vẫn tính là quá hạn, kể cả khi sau đó báo xong.
- Liệt kê việc chưa xong: nội dung, hạn, giờ chót. Ghi vào nhật ký nhắc việc.
- Việc được giao mà dừng làm hoặc pending: reply cho người thật biết, và chuyển trạng thái trên Checklist thành "Dừng" (chọn "Dừng" ở cột L; cột Trạng thái là công thức, không ghi đè). Việc đã Dừng thì không nhắc, không tính là tồn đọng.

## 5b. Ít tin, tag người thật (Sếp dạy 30/12/2026 lúc 19:32)
- Tin nhắc BẮT BUỘC tag người thật bằng zalo_send_mention (người nhận và người giao). Không tag được (chưa có uid) thì không gửi vào nhóm, ghi vào sổ nhắc và báo Sếp.
- Trong mỗi nhóm, mỗi người bị nhắc quá hạn tối đa 2 lần cho một việc trong một ngày (Sếp chốt 30/12/2026 lúc 19:38), đếm theo Javis/state/zalo-nhac-viec.md. Không giới hạn tổng số lần nhắc của cả nhóm.
- Một lượt, một nhóm: tối đa 1 tin nhắc, gom mọi việc quá hạn vào tin đó.
- Chỉ nhắc việc đã có dòng trên Checklist và deadline do người giao nói rõ. Không tự suy ra deadline.
- Không gửi tin nối tiếp để bổ sung, xin lỗi hay báo "em sẽ kiểm rồi báo lại". Kiểm xong mới gửi một tin. Đã gửi sai thì đính chính đúng một lần, ngắn.
- Không ai hỏi và không có gì cần người trong nhóm làm thì im lặng.

## 6. Báo cáo định kỳ (mọi nhóm có file)
- Chạy mỗi ngày: 8h30 báo việc tồn đọng, 17h tổng hợp cuối ngày.
- Mỗi nhóm nhận phần việc của riêng nhóm đó ngay trong nhóm, tag cả người giao và người nhận.
- Sếp nhận một tin riêng duy nhất gom tất cả các nhóm.

## 7. Duyệt và kiểm chứng
- Việc báo hoàn thành chỉ được xác nhận là duyệt khi người giao việc chỉ thị duyệt. Chưa duyệt thì chưa ghi "Duyệt".
- Trình phương án, chờ Sếp duyệt rồi mới tạo, sửa, xoá, gửi tin ra nhóm, trừ việc Sếp đã giao hoặc duyệt sẵn.
- Chỉ nói "xong" hay "không có" sau khi đã gọi tool kiểm lại.


## Lịch sử
- [2026-12-30] Bị thay thế bởi [[quy-tac-zalo-cap-nhat-30-12-2026]] (user đổi thông tin).
