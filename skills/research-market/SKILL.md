---
name: research-market
description: "Nghiên cứu thị trường chiều sâu khi bản brief còn mỏng: chân dung khách hàng thật, ngôn ngữ khách dùng, bản đồ 3 đối thủ trở lên kèm khoảng trống thông điệp, và 1 đến 3 insight sản phẩm giải được. Dùng khi agent hoặc người dùng gọi tên market-research, hoặc khi họ nói nghiên cứu thị trường, nghiên cứu đối thủ, phân tích đối thủ, chân dung khách, ICP, insight khách hàng, khảo sát thị trường, market sizing, hoặc trước khi viết positioning và chiến dịch mà chưa có dữ liệu khách. Skill này là cửa vào, nó điều hướng sang customer-research, research-competitive-intelligence, research-competitor-profiling và deep-research rồi hợp nhất kết quả thành một bản tóm tắt dùng được ngay cho copywriting và plan-campaign."
group: "ECC · Research"
origin: javis-patch
status: active
created: 2026-12-27
---

# Nghiên cứu thị trường (market research)

Skill này tồn tại vì một số agent của store gọi tên `research-market` nhưng store không ship kèm.
Nó không làm lại việc của các skill đã có, nó điều phối chúng và hợp nhất kết quả.

## Khi nào dùng

- Agent `ecc-marketing` (Chiến lược gia marketing) gọi `research-market` vì brief thiếu dữ liệu khách hoặc đối thủ.
- Người dùng hỏi về thị trường, đối thủ, chân dung khách trước khi làm positioning hay chiến dịch.
- Cần bằng chứng trước khi viết copy, thay vì đoán ngôn ngữ của khách.

## Điều hướng: gọi skill nào cho việc nào

| Cần gì | Gọi skill |
|---|---|
| Chân dung khách, ICP, ngôn ngữ khách, nỗi đau, lý do mua và lý do rời bỏ | `research-customer` |
| Đối thủ trong một thương vụ cụ thể, battlecard, mẫu thắng thua | `research-competitive-intelligence` |
| Hồ sơ từng đối thủ: định vị, thông điệp, điểm yếu | `research-competitor-profiling` |
| Dữ kiện ngoài internet, số liệu ngành, tin mới, có trích nguồn | `research-deep` |
| Đối thủ đang chạy quảng cáo gì | `ads-competitor` |
| Khách nói gì trên review và cộng đồng | `research-customer-voice`, `sales-review-reputation` |

Gọi tối đa 2 đến 3 skill cho một yêu cầu. Nhiều hơn là lãng phí và trả về một đống rời rạc.

## Quy trình

1. **Chốt câu hỏi phải trả lời.** Một câu, viết ra. Không có câu hỏi thì không có nghiên cứu, chỉ có đọc lan man.
2. **Kiểm brain trước khi ra ngoài.** Tìm trong `wiki/` và `sources/` bằng `javis_wiki` hoặc đọc `wiki/index.md`. Dữ liệu đã chưng cất một lần thì không tìm lại.
3. **Chọn 2 đến 3 skill theo bảng trên** và chạy.
4. **Hợp nhất thành một bản tóm tắt** theo khung Đầu ra bên dưới.
5. **Ghi nguồn cho mọi con số.** Số không nguồn là số đáng ngờ.
6. **Đề xuất chưng cất lên wiki** nếu kết quả còn dùng lại được, nhưng không tự tạo task.

## Đầu ra bắt buộc

```
## Câu hỏi nghiên cứu
<một câu>

## Chân dung khách
- Họ là ai, muốn gì, sợ gì
- Ngôn ngữ họ thật sự dùng (trích nguyên văn 3 đến 5 câu, kèm nguồn)

## Bản đồ đối thủ (tối thiểu 3)
| Đối thủ | Định vị | Thông điệp chính | Điểm yếu | Nguồn |

## Khoảng trống thông điệp
<chỗ chưa ai chiếm, 1 đến 3 ý>

## Insight dùng được (1 đến 3)
<mỗi insight: điều khách tin + điều sản phẩm làm được + câu copy gợi ý>

## Chưa xác minh
<điều đang là giả định, nói thẳng>
```

## Luật cứng

- Phân biệt **thực tế đo được** với **mục tiêu hoặc mong muốn**. Không biến câu nói về tương lai thành khẳng định hiện trạng.
- Không bịa số thị phần, quy mô thị trường hay doanh thu đối thủ. Không tìm được thì ghi "không có dữ liệu công khai".
- Trích nguyên văn ngôn ngữ của khách, đừng diễn giải lại cho hay hơn. Chữ của khách mới là tài sản.
- Mâu thuẫn giữa hai nguồn thì giữ cả hai và nói rõ, không chọn hộ.
- Không dùng ký tự gạch ngang dài.

## Cạm bẫy

- Nghiên cứu xong mà không ai dùng được: thiếu phần insight và câu copy gợi ý.
- Gom 10 đối thủ cho dày trang. Ba đối thủ phân tích sâu giá trị hơn mười đối thủ liệt kê tên.
- Bỏ qua brain, đi thẳng ra web, rồi phát hiện lại điều đã có sẵn trong wiki.
