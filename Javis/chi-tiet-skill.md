# Chi tiết từng skill

Tổng: 355 skill, chia theo tiền tố tên mới (file nháp `Javis/nhap-doi-ten-skill.md`, chưa áp dụng). Mỗi file có frontmatter và nội dung đầy đủ.

| Nhóm | Số skill | Dung lượng | File |
| --- | --- | --- | --- |
| ads- | 35 | 110 KB | [ads.md](chi-tiet-skill/ads.md) |
| content- | 22 | 304 KB | [content.md](chi-tiet-skill/content.md) |
| data- | 16 | 202 KB | [data.md](chi-tiet-skill/data.md) |
| design- | 27 | 244 KB | [design.md](chi-tiet-skill/design.md) |
| dev- | 33 | 393 KB | [dev.md](chi-tiet-skill/dev.md) |
| hr- | 2 | 21 KB | [hr.md](chi-tiet-skill/hr.md) |
| javis- | 1 | 18 KB | [javis.md](chi-tiet-skill/javis.md) |
| legal- | 1 | 12 KB | [legal.md](chi-tiet-skill/legal.md) |
| ops- | 13 | 133 KB | [ops.md](chi-tiet-skill/ops.md) |
| plan- | 18 | 216 KB | [plan.md](chi-tiet-skill/plan.md) |
| research- | 13 | 160 KB | [research.md](chi-tiet-skill/research.md) |
| sales- | 53 | 588 KB | [sales.md](chi-tiet-skill/sales.md) |
| seo- | 35 | 474 KB | [seo.md](chi-tiet-skill/seo.md) |
| video- | 66 | 520 KB | [video.md](chi-tiet-skill/video.md) |
| Skill giữ tên, chưa có tiền tố | 20 | 201 KB | [khac.md](chi-tiet-skill/khac.md) |

## Phần 1. Mẫu phân tích đầy đủ (chờ Sếp duyệt)

### content-creative (hiện là `content-creative`)

**Frontmatter gốc:**

````yaml
name: content-creative
description: "When the user wants to generate, iterate, or scale ad creative - headlines, descriptions, primary text, or full ad variations - for any paid advertising platform. Also use when the user mentions 'ad copy variations,' 'ad creative,' 'generate headlines,' 'RSA headlines,' 'bulk ad copy,' 'creative testing,' 'write me some ads,' 'Facebook ad copy,' 'Google ad headlines,' 'LinkedIn ad text,' 'static ads,' 'ad templates,' 'iMessage ad,' 'ChatGPT ad,' 'creative strategy,' 'creative roadmap,' 'creative retro,' 'hook writing,' 'creative review page,' 'motion video ad,' 'faceless video ad,' 'UGC ad,' 'greenscreen ad,' 'TikTok/Reels ad format,' 'Meta ad format tier list,' or 'creative format taxonomy.' Use it to produce or iterate ad copy at scale. Copy avoids AI tells like 'it's not X, it's Y' reveals. For campaign strategy and targeting, see ads. For landing page copy, see copywriting. Test hypotheses must be falsifiable, naming the metric, the comparison, and the expected direction."
metadata:
  version: 2.12.2
````

**Chức năng:** Viết và nhân bản mẫu quảng cáo trả phí: tiêu đề, mô tả, nội dung chính cho Google, Meta, LinkedIn, TikTok, X.

**Công năng:** Ra hàng loạt biến thể đúng giới hạn ký tự, và cải tiến mẫu dựa trên số liệu thật (CTR, chuyển đổi, ROAS). Hợp khi cần test nhiều góc nội dung.

**Tính năng:**

- 4 chế độ: viết từ đầu; cải tiến theo số liệu; làm lô ảnh tĩnh bám nguồn thật; vòng chiến lược sáng tạo (chọn mẫu đáng làm trước khi làm)
- Bảng thông số từng nền tảng
- Xuất CSV đăng hàng loạt, trang duyệt cho khách, báo cáo vòng lặp
- Tự lọc văn kiểu AI, giả thuyết test phải đo được

### ads-paid (hiện là `ads-paid`)

**Frontmatter gốc:**

````yaml
name: ads
description: "Source-grounded paid advertising across Google, Meta, YouTube, LinkedIn, TikTok, Microsoft, Apple, Amazon, Reddit, Pinterest, Snapchat, and X: audits, strategy, budget, math, attribution, tracking, creative, landing pages, experiments, reporting, monitoring, and approved changes."
````

**Chức năng:** Điều phối toàn bộ quảng cáo trả phí đa nền tảng: audit, chiến lược, ngân sách, tracking, sáng tạo, báo cáo.

