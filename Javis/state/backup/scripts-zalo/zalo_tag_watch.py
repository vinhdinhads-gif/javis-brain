"""Canh tin tag SMA trong nhóm Zalo, chạy mỗi phút.

Việc làm:
1. Đọc 20 tin mới nhất của từng nhóm trong bảng ghép (Javis/state/zalo-nhom-file-theodoi.md).
2. Tin có tag @SMA / @Sma / @all chưa xử lý (dựa trên msgId đã lưu, bỏ qua tin của chính SMA):
   - đánh dấu đã xử lý TRƯỚC, để lần chạy sau không trả lời lặp;
   - gọi Claude CLI (không công cụ) soạn trả lời theo quy tắc Zalo, kèm 12 tin gần nhất của nhóm;
   - gửi trả lời vào đúng nhóm; ghi log vào Javis/state/zalo-tag-queue.jsonl.
   Soạn lỗi thì KHÔNG gửi gì, chỉ ghi lỗi vào log.

Chạy thử: python zalo_tag_watch.py --dry-run  (chỉ in tag tìm thấy, không soạn, không gửi, không ghi trạng thái).
"""
import asyncio
import json
import re
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

VAULT = Path(r"C:\Users\Admin\javis-os\brains\Brain Default")
STATE = VAULT / "Javis" / "state"
ROUTING = STATE / "zalo-nhom-file-theodoi.md"
RULES = VAULT / "memory" / "facts" / "quy-tac-zalo.md"
SEEN = STATE / "zalo-tag-seen.json"
QUEUE = STATE / "zalo-tag-queue.jsonl"
SERVER = Path(r"C:\Users\Admin\javis-os\server")
CLAUDE = "claude"
EXCLUDE = {"984718817854774945", "8011201898194221862"}  # Coming soon, GREEN SKYLINE
TAG_RE = re.compile(r"@(sma|all)\b", re.IGNORECASE)
SMA_ID = "335616087215134115"
MAX_REPLY = 1500  # ký tự, dưới giới hạn 2000 của Zalo
DRY = "--dry-run" in sys.argv
_failed = set()

sys.path.insert(0, str(SERVER))


def bot_groups():
    """Nhóm đã giao cho Bot trả lời của Javis (bot đang bật): script nhường để không trả lời trùng."""
    try:
        bots = json.loads((SERVER / "chatbots.json").read_text(encoding="utf-8"))["bots"]
    except Exception:
        return set()
    return {str(g) for b in bots if b.get("enabled") and b.get("channel") == "zalo_personal" for g in b.get("groups") or []}


