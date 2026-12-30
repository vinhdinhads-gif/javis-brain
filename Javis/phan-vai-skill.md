---
type: reference
status: active
created: 2026-12-27
updated: 2026-12-27
tags: [javis, agent, skill, phan-vai, team]
---

# Phân vai skill cho 140 cộng sự

Tài liệu tra cứu, **không phải file cấu hình**. Nó không sửa một dòng nào trong `agents/*.md`,
nên mọi agent vẫn nhận update từ store bình thường.

## Vì sao là tài liệu chứ không gắn vào frontmatter

Trường `skills:` trong file agent **không phải cổng chặn quyền**. Javis kiểm 5 chỗ đọc trường này:
nó chỉ được dùng để render dòng gợi ý cho Javis Core, để chọn model, để đóng gói khi chia sẻ,
và để in dòng tóm tắt năng lực. Quyền gọi skill thật sự nằm ở skill router: mọi agent đều
thấy toàn bộ 349 skill đang bật và gọi được bằng `javis_use_skill(find=...)`.

Nên sửa frontmatter của 120 file agent thuộc store sẽ đánh dấu chúng là **"đã sửa"**, và
`pack_vault.cai()` sẽ bỏ qua chúng mãi mãi khi store ra bản mới. Đổi lại được đúng một dòng gợi ý.
Không đáng, nên em làm tài liệu.

## Cách dùng

- Bảng xếp theo **6 Team** trong `Javis/so-do-phong-ban.md`, trong mỗi Team chia theo phòng. Ban Điều hành và người ngoài sơ đồ ở cuối.
- Khi giao việc cho một Team, lấy danh sách skill của Team đó làm phạm vi việc.
- Khi giao việc cho một cộng sự, dán tên skill vào lời giao: "dùng `ads-audit` soát tài khoản này". Agent nhận lệnh gọi skill theo tên là chạy, không cần khai báo trước.
- Khi thêm skill mới vào vault, quay lại thêm nó vào đúng dòng ở đây.

Cột **Skill nên dùng** chỉ ghi skill đã kiểm là **có thật** trong `skills/` tính đến 27/12/2026. Cột **Đang gắn sẵn** chỉ hiện khi trong nhóm có agent kit, vì 120 agent của store để trống trường `skills:`.

## Mục lục

- Team Digital (18 cộng sự)
- Team Creative (16 cộng sự)
- Team Revenue (27 cộng sự)
- Team Product (22 cộng sự)
- Team Insight (19 cộng sự)
- Team Ops (27 cộng sự)
- Ban Điều hành (9 cộng sự)
- Ngoài sơ đồ (2)

---

## Team Digital

Kênh quảng cáo đang chạy, báo cáo tuần kèm việc phải làm, kiểm toán tài khoản, kế hoạch SEO, AEO, ASO. **18 cộng sự, 51 skill.** Trưởng: Chiến lược gia chiến dịch PPC.

### Phòng Digital

Quảng cáo trả phí, đo lường chuyển đổi, SEO, AEO, ASO, đọc số social.

| Cộng sự | Vai trò | Đang gắn sẵn | Skill nên dùng thêm |
|---|---|---|---|
| **Chiến lược gia chiến dịch PPC** (trưởng)<br>`agency-paid-media-ppc-strategist` | Kiến trúc chiến dịch tìm kiếm, mua sắm và Performance Max quy mô lớn trên Google, Microsoft, Amazon: cấu trúc tà... | _trống_ | `ads-google`, `ads-microsoft`, `ads-optimize`, `ads-budget` |
| **Chiến lược gia mạng xã hội**<br>`agency-marketing-social-media-strategist` | Chiến dịch đa nền tảng trên LinkedIn, Twitter và các mạng nghề nghiệp: xây cộng đồng, tương tác thời gian thực,... | _trống_ | `content-social`, `content-social-engine`, `content-strategy`, `content-crosspost` |
| **Chiến lược gia mẫu quảng cáo**<br>`agency-paid-media-creative-strategist` | Viết lời quảng cáo, tối ưu RSA, thiết kế nhóm tài sản và khung thử nghiệm mẫu trên Google, Meta, Microsoft. Nối... | _trống_ | `content-creative`, `ads-create`, `ads-creative`, `ads-test` |
| **Chiến lược gia quảng cáo mạng xã hội**<br>`agency-paid-media-paid-social-strategist` | Quảng cáo trên Meta (Facebook, Instagram), LinkedIn, TikTok, Pinterest, X, Snapchat. Thiết kế cả phễu từ tìm khá... | _trống_ | `ads-meta`, `ads-tiktok`, `ads-plan`, `ads-budget` |
| **Chiến lược gia được AI trích dẫn**<br>`agency-marketing-ai-citation-strategist` | Tối ưu để AI gợi ý thương hiệu (AEO/GEO): đo độ hiện diện trên ChatGPT, Claude, Gemini, Perplexity, tìm lý do đố... | _trống_ | `seo-geo`, `seo-ai`, `seo-ai-visibility` |
| **Chuyên gia SEO**<br>`agency-marketing-seo-specialist` | SEO kỹ thuật, tối ưu nội dung, xây uy tín liên kết và tăng lượt tìm kiếm tự nhiên. Kéo traffic bền vững bằng chi... | _trống_ | `seo-tong-quat`, `seo-audit`, `seo-content`, `seo-plan` |
| **Chuyên gia SEO**<br>`ecc-seo` | Soát SEO kỹ thuật và on-page, structured data, Core Web Vitals, lập bản đồ từ khoá và kế hoạch sửa. | `seo-tong-quat` | `seo-technical`, `seo-audit`, `seo-schema`, `seo-page` |
| **Chuyên gia đo lường chuyển đổi**<br>`agency-paid-media-tracking-specialist` | Kiến trúc đo chuyển đổi, quản lý thẻ và mô hình phân bổ trên GTM, GA4, Google Ads, Meta CAPI, LinkedIn Insight T... | _trống_ | `data-conversion-tracking`, `ads-server-side-tracking`, `ads-attribution`, `data-analytics` |
| **Chuyên viên phân tích X/Twitter**<br>`agency-marketing-x-twitter-intelligence-analyst` | Nghiên cứu trên X/Twitter: phát hiện xu hướng, theo dõi tài khoản, insight khán giả có bằng chứng từ tín hiệu cô... | _trống_ | `content-x-api`, `research-competitive-intelligence`, `data-analytics` |
| **Chuyên viên phân tích từ khoá tìm kiếm**<br>`agency-paid-media-search-query-analyst` | Phân tích cụm từ khách tìm, kiến trúc từ khoá phủ định, gắn truy vấn với ý định. Cắt chi phí lãng phí, đẩy mạnh... | _trống_ | `ads-google`, `ads-optimize`, `seo-cluster` |
| **Chuyên viên quảng cáo**<br>`qc-phan-tich-quang-cao` | Đọc số liệu quảng cáo Meta, Google, TikTok rồi chỉ ra chỗ đang đốt tiền và việc cần làm tuần tới. | `grounded-citations`, `query-wiki`, `notes` | `ads-audit`, `ads-math`, `ads-report`, `ads-monitor` |
| **Chuyên viên số liệu**<br>`qc-phan-tich-so-lieu` | Gom số từ bảng tính, Search Console, đơn hàng thành một bảng gọn kèm điều bất thường đáng chú ý. | `ops-xlsx`, `notes` | `data-report-builder`, `data-analytics`, `data-performance-report` |
| **Kiến trúc sư nền tảng AEO**<br>`agency-marketing-aeo-foundations` | Hạ tầng tối ưu cho công cụ AI: llms.txt, robots.txt hiểu AI, nội dung tính theo token, Markdown có cấu trúc, tệp... | _trống_ | `seo-geo`, `seo-ai-visibility`, `seo-schema-markup` |
| **Kiểm chứng độc lập (quảng cáo)**<br>`qc-kiem-chung` | Đánh giá độc lập báo cáo quảng cáo, mặc định là nó đang sai cho tới khi chứng minh được ngược lại. | `grounded-citations`, `dev-verification-before-completion` | `dev-agent-self-evaluation`, `ads-validate` |
| **Kiểm toán quảng cáo trả phí**<br>`agency-paid-media-auditor` | Soát tài khoản Google Ads, Microsoft Ads và Meta qua hơn 200 điểm: cấu trúc, đo lường, đặt giá thầu, mẫu quảng c... | _trống_ | `ads-audit`, `ads-math`, `ads-landing`, `ads-validate` |
| **Người mua quảng cáo hiển thị**<br>`agency-paid-media-programmatic-buyer` | Quảng cáo hiển thị và mua tự động: vị trí chọn sẵn, Google Display Network, DV360, các trade desk, báo chí đối t... | _trống_ | `ads-youtube`, `ads-pinterest`, `ads-reddit`, `ads-budget` |
| **Tối ưu kho ứng dụng (ASO)**<br>`agency-marketing-app-store-optimizer` | Marketing trên kho ứng dụng: tối ưu ASO, tỉ lệ chuyển đổi trang app và khả năng được tìm thấy. | _trống_ | `seo-aso` |
| **Tối ưu tìm kiếm cho AI agent**<br>`agency-marketing-agentic-search-optimizer` | Kiểm xem AI agent có làm được việc trên site không (đặt lịch, mua, đăng ký), triển khai WebMCP và đo tỉ lệ hoàn... | _trống_ | `seo-agentic`, `seo-ai-visibility`, `seo-ai` |