**Công năng:** Là "nhạc trưởng": nhận yêu cầu rồi chuyển đúng skill ads-* phụ trách. Mọi kết luận phải dẫn được bằng chứng.

**Tính năng:**

- Lệnh `/ads <việc>` chia tới từng skill con
- Bộ tính bằng code (`claude-ads-core`) chấm điểm, chẩn đoán, xuất báo cáo
- Phân biệt số quan sát, chẩn đoán, giả định, chưa xác minh
- Cổng an toàn: thay đổi tài khoản chỉ dừng ở bản nháp nếu chưa đủ điều kiện
- Lưu ý: tên khai trong frontmatter là `ads-tong-quat`, khác tên thư mục; phải sửa khi đổi tên

### content-article-writing (hiện là `content-article-writing`)

**Frontmatter gốc:**

````yaml
name: "content-article-writing"
description: "Write articles, guides, blog posts and newsletters in a distinct voice taken from supplied examples or brand guidance."
group: "ECC · Marketing"
````

**Chức năng:** Viết bài dài (blog, hướng dẫn, bài luận, bản tin) theo đúng giọng của mẫu được đưa.

**Công năng:** Ra bài đọc như người viết, có bằng chứng, không bịa số liệu.

**Tính năng:**

- 5 nguyên tắc viết và danh sách cụm từ sáo cấm dùng
- Quy trình 5 bước, khung riêng cho hướng dẫn, bài quan điểm, bản tin
- Cổng kiểm chất lượng trước khi giao
- Dùng kèm `design-brand-voice` để lấy giọng

### content-community-marketing (hiện là `content-community-marketing`)

**Frontmatter gốc:**

````yaml
name: content-community-marketing
description: "Build and leverage online communities to drive product growth and brand loyalty. Use when the user wants to create a community strategy, grow a Discord or Slack community, manage a forum or subreddit, build brand advocates, increase word-of-mouth, drive community-led growth, engage users post-signup, or turn customers into evangelists. Trigger phrases: \"build a community,\" \"community strategy,\" \"Discord community,\" \"Slack community,\" \"community-led growth,\" \"brand advocates,\" \"user community,\" \"forum strategy,\" \"community engagement,\" \"grow our community,\" \"ambassador program,\" \"community flywheel.\""
metadata:
  version: 2.0.2
````

**Chức năng:** Lập chiến lược và vận hành cộng đồng (Facebook Group, Discord, Slack, Reddit, forum).

**Công năng:** Tăng giữ chân, truyền miệng, biến khách thành người giới thiệu.

**Tính năng:**

- Kịch bản mở cộng đồng từ số 0 và tăng trưởng cộng đồng có sẵn
- Chương trình đại sứ thương hiệu, hỗ trợ qua cộng đồng
- Gợi ý chọn nền tảng, mô hình mở rộng
- Bộ chỉ số sức khỏe cộng đồng

### content-copy-editing (hiện là `content-copy-editing`)

**Frontmatter gốc:**

````yaml
name: content-copy-editing
description: "When the user wants to edit, review, or improve existing marketing copy, or refresh outdated content. Also use when the user mentions 'edit this copy,' 'review my copy,' 'copy feedback,' 'proofread,' 'polish this,' 'make this better,' 'copy sweep,' 'tighten this up,' 'this reads awkwardly,' 'clean up this text,' 'too wordy,' 'sharpen the messaging,' 'refresh this content,' 'update this page,' 'this content is outdated,' or 'content audit,' 'this sounds like AI,' 'AI slop,' 'de-slop this,' or 'make it sound human.' Use this when the user already has copy and wants it improved or refreshed rather than rewritten from scratch. Every edit removes AI tells such as 'it's not X, it's Y' reveals, 'no X, no Y, no Z' lists, and sentences that trail into extra comma clauses. A request to fix one line gets a point edit that changes only that line. For writing new copy, see copywriting."
metadata:
  version: 2.2.1
````

**Chức năng:** Biên tập, soát và làm mới nội dung đã có (không viết mới).

**Công năng:** Bài rõ hơn, thuyết phục hơn, hết mùi AI mà vẫn giữ thông điệp gốc.

**Tính năng:**

- 3 chế độ: dựng lại bản rỗng; khôi phục giọng thật; sửa đúng một điểm
- 7 lượt soát: Rõ ràng, Giọng điệu, "Thì sao", Chứng minh, Cụ thể, Cảm xúc, Gỡ rủi ro
- Chấm điểm bằng hội đồng chuyên gia giả lập
- Checklist, lỗi thường gặp, làm mới bài cũ

