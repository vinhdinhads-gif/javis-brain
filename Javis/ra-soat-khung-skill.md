# Rà soát khung skill toàn công ty

Quét 355 skill ngày 29/12/2026, chỉ đọc. Phần markdown được nhận diện qua **tên đề mục**, nên một mục viết lẫn trong đoạn văn có thể bị tính là thiếu. Cần đọc lại trước khi sửa. Danh sách từng skill: `Javis/ra-soat-khung-skill.csv`.

## 1. Tổng quan

| | Markdown đủ | Markdown thiếu nhẹ | Markdown thiếu nhiều |
| --- | --- | --- | --- |
| Có name và description | 185 | 51 | 78 |
| Thiếu frontmatter | 28 | 6 | 7 |

Đủ: có mục quy trình và ít nhất 4 trong 6 mục. Thiếu nhẹ: 3 mục trở lên. Thiếu nhiều: dưới 3 mục.

## 2. Theo loại skill

Tỷ lệ % skill trong loại đang có từng mục.

| Loại | Số skill | Đủ | Khi nào dùng | Đầu vào | Quy trình | Quy tắc | Đầu ra | Kiểm trước khi giao |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Sản xuất đầu ra | 110 | 70 | 33% | 72% | 84% | 73% | 65% | 65% |
| Rà soát, phân tích | 84 | 45 | 19% | 52% | 73% | 63% | 57% | 54% |
| Hướng dẫn, tra cứu và khác | 81 | 41 | 40% | 62% | 77% | 64% | 51% | 47% |
| Vận hành công cụ | 55 | 39 | 35% | 80% | 85% | 71% | 60% | 67% |
| Lập kế hoạch | 17 | 15 | 59% | 82% | 100% | 65% | 71% | 76% |
| Điều phối | 8 | 3 | 38% | 62% | 75% | 75% | 50% | 62% |

## Quy luật đề xuất theo loại (chưa duyệt)

Mọi loại đều cần frontmatter `name`, `description` (làm gì, khi nào dùng, khi nào không), `group`. Phần markdown:

| Loại | Khung nên có | Phần sống còn |
| --- | --- | --- |
| Sản xuất đầu ra | Đầu vào, quy trình, quy tắc, mẫu đầu ra, kiểm trước khi giao | Mẫu đầu ra |
| Rà soát, phân tích | Dữ liệu cần có, quy trình, tiêu chí chấm, ranh giới, mẫu báo cáo | Tiêu chí và bằng chứng |
| Vận hành công cụ | Điều kiện cần, lệnh từng bước, xác nhận kết quả, xử lý lỗi | Kiểm điều kiện và xác nhận |
| Lập kế hoạch | Mục tiêu, đầu vào, các bước, mẫu kế hoạch, điểm duyệt | Đầu vào và điểm duyệt |
| Điều phối | Bảng việc nào gọi skill nào, bàn giao, điều kiện dừng | Bảng định tuyến |
| Hướng dẫn, tra cứu | Khi nào dùng, nội dung tra cứu, ví dụ | Khi nào dùng |

Không bắt mọi skill đủ 6 mục: skill ngắn mà rõ vẫn đạt. Ví dụ `ads-google` chỉ có quy trình và ranh giới nhưng nội dung chặt, máy quét vẫn xếp "Thiếu nhiều".

## 3. Skill nghi thiếu, cần đọc lại

### Sản xuất đầu ra (19 skill)

`ads-create`, `ads-generate`, `ads-launch`, `ads-optimize`, `ads-photoshoot`, `ads-plan`, `ads-test`, `design-brand-guidelines`, `dev-deploy-cloudflare`, `ops-don-dung-luong-o-c`, `dev-frontend-design`, `design-frontend-2`, `content-internal-comms`, `javis-builder`, `video-lemo-opuscar`, `design-popular-web-designs`, `video-remotion-saas`, `design-slides`, `design-theme-factory`

### Rà soát, phân tích (30 skill)

`ads-amazon`, `ads-apple`, `ads-attribution`, `ads-audit`, `ads-budget`, `ads-creative`, `ads-landing`, `ads-linkedin`, `ads-meta`, `ads-monitor`, `ads-pinterest`, `ads-reddit`, `ads-report`, `ads-research`, `ads-server-side-tracking`, `ads-snapchat`, `ads-tiktok`, `ads-x`, `ads-youtube`, `research-competitive-intelligence`, `legal-contract-review`, `dev-diagnosing-superpowers`, `dev-discord-configure`, `dev-imessage-configure`, `finance-ke-toan-misa`, `sales-lead-triage`, `lint-wiki`, `video-remotion-studio`, `seo-page`, `dev-telegram-configure`

### Hướng dẫn, tra cứu và khác (24 skill)

`ads-competitor`, `ads-dna`, `ads-setup`, `ads-validate`, `ads-chay-chuyen-doi-du-an-bds`, `data-daily-briefing`, `dev-discord-access`, `research-exa-search`, `dev-imessage-access`, `ingest-source`, `notes`, `ops-project-artifact`, `query-wiki`, `video-remotion-captions`, `video-remotion-docs`, `video-remotion-interactivity`, `video-remotion-license`, `video-remotion-maps`, `video-remotion-multimedia`, `video-remotion-upgrade`, `research-scrapling-official`, `data-session-report`, `video-songsee`, `dev-telegram-access`

### Vận hành công cụ (40 skill)

`video-fk-action-choreography`, `video-fk-add-material`, `video-fk-brand-logo`, `video-fk-camera-guide`, `video-fk-change-model`, `video-fk-change-provider`, `video-fk-character-bible`, `video-fk-cinematic-transitions`, `video-fk-concat`, `video-fk-concat-fit-narrator`, `video-fk-create-project`, `video-fk-creative-mix`, `video-fk-dashboard`, `video-fk-fix-uuids`, `video-fk-gen-chain-videos`, `video-fk-gen-images`, `video-fk-gen-music`, `video-fk-gen-narrator`, `video-fk-gen-refs`, `video-fk-gen-text-overlays`, `video-fk-gen-tts-template`, `video-fk-gen-videos`, `video-fk-import-voice`, `video-fk-insert-scene`, `video-fk-monitor`, `video-fk-refresh-urls`, `video-fk-research`, `video-fk-review-board`, `video-fk-review-video`, `video-fk-scriptwriter`, `video-fk-sound-design`, `video-fk-status`, `video-fk-switch-project`, `video-fk-thumbnail`, `video-fk-thumbnail-guide`, `video-fk-upload-image`, `video-fk-youtube-seo`, `video-fk-youtube-upload`, `video-remotion-create`, `video-remotion-render`

### Lập kế hoạch (2 skill)

`ads-math`, `plan-lap-media-du-an-bds`

### Điều phối (4 skill)

`video-fk-doctor`, `video-fk-pipeline`, `video-fk-provider`, `video-remotion-best-practices`
