---
type: wiki
status: active
tags: [wiki, javis-he-thong]
created: 2026-12-27
updated: 2026-12-27
---

# Danh mục Skill Javis theo nhóm việc

> Mục đích: sếp có 174 skill, không nhớ cái nào dùng cho cái gì. File này gom lại theo
> NHÓM VIỆC thực tế thay vì ABC, để mở ra là biết ngay nên gọi skill nào.
> Nguồn gốc: chưng cất từ `Javis/index.md` (tự sinh, đừng sửa tay) ngày 2026-12-27.
> Gọi 1 skill: nói đúng việc cần làm, Javis tự match theo mô tả, hoặc gọi thẳng tên trong `()`.

## 0. Đang dùng thật cho công ty sếp (ads Facebook/TikTok)
4 agent đã có sẵn, 3 workflow đang chạy:
- **Chuyên viên số liệu** (`qc-phan-tich-so-lieu`) - đọc số liệu quảng cáo, dùng skill `ops-xlsx`, `notes`.
- **Hoàng_Digital_Marketing / Chuyên viên quảng cáo** (`qc-phan-tich-quang-cao`) - phân tích, tối ưu quảng cáo, dùng cả cụm skill `ads-*`.
- **Kiểm chứng độc lập (quảng cáo)** (`qc-kiem-chung`) - soát lại số liệu/kết luận trước khi báo cáo, dùng `grounded-citations`, `dev-verification-before-completion`.
- **Javis Core** (`javis-core`) - trợ lý chính, chưa gắn workflow nào.
- Workflow: **Báo cáo quảng cáo tuần**, **Đọc Search Console hàng tháng**, **Săn ngân sách lãng phí** - đều chạy 2 bước [số liệu -> quảng cáo], có kiểm chứng độc lập.
- ⚠️ 2 agent chưa có workflow nào gắn vào: `javis-core`, `qc-kiem-chung` (bình thường, không phải lỗi).

## 1. Quảng cáo trả phí (Ads) - nhóm lớn nhất, ~45 skill
Việc hàng ngày của công ty sếp nằm hết ở đây.
- **ads-tong-quat / ads-paid** - làm quảng cáo nói chung trên Google/Meta/TikTok/LinkedIn... (đầu mối, gọi khi chưa biết gọi skill con nào).
- **ads-audit** - audit toàn bộ tài khoản quảng cáo đa nền tảng, có số liệu kiểm chứng.
- **ads-meta** - audit riêng Meta Ads (Facebook/Instagram): Pixel, Advantage+, đa dạng creative.
- **ads-tiktok** - audit riêng TikTok Ads: Pixel, Smart+, TikTok Shop, GMV Max, Spark Ads.
- **ads-google** - audit Google Ads: Search, Shopping, PMax, Demand Gen.
- **ads-budget** - lên/soát phân bổ ngân sách, bidding, ROAS mục tiêu.
- **ads-math** - tính CPA/CPL/CPC/CPM/ROAS/MER, điểm hoà vốn.
- **ads-optimize** - đề xuất đổi bid/ngân sách có thể hoàn tác, kèm giả thuyết đối chứng.
- **ads-monitor** - theo dõi pacing, hiệu suất, creative fatigue hàng tuần.
- **ads-report** - xuất báo cáo khách hàng (Markdown/HTML/PDF) từ số liệu đã kiểm chứng.
- **ads-creative** - audit chữ/ảnh/video quảng cáo, độ đa dạng creative.
- **ads-create** - viết ý tưởng + nội dung quảng cáo từ hồ sơ thương hiệu (chỉ chữ).
- **ads-generate** - render file ảnh quảng cáo thật từ brief đã duyệt.
- **ads-photoshoot** - tạo ảnh sản phẩm từ ảnh gốc đã có quyền dùng.
- **ads-dna** - rút hồ sơ thương hiệu/offer công khai từ website (brand DNA).
- **ads-landing** - audit trang đích quảng cáo (message match, UX mobile, form).
- **ads-launch** - soạn kế hoạch launch chiến dịch + apply plan (cần duyệt).
- **ads-setup** - onboard khách hàng ads mới (KPI, nguồn dữ liệu, quyền truy cập).
- **ads-competitor** - nghiên cứu quảng cáo/landing page đối thủ.
- **ads-research** - làm mới dữ liệu nghiên cứu/benchmark ads đã cũ.
- **ads-server-side-tracking** - audit tracking phía server (sGTM, Meta CAPI, TikTok Events API).
- **ads-attribution** - audit attribution đa nền tảng, GA4, cửa sổ báo cáo.
- **ads-test** - thiết kế 1 A/B test quảng cáo (giả thuyết, cỡ mẫu, power).
- **ads-validate** - validate bundle JSON audit ads trước khi dùng.
- **ads-monitor, ads-plan** - lập chiến lược/media plan tổng thể.
- Theo nền tảng khác (ít dùng hơn với sếp nhưng có sẵn): **ads-amazon, ads-apple, ads-linkedin, ads-microsoft, ads-pinterest, ads-reddit, ads-snapchat, ads-x, ads-youtube**.
- **content-creative** - sinh/lặp creative quảng cáo (headline, mô tả...) nói chung.
- **ads-manager** - "ads agent" đọc hiệu suất TikTok trực tiếp, tự đề xuất.
- **data-attribution** - xác định kênh nào thực sự ra chuyển đổi/doanh thu.
- **data-conversion-tracking** - setup/audit/sửa tracking chuyển đổi website.
- **data-analytics** - setup/audit đo lường & tracking tổng thể.
- **seo-aso** - audit/tối ưu trang App Store, Google Play.

