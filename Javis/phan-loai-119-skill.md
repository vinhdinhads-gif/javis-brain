# Phân loại 119 skill nghi thiếu (chưa áp dụng)

Ngày 29/12/2026. Mới đọc nội dung, chưa chạy thử. Chưa sửa file skill nào. Đã xong 119/119.

## Ghi chú rủi ro (Sếp quyết giữ nguyên, 29/12/2026)

`video-fk-create-project`, `video-fk-gen-refs`, `video-fk-character-bible`, `video-fk-scriptwriter` có đoạn hướng dẫn lách bộ lọc an toàn của Google để dựng hình người nổi tiếng có thật.
Rủi ro: tài khoản Google bị khóa; giả mạo hình ảnh người thật. Giữ nguyên nội dung, không viết thêm hay vá các đoạn đó.

## Vận hành công cụ (40)

- Vá một chỗ (11): `video-fk-change-model` (đầu bài và bảng mã model mâu thuẫn), `video-fk-creative-mix` và `video-fk-create-project` (dựa vào nối cảnh chưa hỗ trợ), `video-fk-insert-scene` (dễ dời thứ tự hai lần), `video-fk-import-voice` và `video-fk-concat-fit-narrator` (đường dẫn Mac; concat đọc và ghi cùng file), `video-fk-monitor` (công cụ Telegram), `video-fk-review-board`, `video-fk-brand-logo` (lệnh Mac/Linux), `video-fk-fix-uuids`, `video-fk-gen-chain-videos` (tên lệnh cũ).
- Giữ nguyên (29): phần còn lại.
- Frontmatter 38 skill `fk-`: nháp ở `Javis/nhap-frontmatter-fk.md`.

## Rà soát, phân tích (30)

- Lỗi chung (17): `ads-amazon`, `ads-apple`, `ads-attribution`, `ads-audit`, `ads-budget`, `ads-creative`, `ads-linkedin`, `ads-meta`, `ads-monitor`, `ads-pinterest`, `ads-reddit`, `ads-report`, `ads-server-side-tracking`, `ads-snapchat`, `ads-tiktok`, `ads-x`, `ads-youtube` gọi lệnh `claude-ads-core` nhưng lệnh này không có trên PATH. Mã nguồn có ở `skills/ads-paid/claude_ads_core`. Cách vá đề xuất: ghi cách chạy một lần ở `ads-paid` (chưa thử).
- Vá riêng (4):
  - `ads-landing`: ghi `scripts/...` nhưng script nằm ở `skills/ads-paid/scripts`.
  - `legal-contract-review`, `sales-lead-triage`: dẫn file `../../shared/*.md` không có trong vault.
  - `seo-page`: gọi script ở `skills/seo-tong-quat/scripts` không có.
- Giữ nguyên (9): `ads-research`, `research-competitive-intelligence`, `dev-diagnosing-superpowers`, `dev-discord-configure`, `dev-telegram-configure`, `dev-imessage-configure` (chỉ chạy trên Mac), `finance-ke-toan-misa` (mốc pháp lý phải kiểm lại trước khi dùng), `lint-wiki`, `video-remotion-studio`.

## Sản xuất đầu ra (19)

- Cùng lỗi `claude-ads-core` (6): `ads-create`, `ads-generate`, `ads-launch`, `ads-optimize`, `ads-plan`, `ads-test`.
- Vá riêng (3):
  - `ads-photoshoot` (và cả `ads-generate`): ghi `scripts/generate_image.py` nhưng script ở `skills/ads-paid/scripts`.
  - `design-popular-web-designs`: gọi công cụ của Hermes (`skill_view`, `browser_vision`, `generative-widgets`).
  - `design-brand-guidelines`: là nhận diện của Anthropic, description dễ khiến agent áp nhầm cho công ty mình.
- Giữ nguyên (10): `dev-deploy-cloudflare`, `ops-don-dung-luong-o-c`, `dev-frontend-design`, `design-frontend-2`, `content-internal-comms`, `javis-builder` (skill hệ thống), `video-lemo-opuscar`, `video-remotion-saas`, `design-slides`, `design-theme-factory`.
- `dev-frontend-design` và `design-frontend-2` gần như trùng nội dung: nên giữ một (chờ Sếp).

## Hướng dẫn, lập kế hoạch, điều phối (30)

- Cùng lỗi `claude-ads-core` (4): `ads-dna`, `ads-setup`, `ads-validate`, `ads-math`. `ads-dna` còn sai đường dẫn `scripts/fetch_page.py`.
- Vá riêng (4):
  - `ads-competitor`: `scripts/fetch_page.py` nằm ở `skills/ads-paid/scripts`.
  - `ops-project-artifact`: cần công cụ `Artifact` và biến `CLAUDE_PLUGIN_DATA` của Claude plugin.
  - `video-songsee`: gọi `vision_analyze` (công cụ không có ở đây); chưa thấy `video-songsee` và `go` trên PATH.
  - `video-fk-pipeline`: vẫn có chặng upscale dù ghi là không dùng được; gọi subagent `oh-my-claudecode:executor`; đường dẫn Mac.
- Giữ nguyên (22): phần còn lại. `research-exa-search` cần kết nối Exa mới chạy; `research-scrapling-official` cần cài trước (đối chiếu máy trước khi cài).
- Ghi chú rủi ro thêm: `video-fk-doctor` có một dòng khuyên dùng tên thay thế và tả ngoại hình khi bộ lọc an toàn chặn người thật. Chưa sửa.

## Tổng 119

| Nhóm | Giữ nguyên | Vá riêng | Lỗi chung claude-ads-core | Tổng |
|---|---|---|---|---|
| Vận hành công cụ | 29 | 11 | 0 | 40 |
| Rà soát, phân tích | 9 | 4 | 17 | 30 |
| Sản xuất đầu ra | 10 | 3 | 6 | 19 |
| Hướng dẫn, kế hoạch, điều phối | 22 | 4 | 4 | 30 |
| Cộng | 70 | 22 | 27 | 119 |

Không skill nào cần viết lại từ đầu. Một số file dài chỉ đọc phần chính.