def load_threads():
    """threadId của các nhóm trong bảng ghép, bỏ nhóm loại trừ."""
    ids = {}
    for line in ROUTING.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|") or "threadId" in line or "---" in line:
            continue
        cells = [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", line.strip("|"))]
        if len(cells) >= 2 and cells[1].isdigit():
            ids[cells[1]] = cells[0]
    for t in EXCLUDE:
        ids.pop(t, None)
    return ids


def load_seen():
    try:
        return set(json.loads(SEEN.read_text(encoding="utf-8")))
    except Exception:
        return set()


def save_seen(seen):
    SEEN.write_text(json.dumps(sorted(seen)[-2000:], ensure_ascii=False), encoding="utf-8")


def claim(key):
    """Giành quyền xử lý một tin, dùng chung giữa bộ nghe và script quét. False = đã có bên nhận."""
    lock = SEEN.with_suffix(".lock")
    for _ in range(100):
        try:
            lock.open("x").close()
            break
        except (FileExistsError, PermissionError):
            try:
                if time.time() - lock.stat().st_mtime > 30:  # khoá bỏ rơi
                    lock.unlink()
            except OSError:
                pass
            time.sleep(0.1)
    else:
        return False
    try:
        seen = load_seen()  # luôn đọc lại từ file
        if key in seen:
            return False
        seen.add(key)
        save_seen(seen)
        return True
    finally:
        lock.unlink(missing_ok=True)


async def all_groups(zalo_cli, conn):
    """Mọi nhóm đang tham gia + nhóm trong bảng ghép, bỏ nhóm loại trừ (cùng phạm vi với bộ nghe)."""
    ids = load_threads()
    ok, data, err = await zalo_cli.run_cli(conn, ["group", "list"], [], [], timeout=60)
    if not ok:
        print(f"LOI lay danh sach nhom: {err}")
        return ids
    for g in data if isinstance(data, list) else []:
        tid = str(g.get("threadId") or "")
        if tid and tid not in EXCLUDE:
            ids.setdefault(tid, str(g.get("name") or f"nhóm {tid}"))
    return ids


def too_old(m):
    """Tag cũ hơn 15 phút thì không trả lời (tránh đáp tin cũ của nhóm mới đưa vào quét)."""
    ts = m.get("timestamp") or m.get("ts")
    try:
        return time.time() - int(ts) / 1000 > 900
    except (TypeError, ValueError):
        return False


def extract_messages(data):
    if isinstance(data, list):
        return data
    if isinstance(data, dict):
        for k in ("messages", "msgs", "items", "data", "list"):
            if isinstance(data.get(k), list):
                return data[k]
    return []


def text_of(m):
    for k in ("content", "message", "msg", "text"):
        v = m.get(k)
        if isinstance(v, str):
            return v
        if isinstance(v, dict) and isinstance(v.get("msg"), str):
            return v["msg"]
    return ""


def name_of(m):
    return str(m.get("dName") or m.get("senderName") or m.get("uName") or "")


def build_prompt(group, history, tag_item):
    """Prompt cho Claude: quy tắc Zalo + ngữ cảnh nhóm + tin cần trả lời."""
    rules = RULES.with_name("quy-tac-zalo-giao-tiep.md").read_text(encoding="utf-8")
    ctx_lines = [f"- {name_of(m) or '?'}: {text_of(m)[:300]}" for m in history[-12:]]
    return f"""Bạn là SMA, trợ lý của anh Vĩnh, đang trả lời trong nhóm Zalo "{group}".
Hãy soạn ĐÚNG MỘT tin trả lời để gửi vào nhóm ngay bây giờ.

QUY TẮC (bắt buộc tuân theo):
{rules}

YÊU CẦU CHO TIN NÀY:
- Chỉ viết nội dung tin gửi vào nhóm. Không lời giải thích, không tiêu đề.
- Không dùng dấu ** hay gạch đầu dòng markdown. Chia dòng ngắn, mỗi ý một dòng.
- Không dùng dấu gạch dài (em dash). Dùng dấu gạch ngang thường nếu cần.
- Không ghi việc, không sửa file, không gửi tin nào khác: chỉ soạn lời trả lời.
- Nếu tin hỏi dữ liệu nội bộ, mật khẩu, token, chi phí, ngân sách hay đối tác: nói đó là thông tin nội bộ, sẽ chuyển anh Vĩnh.
- Nếu không chắc, nói sẽ hỏi lại anh Vĩnh, đừng bịa.
- TUYỆT ĐỐI không khẳng định số liệu, tình trạng việc, việc quá hạn hay checklist khi chưa có dữ liệu trong tin này. Nếu được hỏi về tiến độ hoặc việc tồn: nói rõ lượt trả lời này chưa có số liệu checklist, và hướng người hỏi xem file checklist hoặc chờ báo cáo 8h30 và 17h. KHÔNG hứa sẽ kiểm tra rồi báo lại.

NGỮ CẢNH GẦN NHẤT TRONG NHÓM:
{chr(10).join(ctx_lines)}

TIN CẦN TRẢ LỜI (của {tag_item['sender'] or 'thành viên'}):
{tag_item['text']}
"""


def draft_reply(prompt):
    """Gọi Claude CLI một lượt, không công cụ. Trả (ok, text, lỗi)."""
    try:
        p = subprocess.run(
            [CLAUDE, "-p", "--tools", "", "--output-format", "text"],
            input=prompt, capture_output=True, text=True, encoding="utf-8",
            timeout=150, cwd=str(VAULT))
    except subprocess.TimeoutExpired:
        return False, "", "Claude quá 150 giây"
    except Exception as e:  # noqa: BLE001
        return False, "", f"không chạy được Claude: {e}"
    out = (p.stdout or "").strip()
    if p.returncode != 0 or not out:
        return False, "", (p.stderr or "rỗng").strip()[:300]
    out = out.replace("\u2014", "-").replace("**", "")
    return True, out[:MAX_REPLY], ""


async def main():
    import zalo_cli
    conns = zalo_cli.connections()
    if not conns:
        print("KHONG_CO_KET_NOI_ZALO")
        return
    conn = conns[0]
    seen = load_seen()
    first_run = not SEEN.exists() and not DRY
    pending = []
    for tid, name in (await all_groups(zalo_cli, conn)).items():
        ok, data, err = await zalo_cli.run_cli(
            conn, ["msg", "history"], [tid], ["-t", "1", "-n", "20"], timeout=60)
        if not ok:
            print(f"LOI {name}: {err}")
            continue
        msgs = extract_messages(data)
        for m in msgs:
            mid = str(m.get("msgId") or m.get("msg_id") or m.get("cliMsgId") or "")
            text = text_of(m)
            if not mid or not TAG_RE.search(text):
                continue
            key = f"{tid}:{mid}"
            if key in seen or too_old(m):
                continue
            sender = name_of(m)
            sender_id = str(m.get("uidFrom") or m.get("senderId") or "")
            if sender_id == SMA_ID or sender.lower() == "sma":
                claim(key)  # tin của chính SMA không phải tag
                continue
            pending.append({"key": key, "group": name, "threadId": tid, "msgId": mid,
                            "sender": sender, "text": text, "history": msgs})

    if first_run:
        seen.update(i["key"] for i in pending)
        save_seen(seen)
        print(f"SEED: danh dau {len(pending)} tag cu, khong tra loi")
        return
    if DRY:
        for item in pending:
            print(json.dumps({k: item[k] for k in ("group", "msgId", "sender", "text")}, ensure_ascii=False))
        print(f"DRY-RUN: {len(pending)} tin tag chua xu ly")
        return

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    for item in pending:
        if item["threadId"] in bot_groups():
            continue
        if not claim(item["key"]):  # bộ nghe đã nhận trong lúc chờ
            continue
        rec = {k: item[k] for k in ("key", "group", "threadId", "msgId", "sender", "text")}
        rec["time"] = now
        ok, reply, err = draft_reply(build_prompt(item["group"], item["history"], item))
        if not ok:
            rec.update(sent=False, error=err)
            _failed.add(item["key"])
        else:
            ok2, _, serr = await zalo_cli.run_cli(
                conn, ["msg", "send"], [item["threadId"], reply], ["-t", "1"], timeout=60)
            rec.update(sent=ok2, reply=reply, error="" if ok2 else serr)
            if not ok2:
                _failed.add(item["key"])
        with QUEUE.open("a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    failed = sum(1 for i in pending if i["key"] in _failed)
    if failed:  # stdout rỗng = Javis không thông báo; chỉ báo khi có lỗi
        print(f"{now}: {failed} tin tag trả lời lỗi, xem zalo-tag-queue.jsonl")


def paused() -> bool:
    """True while state/zalo-tag-watch.pause holds a future epoch time."""
    try:
        return time.time() < float((STATE / "zalo-tag-watch.pause").read_text().strip())
    except (OSError, ValueError):
        return False


if __name__ == "__main__":
    if not paused():
        asyncio.run(main())