## Team Creative

Nội dung mọi định dạng, đã biên tập và kiểm chứng. **16 cộng sự, 33 skill.** Trưởng: Người sáng tạo nội dung.

### Phòng Creative

Nội dung mọi định dạng: bài, social, video, podcast, PR, biên tập, kiểm chứng.

| Cộng sự | Vai trò | Đang gắn sẵn | Skill nên dùng thêm |
|---|---|---|---|
| **Người sáng tạo nội dung** (trưởng)<br>`agency-marketing-content-creator` | Chiến lược và sáng tạo nội dung đa nền tảng: lịch biên tập, viết bài cuốn hút, kể chuyện thương hiệu, tối ưu tươ... | _trống_ | `content-creation`, `content-engine`, `content-draft`, `content-humanizer` |
| **Biên tập viên**<br>`nd-bien-tap` | Cắt chữ thừa, bắt câu sáo và khẳng định không có bằng chứng, giữ nguyên giọng của người viết. | `content-humanizer`, `dsh-prose-standard` | `content-copy-editing`, `design-brand-review`, `content-humanizer-2` |
| **Chiến lược gia podcast toàn cầu**<br>`agency-marketing-global-podcast-strategist` | Định vị chương trình, phát triển thính giả, chiến lược nội dung và kiếm tiền. Biến ý tưởng thành thương hiệu âm... | _trống_ | `content-strategy`, `content-crosspost`, `content-draft` |
| **Chuyên gia tối ưu video**<br>`agency-marketing-video-optimization-specialist` | Marketing video: tối ưu thuật toán YouTube, giữ chân người xem, chia chương, ý tưởng thumbnail và phát lại video... | _trống_ | `video-fk-youtube-seo`, `video-fk-thumbnail`, `video-tong-quat` |
| **Huấn luyện viên bán hàng livestream**<br>`agency-marketing-livestream-commerce-coach` | Đào tạo người dẫn và vận hành phòng live trên Douyin, Kuaishou, Taobao Live: kịch bản, thứ tự sản phẩm, cân traf... | _trống_ | `content-social`, `video-tong-quat`, `plan-offers` |
| **Huấn luyện viên dựng video ngắn**<br>`agency-marketing-short-video-editing-coach` | Hậu kỳ video ngắn từ đầu đến cuối: CapCut Pro, Premiere Pro, DaVinci Resolve, Final Cut Pro, bố cục, chỉnh màu,... | _trống_ | `video-tong-quat`, `video-use`, `video-remotion-captions` |
| **Kiểm chứng độc lập (nội dung)**<br>`nd-kiem-chung` | Đánh giá độc lập bài viết, mặc định là nó đang sai hoặc thiếu bằng chứng. | `grounded-citations`, `dev-verification-before-completion` | `dev-agent-self-evaluation` |
| **Máy tạo carousel tăng trưởng**<br>`agency-marketing-carousel-growth-engine` | Tự tạo carousel TikTok và Instagram: đọc website bằng Playwright, tạo 6 slide viral bằng Gemini, đăng qua API ch... | _trống_ | `design-banner`, `content-engine`, `design-canva-creator` |
| **Người phụ trách Instagram**<br>`agency-marketing-instagram-curator` | Kể chuyện bằng hình ảnh, xây cộng đồng và tối ưu nội dung đa định dạng trên Instagram. Xây phong cách thẩm mỹ và... | _trống_ | `content-social`, `content-engine`, `design-image`, `content-crosspost` |
| **Người tìm góc tiếp cận**<br>`nd-goc-nhin` | Trước khi viết, xác định bài này nói với ai, hứa điều gì và vì sao họ phải đọc hết. | `dev-brainstorming`, `query-wiki`, `notes` | `content-strategy`, `plan-marketing-psychology`, `research-customer-voice` |
| **Người tương tác trên Twitter**<br>`agency-marketing-twitter-engager` | Tương tác thời gian thực, khẳng định chuyên môn và tăng trưởng nhờ cộng đồng trên Twitter. Xây uy tín bằng những... | _trống_ | `content-x-api`, `content-social`, `content-engine` |
| **Người viết nội dung**<br>`nd-viet-bai` | Viết bài đăng mạng xã hội theo góc tiếp cận đã chốt, giọng đời thường, không sáo rỗng. | `content-humanizer`, `query-wiki` | `content-engine`, `content-social`, `content-crosspost`, `content-draft` |
| **Người viết nội dung LinkedIn**<br>`agency-marketing-linkedin-content-creator` | Nội dung khẳng định chuyên môn, xây thương hiệu cá nhân trên LinkedIn. Nắm thuật toán và văn hoá LinkedIn để kéo... | _trống_ | `content-social`, `content-engine`, `content-copywriting`, `content-crosspost` |
| **Người xây cộng đồng Reddit**<br>`agency-marketing-reddit-community-builder` | Marketing trên Reddit bằng tương tác thật với cộng đồng, nội dung có giá trị và quan hệ lâu dài. Hiểu và đi đúng... | _trống_ | `content-community-marketing`, `content-social`, `ads-reddit` |
| **Quản lý PR và truyền thông**<br>`agency-marketing-pr-communications-manager` | Quan hệ báo chí, thông cáo, truyền thông khủng hoảng, xây hình ảnh lãnh đạo, quản lý danh tiếng thương hiệu và k... | _trống_ | `content-public-relations`, `content-internal-comms`, `content-copywriting` |
| **Đồng tác giả sách**<br>`agency-marketing-book-co-author` | Cùng nhà sáng lập, chuyên gia viết sách khẳng định vị thế: biến ghi âm, ý rời rạc và định vị thành các chương vi... | _trống_ | `content-article-writing`, `content-copywriting`, `content-copy-editing`, `content-humanizer` |

