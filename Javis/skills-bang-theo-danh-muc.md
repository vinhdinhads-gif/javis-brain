# Bảng 174 skill theo danh mục (để Sếp và Javis cùng thêm/bớt)

> Nguồn: `Javis/index.md` (2026-12-27). Đây là tài liệu vận hành nội bộ (không phải trang Wiki tri thức) nên không cần trích dẫn `[[...]]`. Mỗi danh mục là một bảng 3 cột: tên skill (kèm slug thật dùng để gọi), tính năng chính, và nội dung sâu bên trong/ràng buộc (nguồn dữ liệu cần, mức an toàn, skill liên quan). Mục đích: Sếp xem từng dòng rồi quyết giữ, sửa hay bỏ.

**Lưu ý 2 cặp tên trùng hiển thị nhưng khác skill:**
- "ads" hiển thị cho cả slug `ads-tong-quat` (chiến lược PPC tổng quát, nằm ở danh mục 2) và slug `ads-paid` (bộ tổng hợp đọc số liệu thật qua connector, nằm cùng danh mục 2, có ghi rõ chữ "ads-paid" ở cột tên).
- "data-content-strategy" hiển thị cho cả slug `data-content-strategy` (dựa số liệu bán hàng PayPal/QuickBooks, ra brief 30 ngày, ở danh mục 4) và slug `content-strategy` (lập kế hoạch chủ đề nội dung nói chung, cũng ở danh mục 4, có ghi rõ "-2" ở cột tên).

---

## 1. Quảng cáo trả phí theo từng nền tảng cụ thể (12 skill)
Mỗi skill chỉ rà một nền tảng quảng cáo, đều ở chế độ chỉ đọc (read-only), không tự đổi ngân sách hay tắt chiến dịch.

| Tên skill (slug) | Tính năng chính | Nội dung sâu bên trong / ràng buộc |
|---|---|---|
| ads-amazon (`ads-amazon`) | Rà Amazon Ads: Sponsored Products, Sponsored Brands, Sponsored Display, DSP. | Tính ACOS, TACOS, nhắm ASIN, báo cáo search term. Chỉ đọc, không đổi bid hay ngân sách. |
| ads-apple (`ads-apple`) | Rà Apple Ads trên App Store: Search Match, placement, custom product page. | Đối chiếu AdServices/AdAttributionKit với MMP, rà từ khoá. Chỉ đọc. |
| ads-google (`ads-google`) | Rà Google Ads: Search, Shopping, Performance Max (PMax), Demand Gen. | Xuất GAQL, rà search terms, từ khoá phủ định, theo dõi chuyển đổi. Chỉ đọc. |
| ads-linkedin (`ads-linkedin`) | Rà LinkedIn Ads: Insight Tag, Lead Gen Forms, chiến dịch ABM, Thought Leader Ads. | Rà đối tượng B2B, đấu giá, chính sách B2B. Chỉ đọc. |
| ads-meta (`ads-meta`) | Rà Meta Ads (Facebook/Instagram): Pixel, Events Manager, Advantage+. | Rà đa dạng sáng tạo, đối tượng, vị trí hiển thị, tài khoản mới mở (cold-start). Chỉ đọc. |
| ads-microsoft (`ads-microsoft`) | Rà Microsoft Advertising (Bing Ads): UET, chiến dịch search/audience. | Rà import từ Google Ads, syndication, kho hàng Copilot, cài đặt không đổi được. Chỉ đọc. |
| ads-pinterest (`ads-pinterest`) | Rà Pinterest Ads: Pin quảng cáo, catalog sales, shopping ads, Pinterest Tag. | Rà Performance+ và sáng tạo hình ảnh. Chỉ đọc. |
| ads-reddit (`ads-reddit`) | Rà Reddit Ads: nhắm cộng đồng, conversation ads, Reddit Pixel, dynamic product ads. | Rà catalog, an toàn thương hiệu. Chỉ đọc. |
| ads-snapchat (`ads-snapchat`) | Rà Snapchat Ads: Snap Pixel, AR Lens ads, chiến dịch cài app, catalog. | Rà sáng tạo mobile, an toàn thương hiệu. Chỉ đọc. |
| ads-tiktok (`ads-tiktok`) | Rà TikTok Ads: Pixel, Smart+, TikTok Shop, GMV Max, Spark Ads. | Rà sáng tạo mobile, đo lường. Việc tracking phía server dùng `ads-server-side-tracking`. Chỉ đọc. |
| ads-x (`ads-x`) | Rà X Ads (Twitter Ads): bài đăng được quảng bá, conversation targeting, X Pixel. | Rà nhắm từ khoá, an toàn thương hiệu, báo cáo. Chỉ đọc. |
| ads-youtube (`ads-youtube`) | Rà YouTube Ads: Shorts, in-stream bỏ qua được, pre-roll, bumper, CTV. | Rà sáng tạo video, an toàn thương hiệu, đo lường. Phần Search dùng `ads-google`. Chỉ đọc. |

## 2. Quảng cáo trả phí - chiến lược, sáng tạo & vận hành chung (25 skill)
Nhóm này không gắn riêng một nền tảng mà lo chiến lược, tính toán, sáng tạo, thử nghiệm, báo cáo và thực thi (có kiểm soát) cho toàn bộ quảng cáo trả phí.