## 2. Content, Social, SEO, PR - ~28 skill
- **content-social** - viết/lên lịch content LinkedIn, X, Instagram, TikTok, Facebook + social listening.
- **content-social-engine** - vận hành content như 1 bộ máy thường trực: lịch đăng, giọng văn, ảnh Canva, duyệt trước khi đăng.
- **data-content-strategy / content-strategy** - lên chiến lược nội dung, chọn viết gì tiếp theo.
- **content-copywriting** - viết/sửa copy trang web (trang chủ, landing...).
- **content-copy-editing** - biên tập, làm mới copy marketing cũ.
- **seo-audit** - audit SEO kỹ thuật, tại sao tụt hạng, core web vitals.
- **seo-ai-visibility** - audit cả SEO cổ điển lẫn "có xuất hiện trong câu trả lời AI không" (GEO/AEO).
- **seo-ai** - tối ưu để được AI trích dẫn (ChatGPT, Perplexity...).
- **seo-schema-markup** - thêm/sửa structured data (JSON-LD) để lên rich snippet.
- **seo-programmatic-pages** - tạo hàng loạt trang SEO theo template (vd theo thành phố).
- **seo-site-architecture** - quy hoạch sitemap, điều hướng, cấu trúc URL.
- **seo-link-building** - đi backlink, được nhắc tới từ nơi khác.
- **seo-directory-submissions** - nộp sản phẩm lên các directory startup/SaaS/AI.
- **content-public-relations** - PR, liên hệ báo chí, xử lý khủng hoảng truyền thông.
- **content-influencer-marketing** - hợp tác KOL/influencer.
- **content-community-marketing** - xây dựng & tận dụng cộng đồng online.
- **plan-events** - lên kế hoạch webinar, sự kiện, tài trợ.
- **plan-co-marketing** - tìm đối tác co-marketing, chiến dịch chung.
- **plan-marketing-ideas** - brainstorm ý tưởng marketing cho SaaS/phần mềm.
- **plan-marketing** - viết kế hoạch marketing tổng thể cho khách hàng/công ty.
- **plan-marketing-psychology** - áp dụng tâm lý học hành vi vào marketing (anchoring, social proof...).
- **plan-marketing-council** - mô phỏng hội đồng nhiều chuyên gia góp ý 1 vấn đề marketing.
- **plan-marketing-loops** - thiết lập quy trình marketing tự chạy lặp lại.
- **plan-launch** - lên kế hoạch ra mắt sản phẩm/tính năng mới.
- **design-brand-guidelines** - áp màu/font thương hiệu Anthropic vào tài liệu (mang tính minh hoạ).
- **design-brand-style** - lưu phong cách thương hiệu & sở thích hiển thị riêng của sếp.
- **plan-product-marketing** - tạo hồ sơ định vị sản phẩm/khách hàng mục tiêu (ICP) dùng chung cho các skill khác.
- **design-theme-factory** - áp theme màu/font có sẵn cho slide, doc, báo cáo, landing page.

## 3. Trang đích & Chuyển đổi (CRO) - ~10 skill
- **data-cro** - tối ưu chuyển đổi trang/form nói chung.
- **plan-popups** - tối ưu popup/modal/exit-intent thu lead.
- **sales-paywalls** - tối ưu màn hình nâng cấp/trả phí trong app.
- **plan-pricing** - quyết định giá, gói, Van Westendorp.
- **plan-offers** - thiết kế offer (value stack, bảo hành, khan hiếm, đặt tên gói).
- **sales-signup** - tối ưu luồng đăng ký/tạo tài khoản.
- **sales-onboarding** - tối ưu trải nghiệm sau đăng ký, activation.
- **plan-free-tools** - lên kế hoạch/xây free tool làm lead magnet.
- **plan-lead-magnets** - tạo lead magnet thu email.
- **research-competitors** - trang so sánh đối thủ / "alternative to" cho SEO.

