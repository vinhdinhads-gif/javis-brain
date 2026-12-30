# Bảng tổng hợp 355 skill trong kho và phân tích trước khi chốt

Cập nhật: 29/12/2026 | Nguồn quét trực tiếp từ `skills/` và `agents/`.

-   Tổng số skill trong kho: **355** (không phải gần 400 như bản cũ 386)
-   Đang gắn cho 19 agent: **129** skill
-   Chưa gắn cho agent nào: **226** skill
-   Bảng file Excel/Sheets: `Javis/danh-sach-355-skill.csv`

## 1\. Thống kê theo nhóm chuyên môn

| Nhóm chuyên môn | Tổng | Đã gắn | Chưa gắn |
| --- | --- | --- | --- |
| `video-fk (flow/ai)` | 41 | 7 | 34 |
| `sales-crm` | 38 | 19 | 19 |
| `khac` | 37 | 10 | 27 |
| `ads-tong-quat` | 37 | 13 | 24 |
| `seo-tong-quat` | 34 | 4 | 30 |
| `strategy-research` | 23 | 14 | 9 |
| `design-brand` | 18 | 12 | 6 |
| `hermes-other` | 16 | 6 | 10 |
| `video-remotion` | 14 | 2 | 12 |
| `finance-ops` | 13 | 4 | 9 |
| `dev-ai` | 13 | 4 | 9 |
| `data-report` | 12 | 7 | 5 |
| `content` | 11 | 8 | 3 |
| `claude-other` | 10 | 0 | 10 |
| `ecc-other` | 10 | 2 | 8 |
| `system` | 7 | 3 | 4 |
| `email` | 5 | 4 | 1 |
| `content-social` | 4 | 3 | 1 |
| `video-hyperframes` | 3 |  | 3 |
| `video-khac` | 3 | 0 | 3 |
| `bds-chuyen-biet` | 3 | 3 | 0 |
| `hr` | 2 | 2 | 0 |
| `legal` | 1 |  | 1 |

## 2\. 355 skill chia theo tiền tố

| Tiền tố | Gồm | Tổng | Đã gắn | Đề xuất bỏ |
| --- | --- | --- | --- | --- |
| `ads-` | Quảng cáo trả phí | 38 | 14 | 7 |
| `content-` | Bài viết, social, email, PR | 21 | 13 | 0 |
| `video-` | Kịch bản, dựng, tạo video | 66 | 13 | 0 |
| `design-` | Thiết kế, thương hiệu, giao diện | 28 | 14 | 0 |
| `seo-` | Tìm kiếm tự nhiên | 35 | 4 | 0 |
| `plan-` | Kế hoạch, chiến lược marketing | 17 | 9 | 0 |
| `research-` | Nghiên cứu thị trường, đối thủ | 13 | 7 | 2 |
| `sales-` | Lead, tư vấn, CRM, chăm khách | 53 | 23 | 0 |
| `data-` | Đo lường, báo cáo | 16 | 7 | 0 |
| `Tên` | Tài chính, kế toán | 13 | 4 | 2 |
| `hr-` | Nhân sự | 2 | 2 | 0 |
| `legal-` | Pháp lý | 1 | 1 | 0 |
| `ops-` | Văn phòng, vận hành | 13 | 9 | 0 |
| `dev-` | Kỹ thuật, công cụ | 32 | 6 | 11 |
| `javis-` | Skill hệ thống (giữ nguyên tên) | 7 | 3 | 0 |
| **Tổng** |  | **355** | **129** | **22** |

### `ads-` · Quảng cáo trả phí (38)

| Skill | Agent đang gắn | Ghi chú |
| --- | --- | --- |
| `content-creative` | Content |   
 |