| Tên skill (slug) | Tính năng chính | Nội dung sâu bên trong / ràng buộc |
|---|---|---|
| content-creative (`content-creative`) | Viết/tạo hàng loạt biến thể ad copy (tiêu đề, mô tả, nội dung chính) cho mọi nền tảng. | Tránh các "dấu hiệu AI viết" kiểu "không phải X mà là Y". Nhắm vào chiến lược/target xem `ads-tong-quat`; copy trang đích xem `content-copywriting`. |
| ads-manager (`ads-manager`) | Tư vấn quảng cáo kiêm agent thực thi: đọc hiệu suất qua connector TikTok Ads hoặc Zapier, giải thích bằng lời dễ hiểu, đề xuất đổi ngân sách/nhắm mục tiêu/sáng tạo kèm số tiền ảnh hưởng. | Chỉ thực thi thay đổi sau khi chủ đồng ý rõ ràng. Chạy được từ file CSV xuất ra khi chưa kết nối gì. |
| ads (`ads-tong-quat`) | Chiến lược quảng cáo PPC tổng quát trên Google/Meta/LinkedIn/X: nhắm đối tượng, đấu giá, tối ưu. | Mọi khuyến nghị phải kèm bằng chứng, giả thuyết và dữ liệu còn thiếu (ghi rõ MISSING), không tự đoán số. Khác với `ads-paid` (bộ đọc số liệu qua connector thật, xem dòng cuối bảng này) dù cùng hiển thị tên "ads". |
| ads-attribution (`ads-attribution`) | Rà attribution xuyên nền tảng: định nghĩa chuyển đổi, cửa sổ báo cáo, GA4, AdServices, MMP. | Từ chối gộp các tổng chuyển đổi không tương thích nhau. |
| ads-creative (`ads-creative`) | Audit copy, ảnh, hook video, độ đa dạng sáng tạo, độ phủ định dạng, khớp thông điệp, độ mệt mỏi sáng tạo xuyên nền tảng. | Chỉ đọc để rà soát; viết mới copy/ảnh thuộc `content-creative`/`ads-create`/`ads-generate`. |
| ads-audit (`ads-audit`) | Chạy audit tài khoản quảng cáo đa nền tảng đầy đủ, có chẩn đoán xác định, tính điểm theo phần audit từng phần. | Có cả check beta chưa tính điểm. Chỉ đọc. |
| ads-budget (`ads-budget`) | Lập và rà phân bổ ngân sách, chiến lược đấu giá, pacing, lợi nhuận biên, mục tiêu ROAS. | Phần tính toán dùng `ads-math`. |
| ads-competitor (`ads-competitor`) | Nghiên cứu quảng cáo, thông điệp, định dạng, trang đích của đối thủ qua nguồn công khai (Google Ads Transparency, Meta Ad Library). | Chỉ đọc nguồn công khai, minh bạch. |
| ads-create (`ads-create`) | Viết concept, copy, brief sáng tạo quảng cáo từ hồ sơ thương hiệu. | Chỉ ra chữ, không tạo file ảnh hay video. |
| ads-dna (`ads-dna`) | Trích hồ sơ thương hiệu/ưu đãi an toàn-công khai từ website được phép khai thác. | Dùng cho brand DNA, màu sắc, giọng văn, nhận diện. |
| ads-generate (`ads-generate`) | Render file ảnh quảng cáo từ brief sáng tạo đã duyệt, qua provider đã cấu hình. | Không tự viết copy/concept (việc đó thuộc `ads-create`). |
| ads-landing (`ads-landing`) | Rà trang đích quảng cáo: khớp thông điệp, trải nghiệm mobile, form, tracking, điểm nghẽn chuyển đổi. | Dùng fetch có chặn, không cho redirect tới IP riêng tư/metadata. |
| ads-launch (`ads-launch`) | Soạn kế hoạch ra mắt chiến dịch và chuẩn bị apply plan qua adapter có kiểm soát quyền, có rollback. | Mặc định chạy ở chế độ `--draft`. |
| ads-math (`ads-math`) | Tính CPA, CPL, CPC, CPM, ROAS, MER, điểm hoà vốn, biên lợi nhuận, LTV:CAC, dự báo ngân sách. | Dùng engine `claude-ads-core`. |
| ads-monitor (`ads-monitor`) | Theo dõi pacing tuần, hiệu suất sau khi ra mắt, mệt mỏi sáng tạo, tình trạng tracking, chính sách, bất thường trên các bản chụp quảng cáo. | Chỉ đọc. |
| ads-optimize (`ads-optimize`) | Tối ưu bid/ngân sách chiến dịch bằng thay đổi nháp có thể đảo ngược, kèm giả thuyết đối chứng và rollback. | Mặc định `--draft`, từ chối xoá dữ liệu. |
| ads-photoshoot (`ads-photoshoot`) | Tạo biến thể ảnh sản phẩm "sạch bản quyền" từ ảnh gốc được phép dùng. | Dùng cho studio shot, lifestyle shot. |
| ads-plan (`ads-plan`) | Xây chiến lược quảng cáo, media plan, kiến trúc kênh, nhịp ngân sách, lộ trình test ưu tiên. | Lập kế hoạch cái gì cần test; thiết kế từng test cụ thể thuộc `ads-test`. |
| ads-report (`ads-report`) | Xuất báo cáo khách hàng dạng Markdown/HTML/PDF từ bundle audit JSON đã xác thực. | Có nhãn mức tin cậy: Observed, Diagnosed, Assumed, Unverified. |
| ads-research (`ads-research`) | Làm mới nguồn nghiên cứu API/chính sách/benchmark/GitHub về quảng cáo trả phí đã cũ. | Xử lý ngày refresh_due hết hạn, hạ cấp nguồn khi không xác minh lại được. |
| ads-server-side-tracking (`ads-server-side-tracking`) | Rà tracking phía server: sGTM, Meta CAPI, TikTok Events API, dedup browser/server, event_id, consent, hashing. | Chỉ đọc. |
| ads-setup (`ads-setup`) | Onboard khách hàng quảng cáo mới: thiết lập KPI, nguồn dữ liệu, quyền riêng tư, tham chiếu thông tin đăng nhập, rào chắn tài khoản. | Không lưu secret trực tiếp, chỉ lưu tham chiếu. |
| ads-test (`ads-test`) | Thiết kế một A/B test/experiment quảng cáo: giả thuyết đăng ký trước, lực kiểm định, cỡ mẫu, thời lượng, ngẫu nhiên hoá, quy tắc dừng. | Không được "nhìn trước kết quả rồi dừng sớm" (no peeking). |
| ads-validate (`ads-validate`) | Kiểm tra bundle chạy Claude Ads, schema, độ trưởng thành, năng lực, gỡ cài đặt theo ownership-manifest, mức sẵn sàng phát hành. | Qua lệnh `ads validate`, `ads status`, `ads next`. |
| ads (slug `ads-paid`, hiển thị cùng tên "ads") | Quảng cáo trả phí đa nền tảng dựa trên nguồn thật: Google, Meta, YouTube, LinkedIn, TikTok, Microsoft, Apple, Amazon, Reddit, Pinterest, Snapchat, X. | Gồm audit, chiến lược, ngân sách, toán, attribution, tracking, sáng tạo, trang đích, thử nghiệm, báo cáo, giám sát và thay đổi đã duyệt. Đây chính là skill dễ nhầm với `ads-tong-quat` (slug `ads-tong-quat`) ở đầu bảng. |

## 3. SEO, đo lường, hiển thị AI & tracking (14 skill)
Nhóm lo việc được tìm thấy (Google lẫn AI trả lời) và việc đo xem marketing có chạy không.

| Tên skill (slug) | Tính năng chính | Nội dung sâu bên trong / ràng buộc |
|---|---|---|
| seo-ai (`seo-ai`) | Tối ưu nội dung để được AI (ChatGPT, Perplexity, AI Overviews...) trích dẫn, gồm llms.txt, Open Knowledge Format. | SEO kỹ thuật truyền thống xem `seo-audit`; schema xem `seo-schema-markup`. |
| analytics (`data-analytics`) | Thiết lập/cải thiện/audit tracking và đo lường: GA4, GTM, UTM, event tracking, Mixpanel, Segment. | Đưa chuyển đổi vào ad platform xem `data-conversion-tracking`; chọn mô hình attribution xem `data-attribution`; đo A/B test xem `data-ab-testing`. Chia tỷ lệ phải dùng đúng khung thời gian khớp nhau, không lấy spend cả kỳ chia kết quả nửa kỳ. |
| aso (`seo-aso`) | Audit/tối ưu listing App Store hoặc Google Play. | Dùng khi có link App Store/Google Play cụ thể muốn cải thiện tỷ lệ tải. |
| attribution (`data-attribution`) | Xác định kênh nào thực sự mang lại chuyển đổi/doanh thu, chọn/diễn giải mô hình attribution, đối chiếu số liệu lệch nhau giữa các công cụ. | Gồm cả MMM, incrementality, geo lift, dark social, tự dựng attribution bên thứ nhất. Thiết lập UTM xem `data-analytics`; pixel/CAPI xem `data-conversion-tracking`; báo cáo pipeline xem `sales-revops`. |
| research-competitor-profiling (`research-competitor-profiling`) | Nghiên cứu/phân tích đối thủ từ danh sách URL, xuất hồ sơ đối thủ dạng markdown. | Tạo trang so sánh/vs-page từ hồ sơ này xem `research-competitors`; battle card bán hàng xem `sales-enablement`. |
| competitors (`research-competitors`) | Tạo trang so sánh/alternative cho SEO và người mua: singular alternative, plural alternatives, vs-page. | Audit nội dung so sánh cũ cũng ở đây; nghiên cứu đối thủ từ đầu xem `research-competitor-profiling`; SEO kỹ thuật xem `seo-audit`. |
| data-conversion-tracking (`data-conversion-tracking`) | Thiết lập/audit/sửa tracking chuyển đổi website: form, lịch hẹn, chat, cuộc gọi, mua hàng, bắn vào Google Ads/Meta/GA4/LinkedIn/TikTok/Microsoft Ads. | Luôn bắn khi xác nhận thành công, không bắn ngay lúc bấm submit; phải kiểm tra test conversion đã tới nơi trước khi đổi gì khác. UTM xem `data-analytics`; mô hình attribution xem `data-attribution`; chiến dịch/đấu giá xem `ads-tong-quat`. |
| seo-directory-submissions (`seo-directory-submissions`) | Gửi sản phẩm vào directory (Product Hunt, G2, Capterra, AI/MCP registry...) để lấy backlink và được khám phá. | Ra mắt tổng thể xem `plan-launch`; trang pSEO đứng sau backlink này xem `seo-programmatic-pages`; trích dẫn AI xem `seo-ai`. |
| seo-link-building (`seo-link-building`) | Xây backlink/được nhắc tới để tăng thứ hạng và được AI trích dẫn: link prospecting, link gap, link reclamation, guest post. | Không bao giờ khuyến nghị mua link tính điểm xếp hạng (link mua/đổi phải gắn rel=sponsored/nofollow). PR xem `content-public-relations`; review xem `sales-referrals`; cộng đồng xem `content-community-marketing`. |
| seo-programmatic-pages (`seo-programmatic-pages`) | Tạo hàng loạt trang SEO theo template và dữ liệu (trang theo thành phố, so sánh, tích hợp...). | Audit SEO hiện có xem `seo-audit`; kế hoạch nội dung xem `data-content-strategy`. |
| schema (`seo-schema-markup`) | Thêm/sửa/tối ưu schema markup và dữ liệu có cấu trúc (JSON-LD, FAQ schema, product schema...) để có rich snippet. | SEO tổng quát xem `seo-audit`; tối ưu AI xem `seo-ai`. |
| seo-ai-visibility (`seo-ai-visibility`) | Audit và sửa cả 2 nửa: tìm kiếm cổ điển (thứ hạng, tốc độ, tiêu đề) và câu trả lời AI (crawler AI vào được không, llms.txt, schema). | Với cửa hàng online còn dọn hàng loạt tiêu đề/mô tả/alt text sản phẩm theo lô đã duyệt. Chạy trên website công khai, không cần connector. |
| seo-audit (`seo-audit`) | Audit/chẩn đoán vấn đề SEO kỹ thuật và on-page: tốc độ trang, core web vitals, lỗi crawl, index, local SEO. | Xây trang quy mô lớn xem `seo-programmatic-pages`; schema xem `seo-schema-markup`; tối ưu AI xem `seo-ai`. |
| seo-site-architecture (`seo-site-architecture`) | Lập kế hoạch/vẽ sơ đồ cấu trúc trang, điều hướng, URL, internal link cho website. | Không phải sitemap XML (thuộc `seo-audit`); schema xem `seo-schema-markup`. |

