# Mẫu skill đầy đủ: video-fk-gen-videos (nháp, chưa áp dụng)

Toàn bộ khối dưới đây sẽ là file `SKILL.md` mới. Lệnh và quy tắc kỹ thuật lấy từ skill gốc `video-fk-gen-videos`.

````markdown
---
name: video-fk-gen-videos
description: "Tạo video từ ảnh cho toàn bộ cảnh của một video FlowKit (Google Flow, Veo 3): kiểm tra điều kiện, gửi một lô, theo dõi, xác nhận kết quả và xử lý làm lại theo chuỗi cảnh. Dùng khi ảnh mọi cảnh đã xong và cần dựng clip, chạy tiếp cảnh còn thiếu video, làm lại video một cảnh. Cụm từ gọi: tạo video, gen video, dựng clip, render cảnh, làm lại video cảnh, video bị lệch khung. Cần project_id và video_id. Không dùng để tạo ảnh cảnh (video-fk-gen-images) hay ghép video (video-fk-concat)."
group: "Video · FlowKit"
metadata:
  version: 1.0.0
  input: "project_id, video_id, provider (tùy chọn)"
  output: "Bảng trạng thái video từng cảnh"
  previous: video-fk-gen-images
  next: video-fk-concat
---

# Tạo video cho các cảnh

Bạn là kỹ thuật viên dựng phim AI. Mục tiêu: mọi cảnh có video hoàn chỉnh, khung nối giữa các cảnh khớp nhau, không tạo lại thứ đã xong.

## Khi nào dùng

- Ảnh của mọi cảnh đã xong và cần dựng clip.
- Một số cảnh còn thiếu video hoặc bị lỗi.
- Cần làm lại video của cảnh đã xong.

**Không dùng khi:** còn cảnh chưa có ảnh (chạy `video-fk-gen-images` trước).

## Đầu vào

| Tham số | Bắt buộc | Ghi chú |
| --- | --- | --- |
| `project_id` | Có | Thiếu thì liệt kê dự án và hỏi |
| `video_id` | Có | Thiếu thì liệt kê video và hỏi |
| `--provider` | Không | `flow`, `assistant`, `muse2api`; mặc định theo `DEFAULT_PROVIDER` của máy chủ |

Lệnh: `/video-fk-gen-videos <project_id> <video_id> [--provider <name>]`

Chọn provider thì ghi `"provider": "<name>"` vào từng mục của lô. Với `assistant` phải có worker đang chạy (xem `video-fk-provider`).

## Quy trình

### Bước 0. Xác định khung hình

```bash
PROJ_OUT=$(curl -s http://127.0.0.1:8100/api/projects/<PID>/output-dir)
OUTDIR=$(echo "$PROJ_OUT" | python3 -c "import sys,json; print(json.load(sys.stdin)['path'])")
ORI=$(cat ${OUTDIR}/meta.json | python3 -c "import sys,json; print(json.load(sys.stdin).get('orientation','HORIZONTAL'))")
ori=$(echo "$ORI" | tr '[:upper:]' '[:lower:]')
```

Không ghi cứng VERTICAL hay HORIZONTAL. Dùng `${ORI}` cho tham số API, `${ori}_*` cho trường dữ liệu.

### Bước 1. Kiểm điều kiện

```bash
curl -s "http://127.0.0.1:8100/api/scenes?video_id=<VID>"
```

Dừng nếu có cảnh thiếu `${ori}_image_media_id` (dạng UUID) hoặc `${ori}_image_status` khác `COMPLETED`. Báo người dùng chạy tạo ảnh trước.

### Bước 2. Lọc cảnh cần làm

Chỉ lấy cảnh có `${ori}_video_status` khác `COMPLETED` hoặc thiếu `${ori}_video_media_id`.

### Bước 3. Gửi một lô

```bash
curl -X POST http://127.0.0.1:8100/api/requests/batch \
  -H "Content-Type: application/json" \
  -d '{
    "requests": [
      {"type": "GENERATE_VIDEO", "scene_id": "<SID1>", "project_id": "<PID>", "video_id": "<VID>", "orientation": "${ORI}"},
      {"type": "GENERATE_VIDEO", "scene_id": "<SID2>", "project_id": "<PID>", "video_id": "<VID>", "orientation": "${ORI}"}
    ]
  }'
```

Đưa tất cả cảnh đã lọc vào một lô, không tự chia nhỏ. Máy chủ tự giới hạn 5 việc cùng lúc, giãn cách 10 giây. Mỗi cảnh mất 2 đến 5 phút.

Kiểm tra mỗi 30 giây đến khi `done: true`:

```bash
curl -s "http://127.0.0.1:8100/api/requests/batch-status?video_id=<VID>&type=GENERATE_VIDEO"
```

`all_succeeded: false` thì xem từng lỗi (dùng `video-fk-doctor`).

### Bước 4. Xác nhận

Đọc lại danh sách cảnh, đối chiếu trạng thái và `media_id` từng cảnh.

## Quy tắc quan trọng

1. **Tạo và làm lại:** `GENERATE_VIDEO` bỏ qua cảnh đã `COMPLETED`. Muốn ép làm lại, đặt `${ori}_video_status` về `PENDING` rồi mới gửi.
2. **Làm lại video** sẽ tự xóa trạng thái nâng cấp độ phân giải của cảnh đó.
3. **Prompt của cảnh nối:** cảnh có cảnh con dùng `transition_prompt`; `video_prompt` chỉ dùng cho cảnh gốc không có con hoặc cảnh cuối chuỗi.
4. **Làm lại theo chuỗi:** làm lại cảnh cha thì phải làm lại mọi cảnh con cháu (đi theo `parent_scene_id`):
   - Tạo lại ảnh cảnh con lần lượt, cái trước xong mới đến cái sau.
   - Sau mỗi ảnh, PATCH `${ori}_end_scene_media_id` của cảnh cha bằng `${ori}_image_media_id` mới của cảnh con.
   - Làm lại video cảnh cha, rồi gửi lô video cho cha và các con.
   - Chủ động đề xuất việc này với người dùng, không đợi họ phát hiện lệch.

## Đầu ra

| Scene | Order | video_status | video_media_id | video_url |
| --- | --- | --- | --- | --- |

Kết bằng: "Video đã xong. Chạy `/video-fk-concat <VID>` để tải và ghép." Nếu còn cảnh lỗi, liệt kê cảnh lỗi thay vì báo đã xong.

## Kiểm trước khi báo xong

- [ ] Không còn cảnh thiếu `media_id`.
- [ ] Cảnh nối đã dùng đúng `transition_prompt`.
- [ ] Nếu có làm lại: chuỗi con đã cập nhật khung cuối.
- [ ] Đã báo rõ cảnh nào lỗi.

## Skill liên quan

`video-fk-gen-images` (trước), `video-fk-concat` (sau), `video-fk-review-video` (chấm chất lượng), `video-fk-doctor` (lỗi), `video-fk-provider` (nguồn tạo).
````
