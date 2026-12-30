---
type: workflow
name: 'Quy trình lớn BĐS: phát triển một dự án'
slug: ql-bds-phat-trien-du-an
status: active
group: BDS_Project
description: 'Từ quỹ đất đến điều kiện bán: chốt vai, pháp lý, thị trường, khả thi, vốn, tiến độ, phản biện và cổng duyệt. Dùng cho dự án công ty đứng tên hoặc tư vấn thuê.'
steps:
- agent: core-re-develop
  task: |
    Tiếp nhận đầu vào sau: {{input}}

    Lập HỒ SƠ PHÁT TRIỂN DỰ ÁN. CHỐT VAI: đứng tên chủ đầu tư hay làm thuê, phạm vi, quyền quyết định, dữ liệu đang có. Thiếu dữ liệu thì ghi "THIẾU", không bịa số.
- agent: core-legal
  task: |
    HỒ SƠ PHÁT TRIỂN DỰ ÁN hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. PHÁP LÝ: đất, quy hoạch, cấp phép, điều kiện bán; điểm chặn, cơ quan cấp, thời gian. Điều chưa tra văn bản gốc ghi CHƯA XÁC MINH.
- agent: core-insight
  task: |
    HỒ SƠ PHÁT TRIỂN DỰ ÁN hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. THỊ TRƯỜNG: ai mua, giá khu vực, đối thủ, tốc độ hấp thụ, kèm nguồn và ngày.
- agent: core-real-estate
  task: |
    HỒ SƠ PHÁT TRIỂN DỰ ÁN hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. BÁN HÀNG: cơ cấu sản phẩm, giá bán khả thi, nhịp mở bán.
- agent: core-finance
  task: |
    HỒ SƠ PHÁT TRIỂN DỰ ÁN hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. VỐN VÀ DÒNG TIỀN: tổng vốn, vốn chủ, vay, thuế, dòng tiền theo mốc, đỉnh thiếu vốn, 3 kịch bản.
- agent: core-operations
  task: |
    HỒ SƠ PHÁT TRIỂN DỰ ÁN hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. TIẾN ĐỘ: mốc, người phụ trách, đường găng, tiêu chí chọn thiết kế và nhà thầu.
- agent: core-advisor
  task: |
    HỒ SƠ PHÁT TRIỂN DỰ ÁN hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. CỐ VẤN: phương án đi tiếp, dừng, hợp tác vốn; đánh đổi của từng phương án.
- agent: core-re-develop
  task: |
    HỒ SƠ PHÁT TRIỂN DỰ ÁN hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. KẾT LUẬN CỔNG DUYỆT: đi, dừng hay bổ sung; điểm chặn nêu trước lợi nhuận; việc Sếp cần duyệt.
  verify_agent: core-critic
  max_retries: 1
updated: '2026-12-28'
---

Từ quỹ đất đến điều kiện bán: chốt vai, pháp lý, thị trường, khả thi, vốn, tiến độ, phản biện và cổng duyệt. Dùng cho dự án công ty đứng tên hoặc tư vấn thuê.

Quy trình của Team BDS_Project. Đầu ra là HỒ SƠ PHÁT TRIỂN DỰ ÁN.

## Quy trình team trong nhóm

- Khả thi nhanh một khu đất hoặc dự án (`qn-bds-kha-thi-nhanh`)
- Rà pháp lý dự án theo giai đoạn (`qn-bds-ra-phap-ly`)
- Theo dõi tiến độ, chi phí và vốn hằng tuần (`qn-bds-tien-do-von`)