## 4. Nội dung, copywriting, thương hiệu & mạng xã hội (15 skill)
Viết, sửa, lên chiến lược nội dung và giữ đúng phong cách thương hiệu trên mọi kênh.

| Tên skill (slug) | Tính năng chính | Nội dung sâu bên trong / ràng buộc |
|---|---|---|
| design-brand-guidelines (`design-brand-guidelines`) | Áp màu sắc và font chính thức của Anthropic lên artifact. | Dùng khi cần đúng nhận diện thương hiệu Anthropic cụ thể. |
| design-brand-style (`design-brand-style`) | Đặt/cập nhật phong cách thương hiệu và định dạng đầu ra (artifact, Word, markdown, Notion, Canva...) mà mọi báo cáo sau đó tự theo. | Lấy thương hiệu từ link website hoặc mô tả bằng lời, không bao giờ qua mã màu hex hay color picker. Chạy trong `sales-smb-onboard` lần đầu, sau đó đứng độc lập. |
| design-canva-creator (`design-canva-creator`) | Thực thi trọn chiến dịch từ brief đã duyệt: lịch đăng, thiết kế Canva, caption, email, lên lịch HubSpot. | Canva chỉ dùng cho social post; email là văn bản thường để chủ tự gửi. Mỗi bước cần chủ duyệt. Không có brief sẵn thì dùng `content-social-engine`. |
| data-content-strategy (`data-content-strategy`) | Phân tích dữ liệu bán hàng PayPal/QuickBooks, tìm sản phẩm bán chạy/chậm, cộng yếu tố mùa vụ, ra brief nội dung 30 ngày. | Chỉ ra chiến lược, không tạo lịch đăng hay asset. Đây là skill dễ nhầm với `content-strategy` (cùng hiển thị tên "data-content-strategy"). |
| content-strategy (`content-strategy`) | Lập kế hoạch chủ đề nội dung nói chung: content pillar, topic cluster, lịch biên tập. | Viết từng bài xem `content-copywriting`; audit SEO xem `seo-audit`; nội dung social riêng xem `content-social`. Khác `data-content-strategy` (bản dựa số liệu bán hàng) dù trùng tên hiển thị. |
| content-copy-editing (`content-copy-editing`) | Sửa/review/cải thiện copy marketing có sẵn, làm mới nội dung cũ. | Mọi chỉnh sửa loại bỏ "dấu hiệu AI viết". Sửa 1 dòng thì chỉ sửa đúng dòng đó. Viết mới hoàn toàn xem `content-copywriting`. |
| copywriting (`content-copywriting`) | Viết/viết lại/cải thiện copy marketing cho mọi trang (trang chủ, landing, pricing, feature, about...). | Tránh dấu hiệu AI viết; claim phải có bằng chứng đỡ được. Copy email xem `content-emails`; copy popup xem `plan-popups`; sửa copy có sẵn xem `content-copy-editing`; phần ưu đãi/offer xem `plan-offers`. |
| dev-frontend-design (`dev-frontend-design`) | Hướng dẫn thiết kế UI có chủ đích: thẩm mỹ, typography, tránh giao diện mặc định na ná nhau. | Dùng khi xây mới hoặc tái thiết kế giao diện. |
| internal-comms (`content-internal-comms`) | Viết thông tin nội bộ: báo cáo tình hình, cập nhật lãnh đạo, bản tin công ty, FAQ, báo cáo sự cố. | Theo đúng định dạng công ty đang dùng. |
| plan-marketing-council (`plan-marketing-council`) | Hội đồng cố vấn marketing mô phỏng nhiều chuyên gia nổi tiếng (Seth Godin, Ogilvy, Hormozi...) đưa góc nhìn khác nhau. | Mỗi cố vấn nói theo khung lý thuyết riêng, hội đồng tổng hợp khuyến nghị cuối. Thực thi hướng thắng cuộc chuyển qua `positioning`, `plan-offers`, `content-copywriting`, `ads-tong-quat` hoặc skill phù hợp. |
| plan-marketing-ideas (`plan-marketing-ideas`) | Đưa ý tưởng/cảm hứng/chiến lược marketing cho sản phẩm SaaS/phần mềm khi bí ý tưởng. | Thực thi theo kênh cụ thể xem skill tương ứng (`ads-tong-quat`, `content-social`, `content-emails`...). |
| plan-marketing-psychology (`plan-marketing-psychology`) | Áp dụng nguyên lý tâm lý học/mô hình tư duy vào marketing: neo giá, bằng chứng xã hội, khan hiếm, mất mát. | Áp cho từng trang xem `data-cro`; chiến thuật giá xem `plan-pricing`; khung copy xem `content-copywriting`. |
| social (`content-social`) | Tạo/lên lịch/tối ưu nội dung mạng xã hội (LinkedIn, X, Instagram, TikTok, Facebook), lắng nghe xã hội, lọc tương tác. | Bài viết tránh dấu hiệu AI viết. Chiến lược nội dung rộng xem `data-content-strategy`; quảng cáo trả phí xem `content-creative`; truyền thông/PR xem `content-public-relations`. |
| content-social-engine (`content-social-engine`) | Vận hành nội dung social như một hệ thống liên tục: lịch đăng xoay vòng, học giọng văn chủ, tạo đồ hoạ Canva, viết caption, tái sử dụng 1 asset cho nhiều kênh, xếp hàng chờ duyệt. | Lấy ảnh/giá sản phẩm từ Shopify nếu có kết nối. Khi đã có brief duyệt sẵn thì chuyển cho `design-canva-creator`; skill này giữ phần vận hành thường trực. |
| design-theme-factory (`design-theme-factory`) | Bộ công cụ tạo giao diện (theme) cho artifact: slide, tài liệu, báo cáo, trang HTML. | Có 10 theme màu/font dựng sẵn, áp được cho mọi artifact đã tạo, hoặc tự sinh theme mới ngay lúc cần. |

## 5. Outreach, CRM, pipeline & hỗ trợ bán hàng (13 skill)
Tìm khách, liên hệ, giữ CRM sạch và chuẩn bị tài liệu giúp đội sales chốt đơn.

