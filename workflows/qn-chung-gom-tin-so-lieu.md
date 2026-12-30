---
type: workflow
name: Gom tin và số liệu chung
slug: qn-chung-gom-tin-so-lieu
status: active
group: BOD_DieuHanh
description: Một lượt duy nhất gom tin và số liệu mới của cả công ty vào Javis/ban-tin-chung.md để mọi bạn cùng đọc, tiết kiệm token.
steps:
- agent: core-insight
  task: 'Gom tin và số liệu mới cho cả công ty (3 mảng: Agency, Bất động sản, Đào tạo). Ghi chú thêm của Sếp: {{input}}


    Cách làm, ưu tiên ít tốn token:

    1. Đọc Javis/ban-tin-chung.md, lấy ngày cập nhật gần nhất. Chỉ gom cái mới hơn ngày đó (lần đầu: 7 ngày gần nhất).

    2. Nguồn: phần hội thoại mới trong memory/conversations, file mới trong sources, và số liệu từ nguồn đã kết nối. Tối đa 3 lượt tìm web, chỉ cho tin thị trường ảnh hưởng tới công ty.

    3. Không đọc lại toàn bộ brain, không bịa số. Nguồn nào chưa kết nối hoặc lỗi thì ghi một dòng "thiếu".

    4. Ghi vào đầu file một mục theo ngày, chia theo Team (BOD_DieuHanh, MKT_Trade, KD_Sales, MKT_Digital, MKT_Media, MKT_Tech, BDS_Sales, BDS_Project, EDU_Training, OPS_Backoffice). Mỗi Team tối đa 3 dòng, mỗi dòng có nguồn. Team không có gì mới thì bỏ qua.

    5. Chỉ giữ 4 mục ngày gần nhất, xoá mục cũ hơn.

    Sổ sách 3 mảng ghi tách riêng. Không ghi mật khẩu, khoá hay dữ liệu cá nhân của khách.'
updated: '2026-12-28'
---

Một lượt, một bạn (Chiến lược & Nghiên cứu) gom cho cả công ty, các bạn khác chỉ đọc file bản tin khi cần. Không gắn lịch chạy.