| `ads-attribution` | Digital | \- |
| `ads-audit` | Digital | \- |
| `ads-budget` | Digital | \- |
| `ads-creative` | Digital | \- |
| `ads-google` | Digital | \- |
| `ads-landing` | Digital | \- |
| `ads-math` | Digital | \- |
| `ads-meta` | Digital | \- |
| `ads-optimize` | Digital | \- |
| `ads-plan` | Digital | \- |
| `ads-report` | Digital | \- |
| `ads-tiktok` | Digital | \- |
| `ads-chay-chuyen-doi-du-an-bds` | Digital | \- |
| `ads-manager` | \- | \- |
| `ads-tong-quat` | \- | \- |
| `ads-amazon` | \- | đề xuất bỏ |
| `ads-apple` | \- | đề xuất bỏ |
| `ads-competitor` | \- | \- |
| `ads-create` | \- | \- |
| `ads-dna` | \- | \- |
| `ads-generate` | \- | \- |
| `ads-launch` | \- | \- |
| `ads-linkedin` | \- | \- |
| `ads-microsoft` | \- | đề xuất bỏ |
| `ads-monitor` | \- | \- |
| `ads-photoshoot` | \- | \- |
| `ads-pinterest` | \- | đề xuất bỏ |
| `ads-reddit` | \- | đề xuất bỏ |
| `ads-research` | \- | \- |
| `ads-server-side-tracking` | \- | \- |
| `ads-setup` | \- | \- |
| `ads-snapchat` | \- | đề xuất bỏ |
| `ads-test` | \- | \- |
| `ads-validate` | \- | \- |
| `ads-x` | \- | đề xuất bỏ |
| `ads-youtube` | \- | \- |
| `ads-paid` | \- | \- |

### `content-` · Bài viết, social, email, PR (21)

| Skill | Agent đang gắn | Ghi chú |
| --- | --- | --- |
| `content-article-writing` | Content | \- |
| `content-community-marketing` | Content | \- |
| `content-creation` | Content | \- |
| `content-engine` | Content | \- |
| `content-strategy` | Content | trùng tên data-content-strategy |
| `content-copy-editing` | Content | \- |
| `content-copywriting` | Content | \- |
| `content-email-sequence` | Đào tạo, Tăng trưởng & Bán hàng | \- |
| `content-humanizer` | Content | trùng content-humanizer-2 |
| `content-influencer-marketing` | Content | \- |
| `content-internal-comms` | Điều phối & Vận hành | \- |
| `content-public-relations` | Content | \- |
| `content-social` | Content | \- |
| `content-crosspost` | \- | \- |
| `content-draft` | \- | \- |
| `content-emails` | \- | \- |
| `content-humanizer-2` | \- | trùng humanizer |
| `content-sms` | \- | \- |
| `content-social-engine` | \- | \- |
| `content-x-api` | \- | \- |
| `content-youtube` | \- | \- |

### `video-` · Kịch bản, dựng, tạo video (66)

| Skill | Agent đang gắn | Ghi chú |
| --- | --- | --- |
| `video-fk-cinematic-transitions` | Editor | \- |
| `video-fk-concat` | Editor | \- |
| `video-fk-gen-text-overlays` | Editor | \- |
| `video-fk-gen-videos` | Editor | \- |
| `video-fk-scriptwriter` | Content | \- |
| `video-fk-sound-design` | Editor | \- |
| `video-fk-youtube-seo` | Content | \- |
| `video-hyperframes` | Editor | \- |
| `content-kich-ban-video-bds` | Content | \- |
| `video-remotion-best-practices` | Editor | \- |
| `video-remotion-captions` | Editor | \- |
| `video-tong-quat` | Content, Editor | \- |
| `video-use` | Editor | \- |
| `video-fk-action-choreography` | \- | \- |
| `video-fk-add-material` | \- | \- |
| `video-fk-brand-logo` | \- | \- |
| `video-fk-camera-guide` | \- | \- |
| `video-fk-change-model` | \- | \- |
| `video-fk-change-provider` | \- | \- |
| `video-fk-character-bible` | \- | \- |
| `video-fk-concat-fit-narrator` | \- | \- |
| `video-fk-create-project` | \- | \- |
| `video-fk-creative-mix` | \- | \- |
| `video-fk-dashboard` | \- | \- |
| `video-fk-doctor` | \- | \- |
| `video-fk-fix-uuids` | \- | \- |
| `video-fk-gen-chain-videos` | \- | \- |
| `video-fk-gen-images` | \- | \- |
| `video-fk-gen-music` | \- | \- |
| `video-fk-gen-narrator` | \- | \- |
| `video-fk-gen-refs` | \- | \- |
| `video-fk-gen-tts-template` | \- | \- |
| `video-fk-import-voice` | \- | \- |
| `video-fk-insert-scene` | \- | \- |
| `video-fk-monitor` | \- | \- |
| `video-fk-pipeline` | \- | \- |
| `video-fk-provider` | \- | \- |
| `video-fk-refresh-urls` | \- | \- |
| `video-fk-research` | \- | \- |
| `video-fk-review-board` | \- | \- |
| `video-fk-review-video` | \- | \- |
| `video-fk-status` | \- | \- |
| `video-fk-switch-project` | \- | \- |
| `video-fk-thumbnail` | \- | \- |
| `video-fk-thumbnail-guide` | \- | \- |
| `video-fk-upload-image` | \- | \- |
| `video-fk-youtube-upload` | \- | \- |
| `video-hyperframes-cli` | \- | \- |
| `video-hyperframes-registry` | \- | \- |
| `video-lemo-opuscar` | \- | \- |
| `video-manim` | \- | \- |
| `video-media-use` | \- | \- |
| `video-remotion-create` | \- | \- |
| `video-remotion-docs` | \- | \- |
| `video-remotion-interactivity` | \- | \- |
| `video-remotion-license` | \- | \- |
| `video-remotion-maps` | \- | \- |
| `video-remotion-markup` | \- | \- |
| `video-remotion-multimedia` | \- | \- |
| `video-remotion-render` | \- | \- |
| `video-remotion-saas` | \- | \- |
| `video-remotion-studio` | \- | \- |
| `video-remotion-to-hyperframes` | \- | \- |
| `video-remotion-upgrade` | \- | \- |
| `video-slideshow` | \- | \- |
| `video-songsee` | \- | \- |