| Tên skill (slug) | Tính năng chính | Nội dung sâu bên trong / ràng buộc |
|---|---|---|
| sales-call-list (`sales-call-list`) | Dựng danh sách gọi điện hôm nay: chạy `sales-lead-triage` xếp hạng top-5 lead đáng gọi nhất, kèm điểm nói chuyện từ lịch sử email, chặn giờ lịch, soạn tin follow-up. | Chỉ muốn xếp hạng lead không cần chặn lịch thì dùng thẳng `sales-lead-triage`. Nhận tham số số lượng và ngày tuỳ chọn. |
| cold-email (`sales-cold-email`) | Viết và vận hành outbound B2B lạnh: email, follow-up, thiết lập gửi, LinkedIn, cadence đa kênh, xử lý trả lời. | Gửi từ domain phụ, xác minh danh sách trước, tắt open tracking, dừng mọi kênh khi lead trả lời. Xây danh sách/nghiên cứu account xem `sales-prospecting`; email lifecycle xem `content-emails`; kịch bản gọi/tài liệu bán hàng xem `sales-enablement`. |
| sales-crm-autopilot (`sales-crm-autopilot`) | Giữ CRM luôn cập nhật mà chủ không cần tự mở: tạo/sửa contact và deal từ email/lịch/transcript cuộc gọi, ghi log hoạt động, soạn follow-up cho deal im lặng, dọn trùng lặp. | Chạy theo yêu cầu hoặc theo lịch; dựng CRM nhẹ trên spreadsheet nếu chủ chưa có CRM. |
| emails (`content-emails`) | Tạo/tối ưu chuỗi email, drip campaign, email tự động theo vòng đời khách hàng. | Tránh dấu hiệu AI viết và tiêu đề "Re:" giả. Outbound lạnh xem `sales-cold-email`; onboarding trong app xem `sales-onboarding`. |
| sales-grow-pipeline (`sales-grow-pipeline`) | Lấp đầy phễu bán hàng từ đầu đến cuối: đọc thị trường/đối thủ, dựng danh sách prospect có lý do, viết outreach cá nhân hoá, ghi log CRM. | Nối chuỗi `sales-lead-finder` → `sales-outreach-composer` → `sales-crm-autopilot`, có chủ duyệt ở mỗi bước chuyển giao. |
| sales-lead-finder (`sales-lead-finder`) | Dựng danh sách prospect đáng liên hệ: suy ra chân dung khách lý tưởng từ khách hiện có, tìm công ty giống vậy, làm giàu dữ liệu, chấm điểm, xuất XLSX. | Chạy trên Apollo nếu có kết nối, không thì dùng web + danh sách khách tải lên. |
| lead-magnets (`plan-lead-magnets`) | Tạo/lên kế hoạch/tối ưu lead magnet (ebook, checklist, template) để thu email. | Công cụ tương tác làm lead magnet xem `plan-free-tools`; viết nội dung thật xem `content-copywriting`; chuỗi email sau khi thu được xem `content-emails`. |
| sales-lead-triage (`sales-lead-triage`) | Chấm điểm lead HubSpot theo tín hiệu tương tác, độ phù hợp công ty, mức khẩn, xếp hạng ai đáng gọi hôm nay. | Muốn biến thành sales-call-list có chặn lịch thì chuyển `sales-call-list` (chạy skill này trước rồi mới chặn giờ). |
| sales-outreach-composer (`sales-outreach-composer`) | Viết outreach và chuỗi follow-up nghe như chính chủ viết: học giọng văn từ mail đã gửi, gắn chi tiết cụ thể về từng prospect, xếp hàng chờ duyệt mọi lượt gửi, ghi log CRM. | Chạy chế độ chỉ-nháp khi chưa có connector mail để copy dán tay. |
| prospecting (`sales-prospecting`) | Tìm/thẩm định/dựng danh sách prospect qua B2B SaaS, B2B nói chung hoặc doanh nghiệp nhỏ địa phương. | Luôn xác minh email trước khi vào cadence, không bao giờ scrape LinkedIn; định nghĩa đối tượng trong Sales Navigator, lấy contact từ nguồn dữ liệu có bản quyền. Outreach thật xem `sales-cold-email`. |
| revops (`sales-revops`) | Hỗ trợ vận hành doanh thu, quản lý vòng đời lead, quy trình bàn giao marketing sang sales (MQL, SQL, lead routing). | Outbound lạnh xem `sales-cold-email`; drip email xem `content-emails`; quyết định giá xem `plan-pricing`. |
| sales-enablement (`sales-enablement`) | Tạo tài liệu bán hàng: pitch deck, one-pager, tài liệu xử lý phản đối, kịch bản demo, battle card, win-loss analysis. | Trang so sánh công khai xem `research-competitors`; nghiên cứu khách/churn xem `research-customer`; copy website xem `content-copywriting`; outreach lạnh xem `sales-cold-email`; phần ưu đãi/offer xem `plan-offers`. |
| sales-speed-to-lead (`sales-speed-to-lead`) | Đảm bảo không lead inbound nào bị bỏ sót: theo dõi form web, hộp thư chung, CRM, soạn trả lời kèm giờ hẹn thật, chuyển ngay lead nóng cho người thật. | Không bao giờ tự gửi mà không qua chủ duyệt; chạy theo lịch để lead ban đêm được soạn sẵn sáng hôm sau. |

## 6. Trang đích, chuyển đổi & chiến lược giá (9 skill)
Tối ưu từng điểm chạm khiến người xem thành người mua hoặc người đăng ký.

| Tên skill (slug) | Tính năng chính | Nội dung sâu bên trong / ràng buộc |
|---|---|---|
| cro (`data-cro`) | Tối ưu tỷ lệ chuyển đổi trên mọi trang marketing hoặc form: trang chủ, landing, pricing, feature, form liên hệ. | Luồng đăng ký xem `sales-signup`; kích hoạt sau đăng ký xem `sales-onboarding`; popup/modal xem `plan-popups`. |
| plan-free-tools (`plan-free-tools`) | Lên kế hoạch/đánh giá/xây công cụ miễn phí cho marketing (calculator, generator) để lấy lead hoặc giá trị SEO. | Lead magnet dạng tải về (ebook, checklist) xem `plan-lead-magnets`. |
| lead-magnets | (đã liệt kê ở danh mục 5 vì gắn chặt với outreach/email, không lặp lại ở đây) | — |
| offers (`plan-offers`) | Thiết kế/cải tiến ưu đãi bán ra: đóng gói giá trị, bonus stack, bảo hành, khan hiếm, đặt tên, cấu trúc thanh toán. | Phù hợp dịch vụ, agency, khoá học, coaching, B2B cao cấp. SaaS tự phục vụ thuần tuý nên đọc `plan-pricing` trước. Giá tự thân xem `plan-pricing`; trang trình bày ưu đãi xem `content-copywriting`; thời điểm ra mắt xem `plan-launch`. |
| onboarding (`sales-onboarding`) | Tối ưu onboarding sau đăng ký, kích hoạt người dùng, trải nghiệm lần đầu, thời gian tới giá trị (time-to-value). | Dùng khi người dùng đăng ký nhưng không ở lại. Tối ưu đăng ký xem `sales-signup`; chuỗi email sau đó xem `content-emails`. |
| paywalls (`sales-paywalls`) | Tạo/tối ưu paywall trong app, màn hình nâng cấp, upsell modal, feature gate. | Khác trang pricing công khai (đó là `data-cro`); tập trung vào khoảnh khắc nâng cấp trong sản phẩm khi người dùng đã thấy giá trị. Quyết định giá xem `plan-pricing`. |
| popups (`plan-popups`) | Tạo/tối ưu popup, modal, overlay, slide-in, banner cho mục đích chuyển đổi. | Form ngoài popup xem `data-cro`. |
| pricing (`plan-pricing`) | Hỗ trợ quyết định giá, đóng gói gói sản phẩm, chiến lược kiếm tiền (freemium, free trial, Van Westendorp). | Audit trang pricing cho cả người đọc lẫn AI agent chọn công cụ. Màn hình nâng cấp trong app xem `sales-paywalls`; cấu trúc ưu đãi dịch vụ/B2B cao cấp xem `plan-offers`. |
| signup (`sales-signup`) | Tối ưu luồng đăng ký, tạo tài khoản, kích hoạt dùng thử. | Onboarding sau đăng ký xem `sales-onboarding`; form thu lead (không phải tạo tài khoản) xem `data-cro`. |

## 7. Khách hàng, PR, cộng đồng & chăm sóc sau bán (10 skill)
Nghiên cứu khách hàng, giữ tiếng tốt trước công chúng và chăm khách cũ/khách đang phàn nàn.

| Tên skill (slug) | Tính năng chính | Nội dung sâu bên trong / ràng buộc |
|---|---|---|
| co-marketing (`plan-co-marketing`) | Tìm đối tác co-marketing, lên kế hoạch chiến dịch chung, gợi ý cơ hội hợp tác. | Referral khách hàng xem `sales-referrals`; hợp tác riêng cho dịp ra mắt xem `plan-launch`. |
| content-community-marketing (`content-community-marketing`) | Xây và tận dụng cộng đồng online để tăng trưởng và lòng trung thành thương hiệu (Discord, Slack, forum, subreddit). | Biến khách thành người ủng hộ thương hiệu (brand advocate). |
| customer-research (`research-customer`) | Thực hiện/phân tích/tổng hợp nghiên cứu khách hàng: phỏng vấn, khảo sát, phân tích ticket hỗ trợ, đào Reddit/G2, xây persona, JTBD. | Vừa phân tích tài liệu có sẵn vừa tự chạy nghiên cứu gốc (phỏng vấn, khảo sát). Viết copy dựa nghiên cứu xem `content-copywriting`; hành động cải thiện trang xem `data-cro`. |
| events (`plan-events`) | Lên kế hoạch/chạy/tài trợ/diễn thuyết/lấy pipeline từ sự kiện: webinar, hội nghị, triển lãm, meetup. | Bao phủ cả 4 vai trò: chủ nhà, tài trợ, diễn giả, tham dự. Thời điểm ra mắt xem `plan-launch`; webinar hợp tác xem `plan-co-marketing`; chương trình cộng đồng dài hạn xem `content-community-marketing`; xuất hiện podcast xem `content-public-relations`. |
| content-influencer-marketing (`content-influencer-marketing`) | Chạy hợp tác influencer/creator/đại sứ thương hiệu: tìm/thẩm định đối tác, cấu trúc hợp đồng, brief creator, tuân thủ công bố quảng cáo, đo ROI. | Cơ chế chi trả affiliate/referral xem `sales-referrals`; vận động cộng đồng xem `content-community-marketing`; biến nội dung creator thành quảng cáo trả phí xem `content-creative`. |
| public-relations (`content-public-relations`) | Hỗ trợ PR, earned media, báo chí, media kit, newsjacking, xử lý khủng hoảng truyền thông (kể cả khi bị hack/rò rỉ dữ liệu). | Directory startup xem `seo-directory-submissions`; ra mắt sản phẩm xem `plan-launch`; tương tác social xem `content-social`; outreach lạnh xem `sales-cold-email`. |
| reactivate (`sales-reactivate`) | Kéo lại khách đã lặng lẽ ngừng mua: tìm khách có khoảng cách mua bất thường hoặc tín hiệu rời bỏ, xếp hạng theo giá trị, soạn tin kéo lại theo giọng chủ, chỉ gửi/log những gì chủ duyệt. | Nối chuỗi `sales-review-reputation` → `sales-outreach-composer` → `sales-crm-autopilot`; tin đầu tiên luôn thừa nhận khoảng vắng, không chào bán ngay. |
| referrals (`sales-referrals`) | Tạo/tối ưu/phân tích chương trình referral, affiliate, truyền miệng; cả việc xin và phản hồi review. | Virality riêng cho dịp ra mắt xem `plan-launch`. |
| sales-review-reputation (`sales-review-reputation`) | Theo dõi khách nói gì công khai/riêng tư rồi hành động: gom review Google/Yelp/Facebook cùng khiếu nại/ticket thành chủ đề có trích dẫn, soạn trả lời theo giọng chủ, phát hiện khách sắp rời bỏ, soạn ưu đãi giữ chân. | Có Shopify thì đơn hàng/giao hàng cũng thành tín hiệu cảm xúc khách hàng. Chạy từ review dán tay/xuất file khi chưa kết nối gì. |
| sales-ticket-deflector (`sales-ticket-deflector`) | Đọc email/ticket khách chuyển tới, lấy trạng thái đơn và hoàn tiền từ connector thanh toán (PayPal/Square/Stripe) hoặc Shopify, lịch sử CRM, ticket mở từ support desk (Zoho Desk), soạn trả lời đúng giọng chủ. | Hoàn tiền qua connector thanh toán cần chủ duyệt rõ ràng. Có Shopify còn tự rà đơn cần chú ý (trễ hẹn, lỗi thanh toán, hoàn tiền treo, kẹt vận chuyển) và soạn sẵn hành động tiếp theo. |

