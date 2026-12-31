---
type: feedback
provenance: user
origin: claude-code
created: 2026-12-27
updated: 2026-12-27
---
- Trước khi cài bất cứ thứ gì vào máy (hội thoại Javis/Javiser hoặc Claude), phải đối chiếu **cả hai bên** xem công cụ có trùng không (Sếp yêu cầu trong phiên Claude Code ngày 27/12/2026).
- Nếu trùng: chưa cài, báo Sếp công cụ nào, phiên bản, nằm ở đâu, gợi ý bước tiếp theo và chờ Sếp quyết.
- Chỗ cần kiểm: PATH, `winget list`, Python chung (`py -0p`, `pip list`), Node (`npm ls -g`); `javis-os\.venv`, `server\bin`, `server\local-ear`; công cụ của Claude ở `C:\DuLieu\90_Cong-Cu` hoặc trong thư mục dự án và bộ nhớ `.claude\projects\*\memory`.
- faster-whisper và mô hình large-v3-turbo đã có sẵn ở `C:\DuLieu\90_Cong-Cu\Whisper` (chuyển về đây ngày 30/12/2026).

**Vì sao:** ngày 27/12/2026 faster-whisper bị cài hai lần vì không đối chiếu.
**Áp dụng:** kiểm tra trước mọi lệnh cài, kể cả nút cài trong Javis (ví dụ "Offline ear" sẽ cài thêm một bản Whisper).