### `design-` · Thiết kế, thương hiệu, giao diện (28)

| Skill | Agent đang gắn | Ghi chú |
| --- | --- | --- |
| `design-banner` | Designer | \- |
| `design-brand` | Designer | \- |
| `design-brand-discovery` | Designer | \- |
| `design-brand-guidelines` | Designer | \- |
| `design-brand-review` | Content | \- |
| `design-brand-voice` | Content | \- |
| `design-canva-creator` | Designer | \- |
| `design-canvas` | Designer | \- |
| `design-claude` | Designer | \- |
| `design-tong-quat` | Designer | \- |
| `design-system` | Designer | \- |
| `dev-frontend-design` | Tech | trùng design-frontend-2 |
| `design-image` | Designer | \- |
| `design-slides` | Designer | \- |
| `design-architecture-diagram` | \- | \- |
| `design-baoyu-infographic` | \- | \- |
| `design-brand-style` | \- | \- |
| `design-md` | \- | \- |
| `design-fal-ai-media` | \- | \- |
| `design-figma` | \- | \- |
| `design-frontend-2` | \- | trùng dev-frontend-design |
| `design-gif-search` | \- | \- |
| `design-playground` | \- | \- |
| `design-popular-web-designs` | \- | \- |
| `design-theme-factory` | \- | \- |
| `design-ui-styling` | \- | \- |
| `design-ui-ux-pro-max` | \- | \- |
| `design-web-artifacts-builder` | \- | \- |

### `seo-` · Tìm kiếm tự nhiên (35)

| Skill | Agent đang gắn | Ghi chú |
| --- | --- | --- |
| `seo-audit` | Digital | trùng seo-audit-2, -3 |
| `seo-content` | Digital | \- |
| `seo-content-brief` | Content | \- |
| `seo-technical` | Digital | \- |
| `seo-ai` | \- | \- |
| `seo-aso` | \- | \- |
| `seo-directory-submissions` | \- | \- |
| `seo-link-building` | \- | \- |
| `seo-programmatic-pages` | \- | \- |
| `seo-schema-markup` | \- | \- |
| `seo-tong-quat` | \- | trùng seo-tong-quat-2 |
| `seo-tong-quat-2` | \- | trùng seo |
| `seo-agentic` | \- | \- |
| `seo-ai-visibility` | \- | \- |
| `seo-audit-2` | \- | trùng seo-audit |
| `seo-audit-3` | \- | trùng seo-audit |
| `seo-backlinks` | \- | \- |
| `seo-cluster` | \- | \- |
| `seo-competitor-pages` | \- | \- |
| `seo-drift` | \- | \- |
| `seo-ecommerce` | \- | \- |
| `seo-flow` | \- | \- |
| `seo-geo` | \- | \- |
| `seo-google` | \- | \- |
| `seo-hreflang` | \- | \- |
| `seo-images` | \- | \- |
| `seo-local` | \- | \- |
| `seo-maps` | \- | \- |
| `seo-page` | \- | \- |
| `seo-plan` | \- | \- |
| `seo-programmatic` | \- | \- |
| `seo-schema` | \- | \- |
| `seo-sitemap` | \- | \- |
| `seo-sxo` | \- | \- |
| `seo-site-architecture` | \- | \- |