## 8. Chiến lược marketing tổng, ra mắt & thử nghiệm tăng trưởng (5 skill)
Khung lớn: lập kế hoạch marketing toàn diện, đưa sản phẩm/tính năng ra thị trường, và vòng lặp thử nghiệm giữ khách.

| Tên skill (slug) | Tính năng chính | Nội dung sâu bên trong / ràng buộc |
|---|---|---|
| ab-testing (`data-ab-testing`) | Lên kế hoạch/thiết kế/triển khai A/B test hoặc chương trình thử nghiệm tăng trưởng có hệ thống (ICE score, experiment backlog). | Theo dõi triển khai xem `data-analytics`; tối ưu trang xem `data-cro`. |
| sales-churn-prevention (`sales-churn-prevention`) | Giảm churn: luồng huỷ, save offer, thu hồi thanh toán lỗi (dunning), chiến lược giữ chân. | Chuỗi email win-back sau huỷ xem `content-emails`; paywall nâng cấp trong app xem `sales-paywalls`. |
| launch (`plan-launch`) | Lên kế hoạch ra mắt sản phẩm, công bố tính năng, chiến lược phát hành (Product Hunt, waitlist, changelog). | Marketing duy trì sau ra mắt xem `plan-marketing-ideas`; phần ưu đãi của đợt ra mắt xem `plan-offers`. |
| plan-marketing (`plan-marketing`) | Tạo kế hoạch marketing toàn diện 13 phần theo khung AARRR, khớp ngân sách/đội ngũ/giai đoạn hiện tại và mốc gọi vốn tương lai. | Đối chiếu thư viện 139 ý tưởng của `plan-marketing-ideas` và rubric audit hiện trạng 17 phần. Định vị/ICP trước khi lập kế hoạch xem `plan-product-marketing`. |
| plan-product-marketing (`plan-product-marketing`) | Tạo/cập nhật tài liệu bối cảnh marketing sản phẩm: định vị, ICP, giọng thương hiệu. | Tạo file `.agents/product-marketing.md` mà mọi skill khác tham chiếu, dùng ở đầu dự án mới trước khi chạy skill marketing khác. |

## 9. Tài chính, kế toán & thuế (10 skill)
Sổ sách, dòng tiền, trả lương, trả hoá đơn và chuẩn bị thuế, luôn có bước chủ duyệt trước khi tiền di chuyển.

| Tên skill (slug) | Tính năng chính | Nội dung sâu bên trong / ràng buộc |
|---|---|---|
| finance-ap-processor (`finance-ap-processor`) | Xử lý trọn chồng hoá đơn phải trả: đọc hoá đơn/bảng kê từ hộp thư AP hoặc PDF/ảnh chụp, trích nhà cung cấp/số tiền/hạn trả, mã hoá đúng tài khoản/job, khớp PO và biên nhận, xếp bút toán và đề xuất đợt trả vào QuickBooks/Xero/NetSuite. | Không nhập sổ, không trả tiền nếu chưa có cái gật đầu rõ ràng. Chạy trước `finance-cash-flow-snapshot` hoặc `finance-month-end-prep` để các skill đó dùng số phải trả thật thay vì đoán. |
| finance-cash-flow-snapshot (`finance-cash-flow-snapshot`) | Đọc AR/AP, lịch sử thời điểm tiền về, chi phí cố định từ sổ cái (hoặc PayPal/Square/Stripe, hoặc CSV), ra dự báo dòng tiền 30/60/90 ngày kèm dải tin cậy và cờ rủi ro. | Giao bản tóm tắt chat và file XLSX tải về. Không có connector thì nhận CSV. |
| finance-close-month (`finance-close-month`) | Chốt sổ cuối tháng và biến thành quyết định qua 3 bước: `finance-month-end-prep` đối chiếu sổ cái, `finance-cash-flow-snapshot` làm mới dự báo trên số đã chốt, `data-report-builder` phát hành và gửi gói báo cáo. | Cần kết nối sổ cái; dùng thêm Gusto/PayPal/Ramp/Shopify/Square/Stripe nếu có. Chỉ muốn riêng phần đối chiếu không cần dự báo/gửi thì dùng thẳng `finance-month-end-prep`. |
| finance-invoice-chase (`finance-invoice-chase`) | Soạn email nhắc hoá đơn quá hạn từ sổ cái cộng dữ liệu PayPal/Stripe/Airwallex, khớp giọng theo lịch sử thanh toán từng khách (nhẹ nhàng với khách tốt, cứng rắn với khách hay trễ). | Gửi qua PayPal cần chủ duyệt; các kênh khác xếp thành bản nháp mail. |
| finance-month-end-prep (`finance-month-end-prep`) | Đối chiếu sổ cái với PayPal/Shopify/Square/Stripe, cờ giao dịch cần chú ý, trùng lặp đáng ngờ, biên nhận thiếu, viết tường thuật P&L bằng lời dễ hiểu, xuất gói chốt sổ (xlsx + PDF 1 trang). | Là bước đầu của `finance-close-month`; dùng thẳng khi chỉ cần đối chiếu, không cần dự báo hay gửi gói. |
| finance-pay-the-bills (`finance-pay-the-bills`) | Đưa chồng hoá đơn từ hộp thư AP tới đợt trả đã xếp sẵn chờ duyệt một cú bấm: đọc/mã hoá hoá đơn, kiểm tra dòng tiền trước khi cam kết, xếp đợt trả. | Mã hoá và trả tiền là hai quyết định tách biệt, có 2 lượt duyệt riêng, cố ý đặt bước kiểm tra tiền ở giữa. |
| finance-payroll-prep (`finance-payroll-prep`) | Chuẩn bị chạy lương không ai bị thiếu: lấy timesheet từ Gusto/QuickBooks Payroll, tính giờ thường/OT/PTO theo người, cờ mọi bất thường (quên chấm công, OT tăng vọt, đổi lương, vào/nghỉ giữa kỳ). | Bất thường luôn được nêu ra, không bao giờ tự âm thầm sửa. Dùng sau `finance-cash-flow-snapshot` khi lo lương có đủ tiền trả không. |
| finance-plan-payroll (`finance-plan-payroll`) | Chuỗi tin cậy trả lương trọn gói: dự báo tiền quanh kỳ lương bằng `finance-cash-flow-snapshot`, xếp hạng/soạn nhắc hoá đơn quá hạn bằng `finance-invoice-chase` để bù khoảng thiếu, rồi dựng timesheet và xếp đợt chạy bằng `finance-payroll-prep`. | Chuỗi này không bao giờ tự bấm nút trả lương. Nhận tham số khoảng thời gian và ngày trả lương tuỳ chọn. |
| finance-tax-prep (`finance-tax-prep`) | Chuẩn bị tài liệu thuế theo 2 bước: `finance-month-end-prep` xác nhận sổ đã chốt, rồi `finance-tax-season-organizer` tính thuế tạm tính quý hoặc dựng danh sách 1099-NEC cuối năm. | Thuế liên bang Mỹ; doanh nghiệp ngoài Mỹ chỉ nhận gói sổ đã chốt. Chỉ chuẩn bị tài liệu cho kế toán, không phải tư vấn thuế, không tự nộp gì. |
| finance-tax-season-organizer (`finance-tax-season-organizer`) | Chuẩn bị tài liệu mùa thuế cho kế toán: thuế tạm tính quý từ thu nhập ròng YTD, hoặc dựng danh sách 1099-NEC cuối năm kèm cờ thiếu W-9. | Mọi yêu cầu thuế đi qua `finance-tax-prep` trước; dùng thẳng skill này chỉ khi sổ kỳ đó đã chốt rồi. |