## 4. Bán hàng, CRM, Outreach - ~17 skill
- **sales-cold-email** - viết & chạy cold outbound B2B, follow-up.
- **sales-outreach-composer** - viết outreach/follow-up theo đúng giọng văn của sếp, có duyệt trước khi gửi.
- **sales-prospecting** - tìm & xây danh sách khách hàng tiềm năng.
- **sales-lead-finder** - tìm danh sách prospect đáng liên hệ theo ICP.
- **sales-lead-triage** - chấm điểm lead inbound (HubSpot), xếp hạng ưu tiên.
- **sales-call-list** - lên danh sách gọi điện hôm nay (top-5 lead).
- **sales-revops** - vận hành lead lifecycle, bàn giao marketing -> sales.
- **sales-crm-autopilot** - tự cập nhật CRM (contact, deal) không cần mở tay.
- **sales-enablement** - tạo tài liệu bán hàng (deck, one-pager, battlecard).
- **sales-speed-to-lead** - đảm bảo lead inbound không bị bỏ sót, trả lời nhanh.
- **sales-proposal-builder** - biến note/cuộc gọi thành báo giá/proposal/SOW.
- **sales-grow-pipeline** - tự lấp đầy phễu bán hàng (nghiên cứu thị trường -> outreach).
- **sales-referrals** - chương trình giới thiệu/affiliate.
- **sales-reactivate** - kéo lại khách cũ đã im hơi lặng tiếng.
- **sales-review-reputation** - theo dõi & trả lời review Google/Yelp/Facebook, xử lý khách rời đi.
- **research-customer** - phỏng vấn khách hàng, nghiên cứu churn.
- **sales-churn-prevention** - giảm churn, flow huỷ, save offer.

## 5. Email & SMS - 2 skill
- **content-emails** - chuỗi email/drip campaign tự động.
- **content-sms** - chiến dịch SMS/MMS/WhatsApp.

## 6. Tài chính & vận hành SMB - ~25 skill
Nhóm này dành cho chủ doanh nghiệp nhỏ có kết nối sổ sách (Xero/QuickBooks...), phần lớn chưa áp dụng cho công ty sếp nhưng có sẵn khi cần.
- **data-business-pulse** - snapshot tổng quan 1 trang: tiền mặt, bán hàng, pipeline.
- **sales-growth-pulse** - trả lời "động cơ tăng trưởng có đang chạy tốt không".
- **data-monday-brief / data-marketing-monday** - bản tóm tắt đầu tuần (tiền, bán hàng, lịch tuần tới).
- **finance-cash-flow-snapshot** - dự báo dòng tiền từ công nợ phải thu/trả.
- **finance-month-end-prep** - đối chiếu sổ sách cuối tháng, viết P&L dễ hiểu.
- **finance-close-month** - chuỗi 3 bước chốt sổ tháng + dự báo + phân phối báo cáo.
- **finance-pay-the-bills / finance-ap-processor** - xử lý hoá đơn phải trả, lên lịch thanh toán.
- **finance-invoice-chase** - soạn email nhắc khách nợ quá hạn.
- **finance-payroll-prep / finance-plan-payroll** - chuẩn bị & duyệt chạy lương, phát hiện bất thường.
- **finance-tax-prep / finance-tax-season-organizer** - chuẩn bị hồ sơ thuế cho kế toán (không phải tư vấn thuế).
- **ops-inventory-planner / ops-restock** - tính khi nào cần nhập hàng lại, tồn kho chết.
- **data-report-builder / data-report-pack** - biến yêu cầu "báo cáo định kỳ" thành report thật, chạy lặp lại.
- **legal-contract-review** - rà NDA/MSA/hợp đồng nhà cung cấp cho SMB chưa có luật sư riêng.
- **sales-grant-rfp-writer** - tìm & viết hồ sơ xin tài trợ/đấu thầu.
- **hr-job-post-builder / hr-hiring-screener** - tạo tin tuyển dụng + lọc hồ sơ ứng viên.
- **content-internal-comms** - viết thông báo nội bộ.
- **ops-inbox-manager** - lọc hộp thư đầy thành việc thật sự cần làm.
- **sales-ticket-deflector** - trả lời khách/đơn hàng/refund tự động có duyệt.

