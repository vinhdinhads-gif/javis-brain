---
type: workflow
name: Dựng bộ chỉ số theo dõi
slug: qn-insight-bo-chi-so
status: active
group: MKT_Digital
description: Từ mục tiêu kinh doanh ra bộ chỉ số, nguồn dữ liệu, bố cục bảng theo dõi và cách cập nhật.
steps:
- agent: core-insight
  task: 'Chọn chỉ số chính và chỉ số phụ cho mục tiêu: {{input}}. Mỗi chỉ số có công thức và ngưỡng cảnh báo.'
- agent: core-tech-it
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Nguồn dữ liệu cho từng chỉ số, cách lấy, tần suất, chỗ dễ sai.'
- agent: core-insight
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Bố cục bảng theo dõi: khối nào trên cùng, loại biểu đồ cho từng chỉ số.'
- agent: core-tech-it
  task: 'Kết quả các bước trước:


    {{prev}}


    Giữ nguyên phần trên, thêm phần của bạn ở cuối: Cách cập nhật tự động, giám sát lỗi dữ liệu, người nhận cảnh báo. Cuối cùng 3 dòng cho Sếp.'
updated: '2026-12-27'
---

Từ mục tiêu kinh doanh ra bộ chỉ số, nguồn dữ liệu, bố cục bảng theo dõi và cách cập nhật.

Quy trình team của MKT_Digital. Danh mục ở `Javis/quy-trinh-team.md`.