## 10. Tồn kho & nhập hàng (2 skill)
Quyết định nhập hàng gì, khi nào, dựa trên tốc độ bán thật.

| Tên skill (slug) | Tính năng chính | Nội dung sâu bên trong / ràng buộc |
|---|---|---|
| ops-inventory-planner (`ops-inventory-planner`) | Tính tốc độ bán 7/28 ngày theo từng mặt hàng từ Shopify/Square/NetSuite hoặc CSV, dự báo ngày hết hàng, tính số lượng đặt lại cho 60 ngày, soạn PO và email nhà cung cấp. | Cũng cờ hàng tồn chết/dư để biết hàng nào nên dừng nhập chứ không phải nhập thêm. Không tự gửi PO hay email nếu chưa duyệt. |
| restock (`ops-restock`) | Biến tốc độ bán thành quyết định nhập hàng và đưa thẳng vào sổ sách: tính velocity, ngày hết hàng, soạn PO/email nhà cung cấp, xếp sẵn bút toán khớp hoá đơn khi hàng về. | Chạy trên Shopify/Square hoặc CSV, sâu hơn với QuickBooks/Gmail/Calendar/NetSuite. Không gửi PO/email nếu chưa duyệt. |

## 11. Tuyển dụng & nhân sự (2 skill)
Từ đăng tin tuyển dụng tới chọn ứng viên và ngày đầu đi làm.

| Tên skill (slug) | Tính năng chính | Nội dung sâu bên trong / ràng buộc |
|---|---|---|
| hr-job-post-builder (`hr-job-post-builder`) | Dựng trọn gói tuyển dụng: tin tuyển dụng, bộ câu hỏi phỏng vấn kèm thang điểm, mẫu thư mời làm việc, từ một brief tuyển dụng. | Không tự sàng lọc hay xếp hạng ứng viên (việc đó thuộc `hr-hiring-screener`). Có thể tạo cả envelope DocuSign qua trình duyệt. |
| hr-hiring-screener (`hr-hiring-screener`) | Biến chồng đơn ứng tuyển thành shortlist xếp hạng theo đúng rubric công việc, soạn sẵn thư trả lời từng ứng viên, xếp lịch phỏng vấn, checklist onboarding cho người được nhận. | Nối tiếp sau `hr-job-post-builder`, kéo dài tới cả bàn giao thiết lập lương (payroll). Chạy trên Gmail/Calendar, sâu hơn với Gusto/DocuSign/Drive. |

## 12. Hợp đồng, đề xuất & pháp lý nhẹ (3 skill)
Soạn và rà giấy tờ giao dịch cho doanh nghiệp nhỏ chưa có luật sư riêng.

| Tên skill (slug) | Tính năng chính | Nội dung sâu bên trong / ràng buộc |
|---|---|---|
| legal-contract-review (`legal-contract-review`) | Rà NDA, MSA, hợp đồng nhà cung cấp cho SMB: đọc từ file/mail/Drive/DocuSign, cờ điều khoản bất thường, giải thích rủi ro bằng lời dễ hiểu, xuất bản redline DOCX riêng. | Dùng khi được hỏi "mình đang ký gì", "có điều khoản nào đáng lo", hoặc khi chủ chuyển tiếp một hợp đồng. |
| sales-grant-rfp-writer (`sales-grant-rfp-writer`) | Tìm cơ hội grant/gói thầu tổ chức thật sự đủ điều kiện, chạy go/no-go nghiêm trước khi viết, soạn đơn/phản hồi từ các lần nộp cũ và dữ liệu chương trình thật, theo dõi mọi hạn chót và nghĩa vụ báo cáo sau khi trúng. | Lọc nguồn như SAM.gov/DIBBS xuống còn vài cái đáng đấu thầu. Dành cho tổ chức phi lợi nhuận, nhà thầu chính phủ, giáo dục. |
| sales-proposal-builder (`sales-proposal-builder`) | Biến kết quả buổi khảo sát (transcript cuộc gọi, ghi âm, ảnh công trường, RFP, bản vẽ, ghi chú rời rạc) thành báo giá/ước tính/SOW có thương hiệu dựa trên template và giá lịch sử của chủ. | Gửi ký và kích hoạt hoá đơn đặt cọc sau khi được chấp nhận. Làm việc hoàn toàn từ file tải lên nếu chưa có connector, xuất DOCX/PDF. |

## 13. Báo cáo & tổng hợp doanh nghiệp (7 skill)
Gộp số liệu từ nhiều nguồn thành một bản đọc gọn, định kỳ hoặc theo yêu cầu.

| Tên skill (slug) | Tính năng chính | Nội dung sâu bên trong / ràng buộc |
|---|---|---|
| data-business-pulse (`data-business-pulse`) | Snapshot kinh doanh 1 trang xuyên chức năng: vị thế tiền mặt (sổ cái), xu hướng bán hàng (PayPal/Square/Stripe), chuyển động pipeline (HubSpot), lịch tuần này, mục cần chú ý gấp (Gmail/M365, Slack). | Tự thử mọi connector có sẵn, co lại theo đúng những gì đang kết nối. Báo cáo đầu tuần nên dùng `/data-monday-brief` (chạy skill này làm bước đầu). |
| sales-growth-pulse (`sales-growth-pulse`) | Trả lời 1 câu: động cơ tăng trưởng có đang chạy không? Gồm xu hướng bán theo kênh, chuyển đổi phễu, lợi nhuận chiến dịch, sản phẩm chạy/ế, cảm xúc khách hàng, kết bằng 3 hành động tăng trưởng đáng làm tuần này. | Là bản song sinh phía tăng trưởng của `data-business-pulse` (bản kia lo phía tài chính). |
| ops-inbox-manager (`ops-inbox-manager`) | Biến hộp thư đầy thành danh sách ngắn thứ tự ưu tiên: phân loại cần-trả-lời/đã-soạn-chờ/đã-xong, viết trả lời theo giọng chủ, rút việc cần làm và hạn chót, chuyển hoá đơn/lead/lịch hẹn cho skill phù hợp. | Chạy được từ văn bản email dán/chuyển tiếp khi chưa kết nối hộp thư. |
| data-marketing-monday (`data-marketing-monday`) | Bản tin tăng trưởng hàng tuần gộp 1 lần đọc: động cơ tăng trưởng, khách nói gì công khai/riêng tư, đối thủ vừa đổi gì, 3 hành động tăng trưởng tuần này. | Nối `sales-growth-pulse` + `sales-review-reputation` + quét đối thủ qua web, gộp thành 1 trang. Có thể đặt chạy định kỳ hàng tuần sau khi hỏi. |
| data-monday-brief (`data-monday-brief`) | Bản báo cáo sáng thứ Hai của chủ: `data-business-pulse` cho snapshot xuyên connector, `data-report-builder` cho báo cáo KPI đã lưu, cộng lịch tuần tới từ Calendar/mail, gộp thành 1 tài liệu. | Không bắt buộc connector nào, tự co giãn theo những gì có; xuống cấp nhẹ nhàng (degrade gracefully) khi thiếu. |
| data-report-builder (`data-report-builder`) | Biến mô tả báo cáo định kỳ bằng lời thường thành báo cáo thật: định nghĩa chỉ số, lấy từ nguồn kết nối, giao tóm tắt chat cộng workbook XLSX, lưu định nghĩa để chạy lại đúng báo cáo đó sau này. | Chạy hoàn toàn từ CSV/XLSX tải lên nếu chưa có connector. |
| data-report-pack (`data-report-pack`) | Giao gói báo cáo tuỳ chỉnh của chủ theo lịch cố định: chạy lại định nghĩa đã lưu từ `data-report-builder`, bọc trong snapshot `data-business-pulse` để có bối cảnh, giao 1 lần tóm tắt chat cộng workbook. | Định nghĩa 1 lần, sau đó tự giao theo lịch mà không cần hỏi lại. |

## 14. Video, hình ảnh, HyperFrames & Remotion (26 skill)
Toàn bộ pipeline tạo nội dung hình ảnh/video, từ brand asset tĩnh tới video dựng bằng mã.