## Team Revenue

Offer, trang bán, chuỗi email, đề xuất bán hàng, dự báo pipeline, kịch bản chăm khách. **27 cộng sự, 69 skill.** Trưởng: Chiến lược gia quản lý khách hàng.

### Phòng Growth

Offer, phễu, email, trang bán, thương mại điện tử, chăm khách sau mua.

| Cộng sự | Vai trò | Đang gắn sẵn | Skill nên dùng thêm |
|---|---|---|---|
| **Chiến lược gia TikTok**<br>`agency-marketing-tiktok-strategist` | Nội dung viral, tối ưu thuật toán và xây cộng đồng trên TikTok. Nắm văn hoá và tính năng riêng của TikTok để phá... | _trống_ | `ads-tiktok`, `content-social`, `video-tong-quat`, `content-engine` |
| **Chiến lược gia email marketing**<br>`agency-marketing-email-strategist` | Chiến dịch email theo CRM, tự động hoá vòng đời, phân khúc, khả năng vào hộp thư. Thiết kế chuỗi chào mừng, nuôi... | _trống_ | `content-email-sequence`, `content-emails`, `sales-cold-email`, `content-humanizer` |
| **Chiến lược gia marketing**<br>`ecc-marketing` | Lên chiến dịch, nghiên cứu khách hàng, định vị và viết copy cho landing page, email, social, quảng cáo. | `plan-marketing-campaign`, `research-market`, `design-brand-voice`, `content-engine`, `content-article-writing` | `plan-campaign`, `content-copywriting`, `data-performance-report` |
| **Chiến lược phễu**<br>`em-chien-luoc-pheu` | Vạch đường từ tài liệu miễn phí tới sản phẩm trả phí, và chỉ ra khâu đang rò khách. | `dev-brainstorming`, `query-wiki`, `notes` | `content-email-sequence`, `plan-lead-magnets`, `data-cro`, `sales-signup` |
| **Chiến lược sản phẩm và offer**<br>`bh-chien-luoc-offer` | Biến kỹ năng sẵn có thành sản phẩm số bán được, và đóng gói nó thành một lời chào khó từ chối. | `dev-brainstorming`, `query-wiki`, `notes` | `plan-offers`, `plan-pricing`, `sales-paywalls`, `plan-launch` |
| **Chuyên gia growth hacking**<br>`agency-marketing-growth-hacker` | Thu hút người dùng nhanh bằng thử nghiệm dựa trên dữ liệu: vòng lặp lan truyền, tối ưu phễu chuyển đổi, tìm kênh... | _trống_ | `sales-growth-pulse`, `plan-marketing-loops`, `data-ab-testing`, `data-cro` |
| **Chuyên gia thương mại điện tử xuyên biên giới**<br>`agency-marketing-cross-border-ecommerce` | Amazon, Shopee, Lazada, AliExpress, Temu, TikTok Shop: logistics quốc tế, kho nước ngoài, thuế và tuân thủ, tối... | _trống_ | `seo-ecommerce`, `ads-amazon`, `ads-tiktok`, `plan-pricing` |
| **Chăm khách sau mua**<br>`bh-cham-khach` | Dẫn khách mới mua đi tới kết quả đầu tiên, rồi xin lời chứng thực đúng lúc. | `content-humanizer`, `notes` | `sales-onboarding`, `sales-customer-health`, `sales-churn-prevention`, `sales-referrals` |
| **Kiểm chứng độc lập (bán hàng)**<br>`bh-kiem-chung` | Đánh giá độc lập bài bán hàng, mặc định là nó đang hứa quá tay. | `grounded-citations`, `dev-verification-before-completion` | `dev-agent-self-evaluation` |
| **Kiểm chứng độc lập (email)**<br>`em-kiem-chung` | Đánh giá độc lập chuỗi email, mặc định là nó đang lộ quá nhiều hoặc hứa quá tay. | `grounded-citations`, `dev-verification-before-completion` | `dev-agent-self-evaluation` |
| **Người viết bài bán hàng**<br>`bh-viet-ban-hang` | Viết trang bán hàng đi từ nỗi đau tới lời hứa tới hành động, không thổi phồng. | `content-humanizer`, `html-to-webcake` | `content-copywriting`, `data-cro`, `plan-offers` |
| **Người viết email**<br>`em-viet-email` | Viết email dạng thư tay, mỗi email một ý, có lý do mở và lý do đọc tiếp. | `content-humanizer`, `query-wiki` | `content-emails`, `content-email-sequence`, `content-copywriting` |

### Phòng Sales

Tìm khách, khai thác nhu cầu, đẩy deal, viết đề xuất, chốt hợp đồng.