### `plan-` · Kế hoạch, chiến lược marketing (17)

| Skill | Agent đang gắn | Ghi chú |
| --- | --- | --- |
| `plan-campaign` | Phát triển dự án BĐS | \- |
| `plan-events` | Đào tạo | \- |
| `plan-lap-media-du-an-bds` | Content, Kinh doanh BĐS | \- |
| `plan-launch` | Đào tạo | \- |
| `plan-lead-magnets` | Tăng trưởng & Bán hàng | \- |
| `plan-marketing-campaign` | Đào tạo | \- |
| `plan-marketing-council` | Cố vấn Chiến lược | \- |
| `plan-offers` | Đào tạo, Tăng trưởng & Bán hàng | \- |
| `plan-pricing` | Chiến lược & Nghiên cứu, Cố vấn Chiến lược, Đào tạo, Phát triển dự án BĐS, Tăng trưởng & Bán hàng | \- |
| `plan-co-marketing` | \- | \- |
| `plan-free-tools` | \- | \- |
| `plan-marketing-ideas` | \- | \- |
| `plan-marketing-loops` | \- | \- |
| `plan-marketing` | \- | \- |
| `plan-marketing-psychology` | \- | \- |
| `plan-popups` | \- | \- |
| `plan-product-marketing` | \- | \- |

### `research-` · Nghiên cứu thị trường, đối thủ (13)

| Skill | Agent đang gắn | Ghi chú |
| --- | --- | --- |
| `research-competitive-brief` | Chiến lược & Nghiên cứu | \- |
| `research-competitive-intelligence` | Chiến lược & Nghiên cứu | \- |
| `research-competitor-profiling` | Chiến lược & Nghiên cứu, Cố vấn Chiến lược, Phát triển dự án BĐS | \- |
| `research-customer` | Chiến lược & Nghiên cứu | \- |
| `research-customer-voice` | Đào tạo | \- |
| `research-deep` | Chiến lược & Nghiên cứu | \- |
| `research-market` | Chiến lược & Nghiên cứu, Cố vấn Chiến lược, Đào tạo, Kinh doanh BĐS, Phát triển dự án BĐS | \- |
| `research-competitors` | \- | \- |
| `research-data-scraper-agent` | \- | \- |
| `research-exa-search` | \- | \- |
| `research-scientific-thinking-literature-review` | \- | đề xuất bỏ |
| `research-scientific-thinking-scholar-evaluation` | \- | đề xuất bỏ |
| `research-scrapling-official` | \- | \- |

### `sales-` · Lead, tư vấn, CRM, chăm khách (53)