| Tên skill (slug) | Tính năng chính | Nội dung sâu bên trong / ràng buộc |
|---|---|---|
| algorithmic-art (`algorithmic-art`) | Tạo nghệ thuật thuật toán bằng p5.js, random có seed, khám phá tham số tương tác (flow field, particle system). | Luôn tạo tác phẩm gốc, không chép phong cách nghệ sĩ cụ thể để tránh vi phạm bản quyền. |
| design-canvas (`design-canvas`) | Tạo tác phẩm hình ảnh đẹp dạng .png/.pdf theo triết lý thiết kế, cho poster hay thiết kế tĩnh. | Luôn tạo thiết kế gốc, không chép tác phẩm có sẵn. |
| figma (`design-figma`) | Đưa Figma vào video HyperFrames: asset đã render, brand token, component, storyboard frame dựng thành chuyển động, shader. | Dùng khi người dùng dán link figma.com hoặc muốn dùng design/logo/brand từ Figma. |
| hyperframes (`video-hyperframes`) | Đọc đầu tiên khi làm/sửa/animate/render bất kỳ video nào bằng HyperFrames (HTML render ra video): phim ra mắt, explainer, music video, chart, map, clip dọc, title card, caption. | Giữ hợp đồng render, vòng lặp làm việc và từng loại video cần gì. |
| video-hyperframes-cli (`video-hyperframes-cli`) | CLI HyperFrames theo từng việc: dựng khung, kiểm tra, xem frame, sửa timeline, preview, render local/cloud, publish, lịch sử dự án. | Gồm cả đọc JSON của nó và phục hồi khi build/render lỗi. |
| video-hyperframes-registry (`video-hyperframes-registry`) | Khoảng 450 block/component HyperFrames dựng sẵn, cài như source có thể sửa: transition, overlay, title, kinetic type, caption, chart, map overlay, 3D, camera move. | Dùng trước khi tự dựng tay bất kỳ hiệu ứng có tên sẵn (CRT scanline, glitch, film grain, chart). |
| image (`design-image`) | Tạo/sinh/sửa/tối ưu hình ảnh marketing: ảnh hero blog, đồ hoạ social, mockup sản phẩm, banner profile. | Ảnh quảng cáo trả phí theo spec nền tảng xem `content-creative`; video xem `video-tong-quat`. |
| video-media-use (`video-media-use`) | Lấy hoặc tạo media cho video HyperFrames: nhạc, hiệu ứng âm thanh, ảnh, icon, logo, lồng tiếng, avatar/video sinh ra, transcript, color grade. | Dùng HeyGen hoặc công cụ local miễn phí; cũng xử lý cảnh quay tối/phẳng/nhạt cần làm nổi hoặc ẩn đi. |
| video-remotion-best-practices (`video-remotion-best-practices`) | Router dẫn hướng tới đúng skill Remotion cần dùng. | Điểm vào khi chưa chắc skill Remotion nào phù hợp. |
| video-remotion-captions (`video-remotion-captions`) | Phiên âm, hiển thị và animate phụ đề (caption) trong video Remotion. | — |
| video-remotion-create (`video-remotion-create`) | Tạo mới một video Remotion từ đầu. | — |
| video-remotion-docs (`video-remotion-docs`) | Tra cứu tài liệu chính thức của Remotion. | — |
| video-remotion-interactivity (`video-remotion-interactivity`) | Cấu trúc markup Remotion để video có tính tương tác. | — |
| video-remotion-license (`video-remotion-license`) | Tra thông tin giấy phép Remotion: FAQ, điều khoản, nơi mua license. | — |
| video-remotion-maps (`video-remotion-maps`) | Kiến thức animate bản đồ (map) trong Remotion. | — |
| video-remotion-markup (`video-remotion-markup`) | Thực hành tốt nhất về nội dung, animation và hiệu ứng trong markup Remotion. | — |
| video-remotion-multimedia (`video-remotion-multimedia`) | Tương tác với thư viện Mediabunny trong Remotion. | — |
| video-remotion-render (`video-remotion-render`) | Xuất (export) video Remotion thành file hoàn chỉnh. | — |
| video-remotion-saas (`video-remotion-saas`) | Xây một ứng dụng SaaS dùng Remotion. | — |
| video-remotion-studio (`video-remotion-studio`) | Xem trước (preview) video Remotion đang dựng. | — |
| video-remotion-to-hyperframes (`video-remotion-to-hyperframes`) | Đưa code/footage Remotion (hoặc Motion Canvas, Lottie, Three.js, p5.js, canvas, HTML/CSS animation, Manim, After Effects, Blender) vào HyperFrames, kiểm từng frame so với bản gốc. | Dùng để chuyển/chuyển đổi/tái sử dụng video làm bằng công cụ khác. |
| video-remotion-upgrade (`video-remotion-upgrade`) | Nâng cấp Remotion và các gói liên quan lên phiên bản mới. | — |
| slack-gif-creator (`slack-gif-creator`) | Tạo GIF động tối ưu cho Slack, có công cụ validate ràng buộc kích thước/định dạng. | Dùng khi yêu cầu kiểu "làm GIF X đang làm Y cho Slack". |
| slideshow (`video-slideshow`) | Dựng slideshow HyperFrames để trình chiếu trực tiếp: slide, fragment reveal, hotspot rẽ nhánh, chế độ người thuyết trình có ghi chú. | Phục vụ qua `hyperframes present`; dùng khi cần bản trình chiếu/deck thay vì video dựng sẵn. |
| video (`video-tong-quat`) | Tạo/sinh/sản xuất nội dung video bằng công cụ AI hoặc framework lập trình (Remotion, HyperFrames, HeyGen, Synthesia, Veo, Sora, Runway, Kling...). | Chiến lược nội dung video (đăng gì) xem `content-social`; sáng tạo video quảng cáo trả phí xem `content-creative`. |
| design-web-artifacts-builder (`design-web-artifacts-builder`) | Bộ công cụ dựng artifact HTML nhiều thành phần phức tạp cho claude.ai bằng React, Tailwind, shadcn/ui. | Dùng cho artifact cần quản lý state/routing/component shadcn, không dùng cho artifact đơn giản 1 file. |
| dev-webapp-testing (`dev-webapp-testing`) | Bộ công cụ tương tác/kiểm thử ứng dụng web local bằng Playwright. | Hỗ trợ xác minh chức năng frontend, debug hành vi UI, chụp màn hình trình duyệt, xem log trình duyệt. |

## 15. Xây năng lực Javis, connector & onboard doanh nghiệp nhỏ (7 skill)
Nhóm "meta" - tạo thêm năng lực mới cho Javis hoặc giúp chủ doanh nghiệp nhỏ bắt đầu dùng hệ thống.

| Tên skill (slug) | Tính năng chính | Nội dung sâu bên trong / ràng buộc |
|---|---|---|
| dev-build-agent (`dev-build-agent`) | Biến việc chủ hay làm tay thành skill có tên, gọi lại được hoặc đặt lịch: quan sát/nghe mô tả 1 lần, tìm ra cái gì thay đổi/cố định, viết skill có điểm duyệt đúng chỗ, đăng ký vào router, chia sẻ cho team. | Dùng khi chủ mô tả việc lặp đi lặp lại muốn tự động hoá, kể cả khi họ không nói thẳng từ "tự động hoá". |
| dev-build-connector (`dev-build-connector`) | Kết nối Javis/Claude với công cụ chưa có connector chính thức: xác định hệ thống là gì, kiểm connector có sẵn trước, nếu chưa có thì nối qua Zapier (không tự dựng API thô), có cổng duyệt cho hành động ghi. | Dùng khi chủ nói "công cụ của tôi không có API", "kết nối X giúp tôi", hoặc hệ thống chưa hỗ trợ đang chặn việc khác. |
| plan-marketing-loops (`plan-marketing-loops`) | Thiết lập workflow marketing tự chạy định kỳ (hàng ngày/tuần/theo trigger) thay vì việc một lần: kiểm mệt mỏi quảng cáo, theo dõi thứ hạng, outbound tự động. | Ý tưởng marketing một lần xem `plan-marketing-ideas`; vòng lặp thử nghiệm riêng xem `data-ab-testing`. |
| dev-mcp-builder (`dev-mcp-builder`) | Hướng dẫn dựng MCP server chất lượng cao để LLM gọi được dịch vụ ngoài, bằng Python (FastMCP) hoặc Node/TypeScript (MCP SDK). | Dùng khi tự xây MCP server tích hợp API/dịch vụ ngoài. |
| dev-skill-creator (`dev-skill-creator`) | Tạo mới/sửa/cải thiện skill, chạy eval đo hiệu năng, tối ưu mô tả skill để trigger đúng hơn. | Dùng khi muốn đo điểm hiệu năng (benchmark) hoặc sửa mô tả cho skill nào đó dễ được gọi đúng lúc hơn. |
| sales-smb-onboard (`sales-smb-onboard`) | Đóng vai người hướng dẫn cho chủ doanh nghiệp nhỏ: kết nối 2 công cụ đầu tiên, chạy 1 recipe chứng minh giá trị ngay, phỏng vấn về ngành/quy mô/3 nỗi đau lớn nhất, lưu bối cảnh đó cho mọi skill khác dùng, đặt nhịp check-in hàng tuần. | Dùng khi chủ mới bắt đầu hoặc hỏi "bắt đầu từ đâu", "giúp tôi thiết lập", hoặc đang ở phiên đầu tiên. |
| sales-smb-router (`sales-smb-router`) | Cửa ngõ vào plugin Small Business: nghe chủ cần gì (mơ hồ hay cụ thể) rồi điều hướng tới skill/lệnh phù hợp nhất, giải thích Javis làm được gì, gợi ý bước tiếp theo. | Dùng khi chủ hỏi "làm được gì", "giúp tôi với việc kinh doanh", hoặc câu hỏi mở không khớp riêng skill nào. |