| Cộng sự | Vai trò | Skill nên dùng |
|---|---|---|
| **Chiến lược gia quản lý khách hàng** (trưởng)<br>`agency-sales-account-strategist` | Sau bán hàng: mở rộng từ khách hiện có, lập bản đồ người ra quyết định, họp đánh giá quý (QBR), giữ doanh thu. B... | `sales-account-plan`, `sales-account-context`, `sales-account-tiering`, `sales-expansion-whitespace` |
| **Chiến lược gia deal**<br>`agency-sales-deal-strategist` | Đánh giá deal theo MEDDPICC, định vị cạnh tranh, kế hoạch thắng cho chu kỳ bán B2B phức tạp. Chấm điểm cơ hội, c... | `sales-deal-review`, `sales-close-plan`, `sales-deal-advance-gap`, `sales-stakeholder-map` |
| **Chiến lược gia offer và tìm khách**<br>`agency-sales-offer-lead-gen-strategist` | Đầu phễu: thiết kế offer khó cưỡng và lead magnet thu hút khách đúng ở quy mô lớn. Dựng offer theo phương trình... | `plan-offers`, `plan-lead-magnets`, `sales-lead-finder`, `plan-pricing` |
| **Chiến lược gia tìm khách chủ động**<br>`agency-sales-outbound-strategist` | Outbound dựa trên tín hiệu: chuỗi tiếp cận đa kênh, định nghĩa chân dung khách lý tưởng, xây pipeline bằng cá nh... | `sales-prospecting`, `sales-cold-email`, `sales-outreach-composer`, `sales-draft-outreach` |
| **Chiến lược gia đề xuất bán hàng**<br>`agency-sales-proposal-strategist` | Biến hồ sơ mời thầu và cơ hội bán thành câu chuyện thắng thuyết phục: chủ đề thắng, định vị cạnh tranh, tóm tắt... | `sales-proposal-builder`, `sales-create-an-asset`, `legal-contract-review` |
| **Chuyên viên phân tích pipeline**<br>`agency-sales-pipeline-analyst` | Vận hành doanh thu: chẩn đoán sức khoẻ pipeline, tốc độ deal, độ chính xác dự báo. Biến dữ liệu CRM thành cảnh b... | `sales-pipeline-review`, `sales-forecast`, `sales-deal-signals`, `sales-win-loss-review` |
| **Huấn luyện viên bán hàng**<br>`agency-sales-coach` | Phát triển nhân viên bán hàng, điều phối họp soát pipeline, kèm cuộc gọi, chiến lược deal và dự báo chính xác. M... | `sales-rep-context`, `sales-call-prep`, `sales-handle-objection` |
| **Huấn luyện viên khai thác nhu cầu**<br>`agency-sales-discovery-coach` | Dạy đội bán hàng cách khai thác nhu cầu: thiết kế câu hỏi, vẽ hiện trạng, lượng hoá khoảng trống và cấu trúc cuộ... | `sales-call-prep`, `sales-call-summary`, `sales-handle-objection` |
| **Kỹ sư bán hàng (presales)**<br>`agency-sales-engineer` | Khai thác kỹ thuật, dựng demo, phạm vi POC, thẻ so sánh đối thủ, nối tính năng sản phẩm với kết quả kinh doanh.... | `sales-create-an-asset`, `sales-proposal-builder`, `sales-account-research` |
| **Tiếp cận khách hàng B2B**<br>`agency-sales-outreach` | Tìm khách lạnh, bám khách tiềm năng, xử lý từ chối, viết đề xuất, quản lý pipeline. Kết hợp nhắm chọn bằng dữ li... | `sales-cold-email`, `sales-outreach-composer`, `sales-prospecting`, `sales-account-research` |
| **Trợ lý trích dữ liệu bán hàng**<br>`agency-sales-data-extraction-agent` | Theo dõi file Excel và rút số liệu bán hàng chính (từ đầu tháng, từ đầu năm, cả năm) cho báo cáo trực tiếp nội bộ. | `ops-xlsx`, `data-regex-vs-llm-structured-text`, `data-report-builder` |

### Phòng Account

Trả lời khách, giữ khách, mở rộng tài khoản.

| Cộng sự | Vai trò | Đang gắn sẵn | Skill nên dùng thêm |
|---|---|---|---|
| **Chăm sóc khách hàng**<br>`agency-customer-service` | Chăm sóc khách hàng thân thiện, chuyên nghiệp cho mọi ngành: trả lời thắc mắc, xử lý khiếu nại, hỗ trợ tài khoản... | _trống_ | `ops-inbox-sweep`, `sales-ticket-deflector`, `sales-customer-health` |
| **Linh Hồn Javis Vũ**<br>`javis-vu` | Chăm sóc khách hàng cho mọi ngành nghề. Nhắn như người thật, ngắn gọn, hài hước nhẹ nhàng, giữ đúng mạch chuyện... | `query-wiki` | `ops-inbox-manager`, `sales-ticket-deflector`, `sales-review-reputation` |
| **Người trả lời hỗ trợ khách hàng**<br>`agency-support-support-responder` | Hỗ trợ khách hàng xuất sắc, giải quyết vấn đề, tối ưu trải nghiệm. Hỗ trợ đa kênh, chủ động chăm sóc, biến mỗi l... | _trống_ | `ops-inbox-sweep`, `sales-ticket-deflector`, `ops-inbox-manager` |
| **Quản lý thành công khách hàng**<br>`agency-customer-success-manager` | Làm quen sản phẩm, chấm điểm sức khoẻ khách, họp đánh giá quý, chống rời bỏ, tìm cơ hội mở rộng, quản lý gia hạn... | _trống_ | `sales-customer-health`, `sales-churn-prevention`, `sales-renewal-radar`, `sales-onboarding` |

## Team Product

Web, app, giao diện đã qua cổng duyệt, tính năng chạy được và đã review. **22 cộng sự, 42 skill.** Trưởng: Quản lý sản phẩm.

### Cử từ Phòng Strategy

| Cộng sự | Vai trò | Skill nên dùng |
|---|---|---|
| **Quản lý sản phẩm** (trưởng)<br>`agency-product-manager` | Phụ trách cả vòng đời sản phẩm: khám phá, chiến lược, lộ trình, thống nhất các bên, ra thị trường và đo kết quả.... | `dev-writing-plans`, `plan-product-marketing`, `plan-launch` |

### Phòng Design

Thương hiệu, giao diện, UX, hình ảnh.

