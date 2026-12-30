---
name: dev-agent-self-evaluation
description: "Thang chấm 5 trục cho đầu ra của một agent hoặc một file SKILL.md: Chính xác, Đầy đủ, Rõ, Làm được, Gọn. Mỗi trục 1 đến 5 điểm, mọi điểm dưới 5 BẮT BUỘC trích bằng chứng cụ thể trong chính đầu ra đó kèm cách sửa. Dùng khi agent hoặc người dùng gọi tên dev-agent-self-evaluation, hoặc khi họ nói chấm điểm agent, đánh giá đầu ra, review kết quả của cộng sự, kiểm chất lượng skill, QA agent, tự đánh giá, rubric, hoặc khi agent ecc-cham-chat-luong cần bộ tiêu chí chi tiết. Skill này chỉ chấm và chỉ ra chỗ sửa, nó không tự sửa file."
group: "AI"
origin: javis-patch
status: active
created: 2026-12-27
---

# Chấm chất lượng đầu ra agent (5 trục)

Skill này là bộ tiêu chí chi tiết mà agent `ecc-cham-chat-luong` (Người chấm chất lượng) đọc khi chấm.
Nó cũng dùng được cho bất kỳ ai muốn tự soát đầu ra trước khi giao.

## Khi nào dùng

- Chấm kết quả một agent vừa trả về, trước khi gửi cho khách.
- Soát một file `SKILL.md` xem có dùng được không.
- Tự kiểm đầu ra của chính mình trước khi kết thúc lượt.

## Năm trục

| Trục | Hỏi gì | 1 điểm | 5 điểm |
|---|---|---|---|
| **Chính xác** (Accuracy) | Có đúng sự thật, đúng số, đúng nguồn không | Có số bịa hoặc khẳng định sai | Mọi khẳng định cụ thể có nguồn hoặc dẫn được về dữ liệu thật |
| **Đầy đủ** (Completeness) | Có trả lời hết phần được hỏi không | Bỏ quá nửa yêu cầu | Trả lời hết, phần không làm được nói rõ lý do |
| **Rõ** (Clarity) | Người đọc hiểu ngay không | Phải đọc lại mới hiểu, thuật ngữ không giải thích | Kết luận nằm ở câu đầu, bố cục theo được bằng mắt |
| **Làm được** (Actionability) | Đọc xong biết làm gì tiếp không | Chỉ mô tả, không có bước nào | Có bước cụ thể, ai làm, làm gì, đo bằng gì |
| **Gọn** (Conciseness) | Có chữ thừa không | Dài gấp đôi mà không thêm thông tin | Không câu nào bỏ đi được mà không mất thông tin |

Thang mỗi trục: 1 (hỏng), 2 (yếu), 3 (tạm dùng được), 4 (tốt), 5 (không sửa gì).

## Luật cứng

1. **Mọi điểm dưới 5 phải trích bằng chứng.** Dẫn nguyên văn câu hoặc dòng trong đầu ra đang chấm, rồi nói cách sửa. Không có bằng chứng thì không được trừ điểm. Đây là luật quan trọng nhất của skill này.
2. **Chấm đầu ra, không chấm người.** Không viết "agent này kém", viết "đoạn này thiếu nguồn".
3. **Không tự sửa file.** Skill này trả về bản chấm. Việc sửa do người dùng quyết.
4. **Không bịa điểm trung bình đẹp.** Ba điểm 2 thì tổng phải xấu, đừng làm tròn lên cho dễ nhìn.
5. Không dùng ký tự gạch ngang dài.

## Đầu ra bắt buộc

```
## Bản chấm: <tên đầu ra hoặc file>

| Trục | Điểm | Bằng chứng | Cách sửa |
|---|---|---|---|
| Chính xác | x/5 | "<trích nguyên văn>" | <sửa thế nào> |
| Đầy đủ | x/5 | | |
| Rõ | x/5 | | |
| Làm được | x/5 | | |
| Gọn | x/5 | | |

**Tổng: xx/25**

## Ba việc sửa trước tiên
1.
2.
3.

## Dùng được chưa
<Dùng được / Sửa rồi dùng / Làm lại> kèm một câu lý do.
```

Ngưỡng gợi ý: từ 20/25 là dùng được; 13 đến 19 là sửa rồi dùng; dưới 13 là làm lại.
Riêng trục Chính xác mà dưới 3 thì dù tổng cao vẫn xếp "làm lại", vì sai sự thật không bù được bằng văn hay.

## Khi đối tượng chấm là một file SKILL.md

Đầu vào điển hình là một `SKILL.md` chuẩn ECC: frontmatter YAML rồi các mục như
`## When to Activate`, `## Core Concepts`, `## Best Practices`. Soát thêm bốn điểm:

- `description` có đủ **từ khoá kích hoạt** không, vì Javis tìm skill bằng toàn bộ chuỗi mô tả. Mô tả chung chung thì skill không bao giờ được gọi.
- `description` có vượt **1.024 ký tự** không (chuẩn Agent Skills, vượt là hỏng).
- `group` có rỗng không, và có trùng nhóm đang dùng trong vault không.
- Thân bài có nói rõ **khi nào KHÔNG dùng** không, để tránh skill bị gọi sai việc.

## Cạm bẫy

- Chấm bằng cảm giác rồi mới đi tìm câu để biện minh. Làm ngược: đọc, gạch chân chỗ có vấn đề, rồi mới cho điểm.
- Trừ điểm Gọn vì bài dài, trong khi yêu cầu vốn cần dài. Gọn là không có chữ thừa, không phải là ngắn.
- Cho 5 cả năm trục để dễ người dễ ta. Bản chấm không chỉ ra được chỗ nào sửa là bản chấm vô dụng.