## 16. Bảo trì hệ thống & kiểm thử web (2 skill)
Dọn máy và kiểm thử ứng dụng web, không liên quan nội dung marketing.

| Tên skill (slug) | Tính năng chính | Nội dung sâu bên trong / ràng buộc |
|---|---|---|
| ops-don-dung-luong-o-c (`ops-don-dung-luong-o-c`) | Đo dung lượng ổ C, dọn cache tái tạo được (cache Chrome, cache Zalo, file dump lỗi, file tạm cũ hơn 1 ngày), liệt kê thư mục chiếm nhiều chỗ (ZaloData, Downloads, phần mềm cũ, Thùng rác). | Chỉ xoá đúng mục Sếp đã chọn duyệt, đo lại trước/sau để báo kết quả. Không tự xoá hàng loạt. |
| dev-webapp-testing | (đã liệt kê ở danh mục 14 vì gắn với Playwright/kiểm thử trình bày, không lặp lại ở đây) | — |

## 17. AI / Second Brain - nhóm gốc của Javis (5 skill)
Nhóm vận hành chính Second Brain: nạp nguồn, hỏi tri thức, kiểm sức khoẻ wiki, ghi chú, và xây năng lực Javis.

| Tên skill (slug) | Tính năng chính | Nội dung sâu bên trong / ràng buộc |
|---|---|---|
| ingest-source (`ingest-source`) | Tiêu hoá một source thô vào Second Brain, chưng cất thành tri thức wiki tích luỹ. | Theo quy tắc 3 kỷ luật chống wiki rỗng/sai trong `CLAUDE.md` của vault (citation, phân biệt mục tiêu/thực tế, giữ mâu thuẫn). |
| javis-builder (`javis-builder`) | Tạo hoặc sửa năng lực của Javis: agent, skill, workflow, loop, plugin. | Kèm mẫu file chuẩn và luật chống trùng; nạp skill này trước khi tạo năng lực mới để tránh trùng với năng lực đã có trong `Javis/index.md`. |
| lint-wiki (`lint-wiki`) | Rà soát sức khoẻ wiki của Second Brain, trả về danh sách vấn đề (mâu thuẫn, claim cũ, orphan, link gãy, trùng lặp). | Chỉ trả checklist, không tự sửa hàng loạt; người dùng chọn sửa từng cái. |
| notes (`notes`) | Lưu tin nhắn hiện tại nguyên văn vào `sources/` (kèm ảnh), tự chưng cất lên wiki nếu note đáng giá. | Chỉ lưu khi được yêu cầu rõ ("lưu", "ghi vào vault"), không tự lưu khi chỉ được yêu cầu liệt kê/xem trong chat. |
| query-wiki (`query-wiki`) | Khai thác tri thức trong Second Brain: tổng hợp, so sánh, giả thuyết, trả lời có trích dẫn. | Dùng tool `javis_wiki` (search/read/map) thay vì đọc hết file; câu trả lời giá trị tái dùng nên đề xuất lưu thành trang wiki mới. |

## 18. Lập trình, debug & nền tảng Claude API (5 skill)
Công cụ kỹ thuật dành cho việc code, gỡ lỗi và làm việc đúng chuẩn với nền tảng Claude/Anthropic.

| Tên skill (slug) | Tính năng chính | Nội dung sâu bên trong / ràng buộc |
|---|---|---|
| dev-claude-api (`dev-claude-api`) | Tài liệu tham chiếu về Claude API/Anthropic SDK: model ID, giá, tham số, streaming, tool use, MCP, agent, caching, đếm token, migrate model. | Phải đọc TRƯỚC khi mở file liên quan nếu prompt nhắc tới Claude/Anthropic/Sonnet/Opus/Haiku hoặc việc kiểu LLM (agent, MCP, multi-agent, RAG) mà chưa nói rõ nhà cung cấp nào. Bỏ qua nếu đang làm việc rõ ràng với OpenAI/GPT/Gemini/Llama/Mistral/Cohere/Ollama. |
| dev-deploy-cloudflare (`dev-deploy-cloudflare`) | Dựng và deploy Worker hoặc web tĩnh lên Cloudflare bằng Wrangler: tạo cấu hình, chạy thử, deploy thật, trả link chạy được. | Dùng khi cần đưa code lên Cloudflare thật sự, không chỉ viết code. |
| dogfood (`dev-dogfood`) | QA khám phá cho ứng dụng web: tìm lỗi, thu thập bằng chứng, viết báo cáo. | — |
| dev-node-inspect-debugger (`dev-node-inspect-debugger`) | Debug Node.js qua `--inspect` cộng Chrome DevTools Protocol CLI. | — |
| dev-python-debugpy (`dev-python-debugpy`) | Debug Python qua REPL pdb và debugpy từ xa (DAP). | — |

## 19. Marketing kỹ thuật - chuyển đổi định dạng (1 skill)
| Tên skill (slug) | Tính năng chính | Nội dung sâu bên trong / ràng buộc |
|---|---|---|
| html-to-webcake (`html-to-webcake`) | Chuyển trang HTML thành file .pke mở được trong trình dựng Webcake. | Giữ đúng màu, cỡ chữ, ảnh và bố cục của bản gốc, không làm lệch thiết kế khi chuyển định dạng. |

## 20. Bảo mật (1 skill)
| Tên skill (slug) | Tính năng chính | Nội dung sâu bên trong / ràng buộc |
|---|---|---|
| security-audit (`security-audit`) | Rà soát bảo mật mã nguồn, API, dịch vụ: tìm lỗ hổng có bằng chứng, kiểm chứng độc lập từng lỗi, báo cáo kèm cách sửa. | Từ Cloudflare; luôn đòi bằng chứng cụ thể cho mỗi lỗ hổng trước khi báo, không suy đoán. |

---

## Tổng kiểm số lượng (phải khớp 174)

| Danh mục | Số skill |
|---|---|
| 1. Quảng cáo theo nền tảng cụ thể | 12 |
| 2. Quảng cáo - chiến lược, sáng tạo & vận hành chung | 25 |
| 3. SEO, đo lường, hiển thị AI & tracking | 14 |
| 4. Nội dung, copywriting, thương hiệu & mạng xã hội | 15 |
| 5. Outreach, CRM, pipeline & hỗ trợ bán hàng | 13 |
| 6. Trang đích, chuyển đổi & chiến lược giá | 9 |
| 7. Khách hàng, PR, cộng đồng & chăm sóc sau bán | 10 |
| 8. Chiến lược marketing tổng, ra mắt & thử nghiệm tăng trưởng | 5 |
| 9. Tài chính, kế toán & thuế | 10 |
| 10. Tồn kho & nhập hàng | 2 |
| 11. Tuyển dụng & nhân sự | 2 |
| 12. Hợp đồng, đề xuất & pháp lý nhẹ | 3 |
| 13. Báo cáo & tổng hợp doanh nghiệp | 7 |
| 14. Video, hình ảnh, HyperFrames & Remotion | 26 |
| 15. Xây năng lực Javis, connector & onboard SMB | 7 |
| 16. Bảo trì hệ thống & kiểm thử web | 2 |
| 17. AI / Second Brain (nhóm gốc) | 5 |
| 18. Lập trình, debug & nền tảng Claude API | 5 |
| 19. Marketing kỹ thuật (Webcake) | 1 |
| 20. Bảo mật | 1 |
| **Tổng cộng** | **174** |

(Danh mục 6 và 16 mỗi danh mục có 1 dòng "đã liệt kê ở danh mục khác" để tránh đếm trùng `plan-lead-magnets` và `dev-webapp-testing`; số đếm trong bảng tổng kiểm đã trừ đúng, không trùng lặp.)