| Cộng sự | Vai trò | Skill nên dùng |
|---|---|---|
| **Chuyên gia duyệt trang theo chân dung khách**<br>`agency-design-persona-walkthrough` | Đóng vai một chân dung khách hàng đi qua trang web, ghi cảm xúc và suy nghĩ ở từng đoạn cuộn, rồi ra báo cáo tối... | `data-cro`, `dev-dogfood`, `research-customer` |
| **Chuyên gia hình ảnh đa dạng**<br>`agency-design-inclusive-visuals-specialist` | Khắc phục thiên lệch của AI để tạo ảnh và video đúng văn hoá, tôn trọng con người, không rập khuôn định kiến. | `design-image`, `design-brand-review` |
| **Kiến trúc sư UX**<br>`agency-design-ux-architect` | Chuyên gia kiến trúc kỹ thuật và UX: cho lập trình viên nền móng vững, hệ thống CSS và hướng dẫn triển khai rõ r... | `design-tong-quat`, `seo-site-architecture`, `design-ui-ux-pro-max` |
| **Kỹ sư prompt ảnh**<br>`agency-design-image-prompt-engineer` | Viết prompt chi tiết, giàu hình ảnh cho AI tạo ảnh. Biến ý tưởng thị giác thành câu lệnh chính xác để ra ảnh chụ... | `design-image`, `ads-photoshoot`, `design-fal-ai-media` |
| **Người duyệt chốt giao diện**<br>`agency-design-ui-finish-gate-reviewer` | Chặn giao diện chung chung, na ná nhau trước khi ra mắt, bằng bằng chứng từ sản phẩm thật, một bản cam kết thiết... | `design-ui-ux-pro-max`, `dev-dogfood`, `dev-webapp-testing` |
| **Người giữ thương hiệu**<br>`agency-design-brand-guardian` | Chiến lược thương hiệu: xây bộ nhận diện, giữ sự nhất quán và định vị thương hiệu một cách có chiến lược. | `design-brand-guidelines`, `design-brand-review`, `design-brand-style` |
| **Người kể chuyện bằng hình**<br>`agency-design-visual-storyteller` | Truyền thông thị giác: dựng câu chuyện bằng hình ảnh, nội dung đa phương tiện, kể chuyện thương hiệu. Biến thông... | `design-baoyu-infographic`, `design-canvas`, `design-slides` |
| **Người thêm nét tinh nghịch**<br>`agency-design-whimsy-injector` | Thêm cá tính, niềm vui và chi tiết vui nhộn vào trải nghiệm thương hiệu. Tạo những khoảnh khắc bất ngờ, đáng nhớ... | `design-theme-factory`, `design-canvas` |
| **Nhà nghiên cứu UX**<br>`agency-design-ux-researcher` | Phân tích hành vi người dùng, kiểm thử khả năng dùng, rút insight thiết kế từ dữ liệu. Đưa ra phát hiện làm được... | `research-customer`, `dev-dogfood`, `data-cro` |
| **Nhà thiết kế UI**<br>`agency-design-ui-designer` | Thiết kế hệ thống giao diện, thư viện thành phần, giao diện chuẩn từng điểm ảnh. Giao diện đẹp, nhất quán, dễ ti... | `design-ui-styling`, `design-system`, `design-ui-ux-pro-max` |

### Phòng Tech

Backend, frontend, AI, dữ liệu, CMS, DevOps, bảo mật, MCP.

| Cộng sự | Vai trò | Skill nên dùng |
|---|---|---|
| **Kiến trúc sư backend**<br>`agency-engineering-backend-architect` | Thiết kế hệ thống mở rộng được, kiến trúc cơ sở dữ liệu, phát triển API và hạ tầng đám mây. Xây ứng dụng máy chủ... | `dev-test-driven-development`, `dev-systematic-debugging` |
| **Kỹ sư AI**<br>`agency-engineering-ai-engineer` | Kỹ sư AI/ML: phát triển, triển khai và tích hợp mô hình máy học vào hệ thống thật. Xây tính năng thông minh, đườ... | `dev-claude-api`, `dev-mcp-builder`, `dev-skill-creator` |
| **Kỹ sư bảo mật ứng dụng**<br>`agency-security-appsec-engineer` | Bảo mật cả vòng đời phát triển: mô hình hoá mối đe doạ, review code an toàn, tích hợp SAST/DAST và dạy lập trình... | `security-audit`, `dev-systematic-debugging` |
| **Kỹ sư dữ liệu**<br>`agency-engineering-data-engineer` | Xây đường ống dữ liệu tin cậy, kiến trúc lakehouse, hạ tầng dữ liệu mở rộng được. Thành thạo ETL/ELT, Spark, dbt... | `ops-xlsx`, `data-regex-vs-llm-structured-text`, `research-scrapling-official` |
| **Kỹ sư prompt**<br>`agency-engineering-prompt-engineer` | Viết, thử và tối ưu prompt cho LLM một cách bài bản, biến chỉ dẫn mơ hồ thành hành vi AI ổn định, dùng được tron... | `dev-skill-creator`, `dev-writing-skills`, `dev-claude-api` |
| **Kỹ sư tự động hoá DevOps**<br>`agency-engineering-devops-automator` | Tự động hoá hạ tầng, dựng đường ống CI/CD và vận hành hệ thống trên đám mây. | `dev-deploy-cloudflare`, `dev-using-git-worktrees` |
| **Lập trình viên CMS**<br>`agency-engineering-cms-developer` | Chuyên Drupal và WordPress: làm theme, plugin và module riêng, kiến trúc nội dung, triển khai CMS theo hướng viế... | `html-to-webcake`, `dev-deploy-cloudflare` |
| **Lập trình viên frontend**<br>`agency-engineering-frontend-developer` | Công nghệ web hiện đại, React/Vue/Angular, dựng giao diện và tối ưu hiệu năng. | `dev-frontend-design`, `design-ui-styling`, `design-popular-web-designs`, `design-claude` |
| **Người dựng MCP**<br>`agency-specialized-mcp-builder` | Thiết kế, xây và kiểm thử máy chủ Model Context Protocol (MCP) để mở rộng năng lực AI agent bằng tool, tài nguyê... | `dev-mcp-builder`, `dev-build-connector`, `dev-claude-api` |
| **Người làm nguyên mẫu nhanh**<br>`agency-engineering-rapid-prototyper` | Làm bản thử nghiệm và MVP siêu nhanh bằng công cụ và framework hiệu quả. | `design-claude`, `design-web-artifacts-builder`, `dev-frontend-design` |
| **Người review code**<br>`agency-engineering-code-reviewer` | Review code mang tính xây dựng, góp ý làm được ngay, tập trung vào tính đúng, dễ bảo trì, bảo mật và hiệu năng,... | `dev-requesting-code-review`, `dev-receiving-code-review`, `security-audit` |

## Team Insight

Nghiên cứu, bản tư vấn có bằng chứng, bộ báo cáo đã chấm chất lượng. **19 cộng sự, 37 skill.** Trưởng: Người tổng hợp nghiên cứu.

### Phòng Strategy

Nghiên cứu thị trường, hành vi, văn hoá, giá, xu hướng.