| Skill | Agent đang gắn | Ghi chú |
| --- | --- | --- |
| `sales-account-context` | CSKH | \- |
| `sales-account-plan` | CSKH | \- |
| `sales-call-prep` | Tăng trưởng & Bán hàng | \- |
| `sales-call-summary` | Kinh doanh BĐS | \- |
| `sales-cold-email` | Tăng trưởng & Bán hàng | \- |
| `sales-create-an-asset` | Kinh doanh BĐS | \- |
| `sales-customer-health` | CSKH | \- |
| `sales-deal-review` | Tăng trưởng & Bán hàng | \- |
| `sales-expansion-whitespace` | CSKH | \- |
| `sales-forecast` | Kinh doanh BĐS | \- |
| `sales-growth-pulse` | Tăng trưởng & Bán hàng | \- |
| `sales-handle-objection` | Kinh doanh BĐS, Tăng trưởng & Bán hàng | \- |
| `sales-lead-finder` | Tăng trưởng & Bán hàng | \- |
| `sales-lead-triage` | Kinh doanh BĐS | trùng tên sales-lead-triage-2 (gắn HubSpot) |
| `sales-pipeline-review` | Kinh doanh BĐS, Tăng trưởng & Bán hàng | \- |
| `sales-proposal-builder` | Kinh doanh BĐS, Tăng trưởng & Bán hàng | \- |
| `sales-reactivate` | CSKH | \- |
| `sales-referrals` | CSKH | \- |
| `sales-renewal-radar` | CSKH | \- |
| `sales-review-reputation` | CSKH | \- |
| `sales-enablement` | Kinh doanh BĐS | \- |
| `sales-schedule-meeting` | Chánh văn phòng | \- |
| `sales-speed-to-lead` | Tăng trưởng & Bán hàng | \- |
| `sales-account-research` | \- | \- |
| `sales-account-tiering` | \- | \- |
| `sales-call-list` | \- | \- |
| `sales-churn-prevention` | \- | \- |
| `sales-close-plan` | \- | \- |
| `sales-crm-autopilot` | \- | \- |
| `sales-crm-hygiene-check` | \- | \- |
| `sales-deal-advance-gap` | \- | \- |
| `sales-deal-signals` | \- | \- |
| `sales-deal-slip-scenario` | \- | \- |
| `sales-draft-outreach` | \- | \- |
| `sales-grow-pipeline` | \- | \- |
| `sales-lead-triage-2` | \- | trùng tên sales-lead-triage |
| `sales-log-activity` | \- | \- |
| `sales-onboarding` | \- | \- |
| `sales-outreach-composer` | \- | \- |
| `sales-paywalls` | \- | \- |
| `sales-prospecting` | \- | \- |
| `sales-rep-context` | \- | \- |
| `sales-revops` | \- | \- |
| `sales-route-lead` | \- | \- |
| `sales-signup` | \- | \- |
| `sales-smb-onboard` | \- | \- |
| `sales-smb-router` | \- | \- |
| `sales-stakeholder-map` | \- | \- |
| `sales-team-pipeline` | \- | \- |
| `sales-ticket-deflector` | \- | \- |
| `sales-update-opportunity` | \- | \- |
| `sales-weekly-wrap` | \- | \- |
| `sales-win-loss-review` | \- | \- |

### `data-` · Đo lường, báo cáo (16)

| Skill | Agent đang gắn | Ghi chú |
| --- | --- | --- |
| `data-analytics` | Digital | \- |
| `data-conversion-tracking` | Digital, Tech | \- |
| `data-daily-briefing` | Chánh văn phòng | \- |
| `data-end-of-day` | Chánh văn phòng | \- |
| `data-performance-report` | Chiến lược & Nghiên cứu, Digital | \- |
| `data-report-builder` | Điều phối & Vận hành | \- |
| `data-report-pack` | Điều phối & Vận hành | \- |
| `data-ab-testing` | \- | \- |
| `data-attribution` | \- | \- |
| `data-content-strategy` | \- | trùng tên content-strategy, mô tả lệch |
| `data-cro` | \- | \- |
| `data-marketing-monday` | \- | \- |
| `data-monday-brief` | \- | \- |
| `data-receipts` | \- | \- |
| `data-regex-vs-llm-structured-text` | \- | \- |
| `data-session-report` | \- | \- |

### `Tên` · Tài chính, kế toán (13)

| Skill | Agent đang gắn | Ghi chú |
| --- | --- | --- |
| `data-business-pulse` | Cố vấn Chiến lược | \- |
| `finance-cash-flow-snapshot` | Tài chính & Kế toán | \- |
| `finance-ke-toan-misa` | Tài chính & Kế toán | \- |
| `finance-payroll-prep` | Tài chính & Kế toán | \- |
| `finance-ap-processor` | \- | \- |
| `finance-close-month` | \- | \- |
| `sales-grant-rfp-writer` | \- | \- |
| `finance-invoice-chase` | \- | \- |
| `finance-month-end-prep` | \- | \- |
| `finance-pay-the-bills` | \- | \- |
| `finance-plan-payroll` | \- | \- |
| `finance-tax-prep` | \- | đề xuất bỏ |
| `finance-tax-season-organizer` | \- | đề xuất bỏ |

### `hr-` · Nhân sự (2)

| Skill | Agent đang gắn | Ghi chú |
| --- | --- | --- |
| `hr-hiring-screener` | Nhân sự | \- |
| `hr-job-post-builder` | Nhân sự | \- |

