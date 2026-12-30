# Chuẩn liên kết skill toàn công ty (nháp)

Giả định: tên skill đã đổi theo tiền tố trong `nhap-doi-ten-skill.md`.

## 1. Vai trò từng tầng

| Tầng | Trả lời câu hỏi | Không làm |
| --- | --- | --- |
| Skill | Làm một việc thế nào | Không chia người, không tự chạy bước sau |
| Agent | Ai làm, chọn skill nào | Không chép lại nội dung skill |
| Quy trình | Thứ tự nhiều bước, nhiều agent | Không viết lại cách làm |
| Team | Nhận việc, chia cho agent | |

Skill là **kho kỹ năng chung của công ty**, agent nào cũng dùng được. Danh sách `skills:` của agent là skill hay dùng, không phải giới hạn. Trong phần hướng dẫn mỗi agent thêm câu: "Thiếu kỹ năng trong danh sách thì tìm trong kho chung và nạp đúng skill."

Một skill đạt chuẩn: làm đúng một việc, chạy độc lập được, mô tả đủ để chọn đúng, đầu ra rõ để người khác dùng tiếp.

## 2. Frontmatter chuẩn

```yaml
---
name: video-kich-ban-bds
description: "Làm gì. Dùng khi nào, cụm từ gọi. Không dùng khi nào (chỉ sang skill đúng)."
group: "Video"
metadata:
  version: 1.0.0
  mang: [bds]                  # bds, agency, dao-tao
  input: [plan-media]
  output: [kich-ban-video]
  goi_y_tiep: [ads-chay-chuyen-doi-du-an-bds]
---
```

Javis chọn skill dựa vào `name` và `description`. Các trường trong `metadata` **không tự nối skill**, chúng để người đọc và script kiểm tra. Cái thật sự làm AI chuyển skill là câu chỉ dẫn trong phần markdown.

## 3. Khung markdown chuẩn

1. Vai trò và mục tiêu
2. Khi nào dùng, khi nào không
3. Đầu vào (thiếu thì hỏi hoặc chạy skill nào)
4. Quy trình
5. Quy tắc bắt buộc
6. Đầu ra (mẫu cố định, để skill sau đọc được)
7. Kiểm trước khi giao
8. **Liên kết**

Mục Liên kết là **bước cuối, chỉ gợi ý**:

```markdown
## Liên kết

**Cần có trước:** bảng content đã duyệt. Chưa có thì hỏi Sếp, hoặc đề xuất `plan-lap-media-du-an-bds`.

**Gợi ý bước tiếp:** sau khi giao kết quả, nêu một câu:
"Bước tiếp có thể là chuẩn bị quảng cáo (`ads-chay-chuyen-doi-du-an-bds`)."
Không tự nạp hoặc tự chạy skill đó khi chưa được nhờ.

**Bàn giao:** mã content, nhóm khách, kịch bản, việc còn thiếu.
```

Khi chạy trong quy trình, bỏ câu gợi ý, quy trình đã giữ thứ tự.

## 4. Luật bàn giao

- Đầu ra skill trước phải đúng là đầu vào skill sau, cùng tên trường.
- Một mã xuyên suốt (ví dụ mã content CD01) từ plan, kịch bản, quảng cáo đến lead.
- Gọi skill bằng đúng tên mới, không viết "skill về video".
- Việc đăng bài, chạy tiền, gửi tin: ghi rõ điểm cần người duyệt.

## 5. Chuỗi mẫu: dự án BĐS

| Bước | Skill | Đầu ra bàn giao |
| --- | --- | --- |
| 1 | `research-market` | Chân dung khách, đối thủ |
| 2 | `plan-lap-media-du-an-bds` | Bảng content có mã |
| 3 | `video-kich-ban-bds` | Kịch bản theo mã |
| 4 | `ads-chay-chuyen-doi-du-an-bds` | Chiến dịch, form lead |
| 5 | `sales-lead-triage` | Lead đã phân loại, người phụ trách |
| 6 | `data-performance-report` | Số liệu theo mã, quay lại bước 2 |

`ads-chay-chuyen-doi-du-an-bds` là tên đề xuất, file nháp đổi tên chưa có.

## 6. Cách giữ cho không đứt

Một script đọc toàn bộ frontmatter và báo:

- skill nhắc tên skill không tồn tại (kể cả tên cũ);
- hai skill có mô tả gần trùng, agent dễ chọn nhầm;
- skill thiếu `description` hoặc `group`;
- agent gắn skill đã đổi tên.

Bản đồ liên kết nên do script sinh ra, không ghi tay.