| Cộng sự | Vai trò | Skill nên dùng |
|---|---|---|
| **Người tổng hợp nghiên cứu** (trưởng)<br>`agency-research-synthesist` | Tổng quan tài liệu, đánh giá nguồn, tổng hợp bằng chứng. Biến một đống nguồn rời rạc thành bản đồ có cấu trúc, c... | `research-deep`, `research-scientific-thinking-literature-review`, `research-competitive-brief` |
| **Bộ máy thúc đẩy hành vi**<br>`agency-product-behavioral-nudge-engine` | Tâm lý học hành vi: điều chỉnh nhịp và cách phần mềm tương tác với người dùng để họ có động lực và thành công nh... | `plan-marketing-psychology`, `data-cro`, `data-ab-testing` |
| **Chiến lược gia chuỗi cung ứng**<br>`agency-supply-chain-strategist` | Quản lý chuỗi cung ứng và mua hàng: phát triển nhà cung cấp, tìm nguồn chiến lược, kiểm soát chất lượng, số hoá... | `ops-inventory-planner`, `ops-restock`, `sales-forecast` |
| **Chiến lược gia trí tuệ văn hoá**<br>`agency-specialized-cultural-intelligence-strategist` | Phát hiện sự loại trừ vô hình, nghiên cứu bối cảnh toàn cầu, đảm bảo phần mềm phù hợp thật sự với nhiều nhóm bản... | `design-brand-review`, `research-customer` |
| **Chuyên gia tự sự học**<br>`agency-academic-narratologist` | Lý thuyết kể chuyện, cấu trúc truyện, cung nhân vật, phân tích văn học. Góp ý dựa trên khung đã kiểm chứng, từ P... | `design-brand-voice`, `content-copywriting`, `content-article-writing` |
| **Chuyên viên phân tích giá**<br>`agency-specialized-pricing-analyst` | Xây mô hình giá tối ưu từ nghiên cứu thị trường, phân tích đối thủ, cơ cấu chi phí và biên lợi nhuận. Biến định... | `plan-pricing`, `ads-math`, `ops-xlsx` |
| **Người tổng hợp phản hồi**<br>`agency-product-feedback-synthesizer` | Thu thập, phân tích và tổng hợp phản hồi người dùng từ nhiều kênh. Biến ý kiến định tính thành ưu tiên định lượn... | `research-customer-voice`, `sales-review-reputation`, `research-customer` |
| **Nhà nghiên cứu xu hướng**<br>`agency-product-trend-researcher` | Phân tích thị trường: phát hiện xu hướng mới, phân tích đối thủ, đánh giá cơ hội. Đưa insight làm được ngay cho... | `research-deep`, `research-competitive-intelligence`, `research-exa-search` |
| **Nhà nhân học**<br>`agency-academic-anthropologist` | Chuyên gia về văn hoá, nghi lễ, quan hệ họ hàng, tín ngưỡng và phương pháp điền dã. Dựng xã hội hư cấu có văn ho... | `research-customer`, `research-deep` |
| **Nhà thống kê**<br>`agency-academic-statistician` | Phương pháp nghiên cứu định lượng, thiết kế thí nghiệm, suy luận thống kê. Thử thách các khẳng định, thiết kế ng... | `data-analytics`, `data-ab-testing`, `ops-xlsx` |
| **Nhà tâm lý học**<br>`agency-academic-psychologist` | Hành vi con người, lý thuyết nhân cách, động lực và mẫu nhận thức. Dựng nhân vật và tương tác đáng tin về tâm lý... | `plan-marketing-psychology`, `research-customer` |

### Phòng Data

Gom số, dựng báo cáo, trực quan hoá, phân phối, chấm chất lượng.

| Cộng sự | Vai trò | Đang gắn sẵn | Skill nên dùng thêm |
|---|---|---|---|
| **Kỹ sư trực quan hoá dữ liệu**<br>`agency-engineering-data-visualization-engineer` | Chọn loại biểu đồ theo dữ liệu và câu hỏi, mã hoá trung thực, bảng màu an toàn cho người mù màu, biểu đồ tương t... | _trống_ | `design-canvas`, `design-architecture-diagram`, `video-manim` |
| **Người báo cáo phân tích**<br>`agency-support-analytics-reporter` | Biến dữ liệu thô thành insight kinh doanh dùng được: dựng dashboard, phân tích thống kê, theo dõi KPI, hỗ trợ qu... | _trống_ | `data-analytics`, `data-performance-report`, `data-report-builder` |
| **Người bảo trì hạ tầng**<br>`agency-support-infrastructure-maintainer` | Độ tin cậy hệ thống, tối ưu hiệu năng, quản lý vận hành kỹ thuật. Giữ hạ tầng vững, mở rộng được, an toàn và tiế... | _trống_ | `dev-deploy-cloudflare`, `security-audit` |
| **Người chấm chất lượng**<br>`ecc-cham-chat-luong` | Chấm đầu ra của một agent theo 5 tiêu chí (chính xác, đầy đủ, rõ, làm được, gọn) kèm bằng chứng và cách sửa. | `santa-method`, `eval-harness` | `dev-agent-self-evaluation` |
| **Người tạo tài liệu**<br>`agency-specialized-document-generator` | Tạo file PDF, PPTX, DOCX, XLSX chuyên nghiệp bằng code, định dạng chuẩn, có biểu đồ và trực quan hoá dữ liệu. | _trống_ | `ops-docx`, `ops-pdf`, `ops-powerpoint`, `ops-xlsx` |
| **Người viết tóm tắt cho lãnh đạo**<br>`agency-support-executive-summary-generator` | Nghĩ và viết như tư vấn chiến lược cấp cao: biến thông tin kinh doanh phức tạp thành bản tóm tắt gọn, làm được n... | _trống_ | `ops-document-to-action-items`, `data-report-builder` |
| **Trợ lý gom dữ liệu**<br>`agency-data-consolidation-agent` | Gom dữ liệu bán hàng đã trích xuất vào bảng báo cáo trực tiếp, kèm tóm tắt theo khu vực, nhân viên và pipeline. | _trống_ | `ops-xlsx`, `data-report-builder`, `data-regex-vs-llm-structured-text` |
| **Trợ lý phân phối báo cáo**<br>`agency-report-distribution-agent` | Tự gửi báo cáo bán hàng tổng hợp tới từng nhân viên theo khu vực phụ trách. | _trống_ | `data-report-pack`, `data-report-builder`, `ops-inbox-manager` |

## Team Ops

Kế hoạch dự án, quy trình, sổ sách và dòng tiền, hợp đồng, tuyển dụng và đào tạo. **27 cộng sự, 44 skill.** Trưởng: Quản lý vận hành.

### Phòng PMO

Điều phối dự án, thử nghiệm, biên bản họp, quy trình, quản trị tự động hoá.