### `legal-` · Pháp lý (1)

| Skill | Agent đang gắn | Ghi chú |
| --- | --- | --- |
| `legal-contract-review` | Pháp lý | \- |

### `ops-` · Văn phòng, vận hành (13)

| Skill | Agent đang gắn | Ghi chú |
| --- | --- | --- |
| `ops-document-to-action-items` | Chánh văn phòng, Điều phối & Vận hành, Pháp lý, Phát triển dự án BĐS | \- |
| `ops-docx` | Chiến lược & Nghiên cứu, Đào tạo, Điều phối & Vận hành, Kinh doanh BĐS, Nhân sự, Pháp lý, Phát triển dự án BĐS | \- |
| `ops-don-dung-luong-o-c` | Tech | \- |
| `ops-inbox-manager` | Chánh văn phòng | \- |
| `ops-inbox-sweep` | CSKH | \- |
| `ops-meeting-action-items` | Chánh văn phòng, Điều phối & Vận hành | \- |
| `ops-pdf` | Chiến lược & Nghiên cứu, Phát triển dự án BĐS | \- |
| `ops-powerpoint` | Chiến lược & Nghiên cứu, Cố vấn Chiến lược, Đào tạo, Phát triển dự án BĐS | \- |
| `ops-xlsx` | Chiến lược & Nghiên cứu, Cố vấn Chiến lược, Đào tạo, Điều phối & Vận hành, Kinh doanh BĐS, Nhân sự, Phát triển dự án BĐS, Tài chính & Kế toán | \- |
| `ops-inventory-planner` | \- | \- |
| `ops-project-artifact` | \- | \- |
| `ops-restock` | \- | \- |
| `ops-setup` | \- | \- |

### `dev-` · Kỹ thuật, công cụ (32)

| Skill | Agent đang gắn | Ghi chú |
| --- | --- | --- |
| `dev-agent-self-evaluation` | Chiến lược & Nghiên cứu, Phản biện | \- |
| `dev-claude-api` | Tech | \- |
| `dev-deploy-cloudflare` | Tech | \- |
| `dev-mcp-builder` | Tech | \- |
| `dev-systematic-debugging` | Tech | đề xuất bỏ |
| `dev-webapp-testing` | Tech | \- |
| `dev-brainstorming` | \- | \- |
| `dev-build-agent` | \- | \- |
| `dev-build-connector` | \- | \- |
| `dev-diagnosing-superpowers` | \- | \- |
| `dev-discord-access` | \- | đề xuất bỏ |
| `dev-discord-configure` | \- | đề xuất bỏ |
| `dev-dispatching-parallel-agents` | \- | \- |
| `dev-dogfood` | \- | \- |
| `dev-executing-plans` | \- | \- |
| `dev-finishing-a-development-branch` | \- | \- |
| `dev-imessage-access` | \- | đề xuất bỏ |
| `dev-imessage-configure` | \- | đề xuất bỏ |
| `dev-node-inspect-debugger` | \- | \- |
| `dev-python-debugpy` | \- | \- |
| `dev-receiving-code-review` | \- | \- |
| `dev-skill-creator` | \- | \- |
| `dev-requesting-code-review` | \- | đề xuất bỏ |
| `dev-test-driven-development` | \- | đề xuất bỏ |
| `dev-subagent-driven-development` | \- | \- |
| `dev-telegram-access` | \- | đề xuất bỏ |
| `dev-telegram-configure` | \- | đề xuất bỏ |
| `dev-using-git-worktrees` | \- | đề xuất bỏ |
| `dev-using-superpowers` | \- | đề xuất bỏ |
| `dev-verification-before-completion` | \- | \- |
| `dev-writing-plans` | \- | \- |
| `dev-writing-skills` | \- | \- |

### `javis-` · Skill hệ thống (giữ nguyên tên) (7)

| Skill | Agent đang gắn | Ghi chú |
| --- | --- | --- |
| `notes` | Chánh văn phòng | \- |
| `query-wiki` | Phản biện | \- |
| `security-audit` | Tech | \- |
| `html-to-webcake` | \- | \- |
| `ingest-source` | \- | \- |
| `javis-builder` | \- | \- |
| `lint-wiki` | \- | \- |