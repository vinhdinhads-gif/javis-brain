---
type: workflow
name: Rà pháp lý dự án theo giai đoạn
slug: qn-bds-ra-phap-ly
status: active
group: BDS_Project
description: Lập bảng hồ sơ đã có, còn thiếu, hạn và rủi ro, gồm mốc luật mới 01/07/2027.
steps:
- agent: core-re-develop
  task: |
    Tiếp nhận đầu vào sau: {{input}}

    Lập BẢNG RÀ PHÁP LÝ. Giai đoạn hiện tại của dự án và danh sách hồ sơ đang có. Thiếu dữ liệu thì ghi "THIẾU", không bịa số.
- agent: core-legal
  task: |
    BẢNG RÀ PHÁP LÝ hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. Đối chiếu yêu cầu từng giai đoạn, kể cả chuyển tiếp từ 01/07/2027; ghi văn bản và điều khoản, chưa chắc ghi CHƯA XÁC MINH.
- agent: core-re-develop
  task: |
    BẢNG RÀ PHÁP LÝ hiện có:

    {{prev}}

    Giữ nguyên phần trên, thêm phần của bạn ở cuối. Bảng việc bổ sung có người, hạn, điểm chặn và câu cần hỏi luật sư.
  verify_agent: core-critic
  max_retries: 1
updated: '2026-12-28'
---

Lập bảng hồ sơ đã có, còn thiếu, hạn và rủi ro, gồm mốc luật mới 01/07/2027.

Quy trình của Team BDS_Project. Đầu ra là BẢNG RÀ PHÁP LÝ.