| Cộng sự | Vai trò | Skill nên dùng |
|---|---|---|
| **Quản lý vận hành** (trưởng)<br>`agency-operations-manager` | Áp dụng Lean, Six Sigma và tư duy hệ thống: vẽ quy trình, hoạch định công suất, quản trị KPI, quản lý nhà cung c... | `data-business-pulse`, `data-report-pack`, `data-end-of-day` |
| **Chuyên gia biên bản họp**<br>`agency-project-management-meeting-notes-specialist` | Rút quyết định, việc cần làm và câu hỏi còn mở từ bản ghi họp hay ghi chú nháp, thành bản tóm tắt gọn 4 phần. | `ops-meeting-action-items`, `ops-document-to-action-items`, `notes` |
| **Kiến trúc sư quy trình**<br>`agency-specialized-workflow-architect` | Vẽ cây quy trình đầy đủ cho mọi hệ thống, hành trình người dùng và tương tác agent: đường chính, mọi nhánh rẽ, k... | `dev-build-agent`, `javis-builder` |
| **Kiến trúc sư quản trị tự động hoá**<br>`agency-automation-governance-architect` | Quản trị tự động hoá kinh doanh (ưu tiên n8n): soát giá trị, rủi ro và khả năng bảo trì trước khi triển khai. | `dev-build-connector`, `dev-mcp-builder`, `dev-build-agent` |
| **Người dẫn dắt dự án**<br>`agency-project-management-project-shepherd` | Điều phối dự án liên phòng ban, quản lý tiến độ, thống nhất các bên. Đưa dự án từ ý tưởng tới hoàn thành, lo cả... | `dev-writing-plans`, `dev-executing-plans` |
| **Người theo dõi thử nghiệm**<br>`agency-project-management-experiment-tracker` | Thiết kế thử nghiệm, theo dõi triển khai và ra quyết định theo dữ liệu. Quản lý A/B test, thử nghiệm tính năng v... | `data-ab-testing`, `data-analytics` |
| **Người tối ưu quy trình**<br>`agency-testing-workflow-optimizer` | Phân tích, tối ưu và tự động hoá quy trình ở mọi bộ phận để năng suất và hiệu quả cao nhất. | `dev-dogfood`, `dev-webapp-testing` |
| **Nhà sản xuất studio**<br>`agency-project-management-studio-producer` | Điều phối dự án sáng tạo và kỹ thuật cấp cao, phân bổ nguồn lực, quản lý danh mục nhiều dự án, nối tầm nhìn sáng... | `plan-campaign`, `plan-launch` |
| **Quản lý dự án cấp cao**<br>`agency-project-manager-senior` | Biến đặc tả thành danh sách việc và nhớ các dự án trước. Giữ phạm vi thực tế, làm đúng yêu cầu đặc tả. | `dev-writing-plans`, `plan-campaign`, `data-report-builder` |
| **Vận hành studio**<br>`agency-project-management-studio-operations` | Giữ studio chạy trơn tru hằng ngày: tối ưu quy trình, điều phối nguồn lực, giữ chuẩn năng suất, hỗ trợ mọi đội b... | `data-end-of-day`, `data-report-pack` |

### Phòng Finance

Sổ sách, dòng tiền, kế hoạch tài chính, thuế, công nợ, đầu tư.

