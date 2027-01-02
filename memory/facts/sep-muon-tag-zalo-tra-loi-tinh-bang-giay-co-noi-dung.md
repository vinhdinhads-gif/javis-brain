---
type: preference
provenance: user
origin: javis-learned
created: 2027-01-01
updated: 2027-01-01
source: chat 2027-01-01 (7ed08f7a)
---
Sếp yêu cầu ngày 01/01/2027: khi ai muốn Javis trả lời, tag @ tên hoặc @all trong nhóm Zalo thì phải được trả lời trong thời gian tính bằng giây **(mục tiêu)**. Sếp chê câu xác nhận cố định do script tự gửi là thô, không ổn.

**Hiện trạng tính đến 01/01/2027:** script `Javis/scripts/zalo_tag_watch.py` quét mỗi phút, chưa đạt mức vài giây. Phương án lắng nghe liên tục bằng lệnh `listen` của Zalo CLI mới được đề xuất, chưa dựng, chưa thử.

**Áp dụng:** câu trả lời tag phải được soạn theo nội dung tin. Không nói đã đạt tốc độ này khi chưa thử trên tin tag thật.