## 7. Video, Thiết kế, Hình ảnh - ~22 skill
- **video-tong-quat** - tạo/sinh video bằng AI (HeyGen, Veo, Sora, Runway...) hoặc lập trình (Remotion/HyperFrames).
- **design-image** - tạo/sửa/tối ưu ảnh marketing.
- **video-hyperframes** (+ `video-hyperframes-cli`, `video-hyperframes-registry`) - làm video từ HTML render, hơn 450 block dựng sẵn.
- **video-media-use** - lấy/làm nhạc, SFX, ảnh, voiceover, color grade cho video HyperFrames.
- **design-figma** - đưa thiết kế Figma vào video HyperFrames.
- **video-slideshow** - dựng slide thuyết trình chạy trực tiếp (HyperFrames).
- **design-canva-creator** - thực thi cả chiến dịch từ brief đã duyệt: lịch đăng + ảnh Canva + caption.
- **design-canvas** - vẽ ảnh nghệ thuật .png/.pdf có gu thiết kế.
- **html-to-webcake** - chuyển trang HTML thành file .pke mở trong Webcake.
- **remotion-\*** (12 skill con: create, docs, render, studio, markup, captions, interactivity, maps, multimedia, saas, upgrade, license, best-practices, to-hyperframes) - bộ công cụ chi tiết để dựng/sửa/convert video bằng framework Remotion. Gọi `video-remotion-best-practices` trước nếu chưa rõ cái nào.

## 8. Lập trình, Dev, Bảo mật - ~11 skill
- **dev-deploy-cloudflare** - deploy Worker/web tĩnh lên Cloudflare bằng Wrangler.
- **dev-mcp-builder** - hướng dẫn tạo MCP server chất lượng cao.
- **dev-build-connector** - kết nối Claude với 1 dịch vụ chưa có connector chính thức.
- **dev-build-agent** - biến 1 việc sếp hay làm tay thành skill gọi lại được.
- **dev-webapp-testing** - test web app bằng Playwright (screenshot, log, debug UI).
- **dev-dogfood** - QA khám phá lỗi web app.
- **dev-node-inspect-debugger** - debug Node.js qua Chrome DevTools.
- **dev-python-debugpy** - debug Python qua pdb/debugpy.
- **security-audit** - rà bảo mật mã nguồn/API/dịch vụ, kiểm chứng độc lập từng lỗi.
- **design-web-artifacts-builder** - dựng artifact HTML nhiều component (React/Tailwind/shadcn).
- **dev-skill-creator** - tạo/sửa/đo hiệu năng skill khác.

## 9. AI & Wiki nội bộ Javis - 5 skill (nhóm "AI")
- **ingest-source** - tiêu hoá 1 nguồn thô vào Second Brain, chưng cất thành wiki.
- **query-wiki** - khai thác tri thức trong Second Brain, trả lời có trích dẫn.
- **lint-wiki** - rà sức khoẻ wiki (mâu thuẫn, orphan, link hỏng) - chỉ báo cáo, không tự sửa.
- **javis-builder** - tạo/sửa agent, skill, workflow, loop, plugin của Javis đúng chuẩn.
- **notes** - lưu tin nhắn hiện tại vào `sources/`, tự chưng cất lên wiki nếu đáng.

## 10. Khác
- **data-ab-testing** - lên kế hoạch/thiết kế A/B test tăng trưởng nói chung (không riêng ads).
- **sales-smb-onboard** - Javis đóng vai trainer, giúp SMB mới kết nối công cụ đầu tiên.
- **sales-smb-router** - cửa ngõ gợi ý skill phù hợp khi chủ doanh nghiệp chưa biết bắt đầu từ đâu.

---

## Workflow đang chạy (3)
| Tên | Các bước | Dùng để |
|---|---|---|
| Báo cáo quảng cáo tuần | số liệu -> quảng cáo | Gom số liệu tuần, ra báo cáo + việc cần làm, có kiểm chứng |
| Đọc Search Console hàng tháng | số liệu -> quảng cáo | Ra danh sách trang/từ khoá đáng làm tiếp |
| Săn ngân sách lãng phí | số liệu -> quảng cáo | Tìm nhóm quảng cáo tốn tiền không ra đơn |

## Plugin (công cụ nền, không phải "skill" để gọi bằng lời mà tự động chạy) - 35, trong đó 34 đang bật
Những cái sếp hay chạm tới nhất: `javis-schedule` (đặt lịch/nhắc hẹn), `javis-task` (giao việc Kanban), `javis-memory` (sửa trí nhớ qua chat), `javis-connect` (thêm MCP/API), `meta-ads-graph` + `meta-pages-graph` (đọc số liệu & quản lý Fanpage Facebook qua Graph API), `inbox-reply` (trả lời khách ở trang Hội thoại), `image-chatgpt` (tạo/xem ảnh). Toàn bộ danh sách 35 cái nằm trong `Javis/index.md` mục "Plugins" nếu sếp cần tra kỹ.

## Cách gọi 1 skill
Không cần nhớ tên chính xác - chỉ cần nói đúng việc cần làm (vd "soát lại ngân sách TikTok tuần này"), Javis tự khớp mô tả. Muốn ép đúng 1 skill thì gọi thẳng tên trong ngoặc `()` ở trên.