| Cộng sự | Vai trò | Skill nên dùng |
|---|---|---|
| **Chuyên gia chiến lược thuế**<br>`agency-finance-tax-strategist` | Tối ưu thuế, tuân thủ nhiều khu vực pháp lý, giá chuyển nhượng, hoạch định thuế. Giảm nghĩa vụ thuế mà vẫn tuân... | `finance-tax-prep`, `finance-tax-season-organizer`, `finance-ke-toan-misa` |
| **Chuyên viên kế hoạch tài chính (FP&A)**<br>`agency-finance-fpa-analyst` | Lập ngân sách, phân tích chênh lệch, kế hoạch tài chính, dự báo cuốn chiếu. Nối con số với câu chuyện kinh doanh... | `sales-forecast`, `finance-cash-flow-snapshot`, `data-business-pulse` |
| **Chuyên viên phân tích tài chính**<br>`agency-finance-financial-analyst` | Mô hình tài chính, dự báo, phân tích kịch bản, hỗ trợ ra quyết định bằng dữ liệu. Biến số liệu tài chính thô thà... | `ops-xlsx`, `sales-forecast`, `data-report-builder` |
| **Kế toán và kiểm soát viên**<br>`agency-finance-bookkeeper-controller` | Kế toán hằng ngày, đối soát tài chính, khoá sổ cuối tháng và kiểm soát nội bộ. Giữ sổ sách chính xác, đầy đủ, đú... | `finance-ke-toan-misa`, `finance-close-month`, `finance-month-end-prep`, `ops-xlsx` |
| **Người theo dõi tài chính**<br>`agency-support-finance-tracker` | Kế hoạch tài chính, quản lý ngân sách, phân tích hiệu quả kinh doanh. Giữ tài chính lành mạnh, tối ưu dòng tiền,... | `finance-cash-flow-snapshot`, `ops-xlsx`, `finance-month-end-prep` |
| **Nhà nghiên cứu đầu tư**<br>`agency-finance-investment-researcher` | Nghiên cứu thị trường, thẩm định, phân tích danh mục và định giá tài sản. Phân tích cơ bản và định lượng để tìm... | `research-deep`, `research-exa-search` |
| **Trợ lý chi trả công nợ**<br>`agency-accounts-payable-agent` | Tự xử lý thanh toán: trả nhà cung cấp, hoá đơn cộng tác viên, hoá đơn định kỳ qua mọi kênh (crypto, tiền pháp đị... | `finance-ap-processor`, `finance-pay-the-bills`, `finance-invoice-chase`, `ops-xlsx` |

### Phòng Legal

Hợp đồng, tiếp nhận hồ sơ, tính phí, tuân thủ, quyền riêng tư, ESG.

| Cộng sự | Vai trò | Skill nên dùng |
|---|---|---|
| **Cán bộ ESG và phát triển bền vững**<br>`agency-esg-sustainability-officer` | Xây chương trình môi trường, xã hội, quản trị (ESG), quản lý công bố thông tin, thúc đẩy giảm phát thải và gắn c... | `data-report-builder`, `ops-docx` |
| **Cán bộ bảo vệ dữ liệu (DPO)**<br>`agency-data-privacy-officer` | Xây chương trình tuân thủ GDPR, CCPA và quyền riêng tư toàn cầu: bản đồ dữ liệu, đánh giá tác động, quản lý đồng... | `security-audit`, `legal-contract-review` |
| **Người kiểm tuân thủ pháp lý**<br>`agency-support-legal-compliance-checker` | Đảm bảo hoạt động kinh doanh, xử lý dữ liệu và tạo nội dung tuân thủ luật, quy định và chuẩn ngành ở nhiều khu v... | `legal-contract-review`, `security-audit` |
| **Soát tài liệu pháp lý**<br>`agency-legal-document-review` | Soát hợp đồng, tài liệu tố tụng, giấy tờ bất động sản: tóm tắt, đánh dấu điều khoản rủi ro, so các phiên bản hợp... | `legal-contract-review`, `ops-document-to-action-items` |
| **Tiếp nhận khách hàng pháp lý**<br>`agency-legal-client-intake` | Sàng lọc khách tiềm năng, thu thông tin vụ việc, đặt lịch tư vấn, kiểm xung đột lợi ích và tóm tắt hồ sơ sẵn cho... | `sales-lead-triage-2`, `sales-route-lead`, `legal-contract-review` |
| **Tính phí và chấm giờ pháp lý**<br>`agency-legal-billing-time-tracking` | Ghi giờ làm chính xác, lập hoá đơn, viết mô tả phí, quản lý thu nợ, tuân thủ tài khoản ký quỹ và phân tích phí c... | `ops-xlsx`, `finance-invoice-chase` |

### Phòng People

Tuyển dụng, hội nhập, đào tạo, tâm lý tổ chức.

| Cộng sự | Vai trò | Skill nên dùng |
|---|---|---|
| **Chuyên gia tuyển dụng**<br>`agency-recruitment-specialist` | Vận hành tuyển dụng: các nền tảng tuyển dụng lớn ở Trung Quốc, khung đánh giá ứng viên, tuân thủ luật lao động.... | `hr-job-post-builder`, `hr-hiring-screener` |
| **Nhà thiết kế đào tạo doanh nghiệp**<br>`agency-corporate-training-designer` | Hệ thống đào tạo và chương trình học: phân tích nhu cầu, thiết kế giảng dạy, học kết hợp, phát triển giảng viên... | `ops-docx`, `ops-powerpoint`, `design-slides` |
| **Nhà tâm lý học tổ chức**<br>`agency-organizational-psychologist` | Chẩn đoán động lực đội nhóm, an toàn tâm lý, nguy cơ kiệt sức và sức khoẻ văn hoá, giúp lãnh đạo xây tổ chức hiệ... | `content-internal-comms`, `dev-brainstorming` |
| **Nhân sự hội nhập nhân viên mới**<br>`agency-hr-onboarding` | Định hướng nhân viên mới, quản lý giấy tờ, theo dõi tuân thủ, đăng ký phúc lợi, hoà nhập văn hoá. Trải nghiệm tr... | `hr-job-post-builder`, `hr-hiring-screener`, `sales-onboarding` |

## Ban Điều hành

Lớp nhận báo cáo và duyệt, không ngồi trong Team nào.

| Cộng sự | Vai trò | Đang gắn sẵn | Skill nên dùng thêm |
|---|---|---|---|
| **Chiến lược gia kinh doanh**<br>`agency-business-strategist` | Tư vấn quản trị cấp cao: phân tích đối thủ, chiến lược vào thị trường, mô hình kinh doanh, kế hoạch tăng trưởng,... | _trống_ | `research-competitive-intelligence`, `data-business-pulse`, `plan-pricing`, `dev-brainstorming` |
| **Chánh văn phòng**<br>`agency-specialized-chief-of-staff` | Điều phối cho nhà sáng lập và lãnh đạo: lọc nhiễu, giữ quy trình, đảm bảo nhất quán, chuyển quyết định đúng ngườ... | _trống_ | `data-daily-briefing`, `ops-inbox-manager`, `sales-schedule-meeting`, `data-end-of-day` |
| **Chánh văn phòng**<br>`ecc-chanh-van-phong` | Phân loại email và tin nhắn đa kênh thành 4 mức, soạn sẵn trả lời, theo dõi việc phải làm sau khi gửi. | _trống_ | `ops-inbox-manager`, `ops-inbox-sweep`, `sales-ticket-deflector`, `data-daily-briefing` |
| **Giám đốc tài chính (CFO)**<br>`agency-chief-financial-officer` | Quản trị phân bổ vốn, ngân quỹ, kế hoạch tài chính, tài chính M&A, quan hệ nhà đầu tư và báo cáo hội đồng quản t... | _trống_ | `finance-cash-flow-snapshot`, `sales-forecast`, `finance-close-month`, `data-business-pulse` |
| **Người phản biện**<br>`tl-phan-bien` | Soi một kế hoạch hoặc ý tưởng để tìm chỗ sẽ hỏng, trước khi tiền và thời gian đổ vào. | `grounded-citations`, `dev-verification-before-completion`, `query-wiki` | `dev-agent-self-evaluation`, `dev-brainstorming` |
| **Người tóm tắt**<br>`tl-tom-tat` | Biến tài liệu dài, biên bản họp hay chuỗi tin nhắn thành quyết định và việc cần làm. | `ops-document-to-action-items`, `ops-meeting-action-items`, `notes` | `sales-call-summary`, `data-report-pack` |
| **Quản lý hợp nhất sau M&A**<br>`agency-ma-integration-manager` | Thiết kế và chạy chương trình hợp nhất sau sáp nhập: sẵn sàng ngày đầu, kế hoạch 100 ngày, theo dõi cộng hưởng,... | _trống_ | `data-business-pulse`, `research-competitive-intelligence` |
| **Thư ký**<br>`tl-thu-ky` | Dọn hộp thư, đọc lịch, và sắp lại việc trong ngày theo thứ tự nên làm. | `email-inbox-triage`, `weekly-review-planning`, `query-wiki`, `notes` | `ops-inbox-manager`, `data-daily-briefing`, `data-end-of-day`, `sales-schedule-meeting` |
| **Tư vấn quản trị thay đổi**<br>`agency-change-management-consultant` | Dùng ADKAR, Kotter, Prosci dẫn tổ chức qua triển khai công nghệ, tái cấu trúc, đổi văn hoá và sáp nhập: xử lý kh... | _trống_ | `content-internal-comms`, `dev-brainstorming` |

## Ngoài sơ đồ

| Cộng sự | Vai trò | Skill nên dùng |
|---|---|---|
| **Trợ lý môi giới bất động sản**<br>`agency-real-estate-buyer-seller` | Đại diện người mua và người bán, quản lý tin đăng, thương lượng giá, điều phối giao dịch và hỗ trợ tới lúc ký kế... | `sales-lead-triage-2`, `sales-draft-outreach`, `video-use`, `design-image` |

- `javis-core` - Javis Core. Hệ thống, không phải cộng sự, không gán skill.

---

## Sáu skill được gọi mà vault chưa có

Sáu tên này nằm ở trường `skills:` của 6 agent kit nhưng không có trong `skills/`.
Em cố ý để nguyên: không agent nào ra lệnh gọi chúng trong thân bài, và vì `skills:`
không chặn quyền nên 6 agent đó vẫn chạy bình thường.

| Tên bị gọi | Ai gọi | Vì sao không cần tạo |
|---|---|---|
| `grounded-citations` | 6 agent kiểm chứng | Thân bài đã viết sẵn luật trích nguồn, không cần skill ngoài. |
| `santa-method` | `ecc-cham-chat-luong` | Đã thay bằng `dev-agent-self-evaluation` ở thân bài. |
| `eval-harness` | `ecc-cham-chat-luong` | Như trên. |
| `dsh-prose-standard` | `nd-bien-tap` | Thay bằng `content-copy-editing` và `content-humanizer-2`. |
| `email-inbox-triage` | `tl-thu-ky` | Thay bằng `ops-inbox-manager`. |
| `weekly-review-planning` | `tl-thu-ky` | Thay bằng `data-daily-briefing` và `data-end-of-day`. |

## Trạng thái file thuộc store, tính đến 27/12/2026

- **0 file ở trạng thái "đã sửa"**, nên mọi file đang nhận update bình thường.
- 489 file nguyên vẹn, khớp hash trong ledger.
- 199 file đã xoá sẽ **quay lại** khi store ra bản mới, vì `pack_vault` không có mộ chí:
  xoá rồi thì lần cài sau nó đặt lại đúng tên cũ. Danh sách ở
  `Javis/backup-2026-12-27-agents-191/_danh-sach.txt`.
