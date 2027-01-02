"""Lắng nghe tin Zalo thời gian thực, trả lời ngay khi có tag @SMA / @all trong nhóm đã ghép file.

Khác zalo_tag_watch.py (quét mỗi phút): script này giữ một kết nối `javis-zalo listen` mở liên tục,
nên tin tag đến là xử lý ngay. Dùng CHUNG file đã xử lý (Javis/state/zalo-tag-seen.json) với script quét
mỗi phút, nên một tag không bao giờ được trả lời hai lần.

Chạy: python zalo_listen_tag.py            (chạy nền, tự khởi động lại nếu listener dừng)
Log:  Javis/state/zalo-listen.log  và  Javis/state/zalo-tag-queue.jsonl
"""
import asyncio
import json
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, r"C:\Users\Admin\javis-os\server")

import zalo_tag_watch as w  # noqa: E402  (dùng chung luật, prompt, bộ nhớ đã xử lý)
import zalo_cli  # noqa: E402

LOG = w.STATE / "zalo-listen.log"
RESTART_WAIT = 10  # giây chờ trước khi dựng lại listener


def log(msg):
    line = f"{datetime.now():%Y-%m-%d %H:%M:%S} {msg}"
    print(line, flush=True)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(line + "\n")


def event_text(ev):
    c = ev.get("content")
    return c if isinstance(c, str) else ""


def handle(ev, conn, threads):
    """Xử lý một sự kiện message. Trả về True nếu đã soạn và gửi trả lời."""
    tid = str(ev.get("threadId") or "")
    if tid in w.EXCLUDE or tid in w.bot_groups():
        return False
    # Mọi nhóm đều được trả lời; nhóm chưa ghép file thì chỉ trả lời, không ghi việc vào file nào.
    if tid not in threads:
        threads = {**threads, tid: "Học AI" if tid == "3254496674479898145" else f"nhóm {tid}"}
    if ev.get("isSelf") or str(ev.get("uidFrom") or "") == w.SMA_ID:
        return False
    text = event_text(ev)
    if not w.TAG_RE.search(text):
        return False
    mid = str(ev.get("msgId") or "")
    key = f"{tid}:{mid}"
    # giành tin trước (đọc lại file), để script quét mỗi phút không trả lời lại
    if not mid or not w.claim(key):
        return False
    group = threads[tid]
    sender = str(ev.get("dName") or "")
    item = {"key": key, "group": group, "threadId": tid, "msgId": mid,
            "sender": sender, "text": text, "history": []}

    ok_h, data, _ = asyncio.run(zalo_cli.run_cli(
        conn, ["msg", "history"], [tid], ["-t", "1", "-n", "20"], timeout=60))
    if ok_h:
        item["history"] = w.extract_messages(data)

    ok, reply, err = w.draft_reply(w.build_prompt(group, item["history"], item))
    rec = {k: item[k] for k in ("key", "group", "threadId", "msgId", "sender", "text")}
    rec["time"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    rec["mode"] = "listen"
    if not ok:
        rec.update(sent=False, error=err)
    else:
        ok2, _, serr = asyncio.run(zalo_cli.run_cli(
            conn, ["msg", "send"], [tid, reply], ["-t", "1"], timeout=60))
        rec.update(sent=ok2, reply=reply, error="" if ok2 else serr)
    with w.QUEUE.open("a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    log(f"tag {group} msgId={mid} sent={rec['sent']} {rec.get('error', '')}")
    return bool(rec.get("sent"))


def run_listener_once(conn, threads):
    entry = zalo_cli.direct_command()
    if entry is None:
        log("chưa có javis-zalo đã cài (direct_command trả None); thử lại sau")
        return
    argv = entry + ["--json", "listen", "-e", "message", "-f", "group"]
    env = dict(__import__("os").environ)
    home = str(conn.get("home") or "")
    env["HOME"] = home
    env["USERPROFILE"] = home
    # stderr vào file log: nếu để PIPE mà không ai đọc thì đầy bộ đệm và listener treo
    errf = LOG.open("a", encoding="utf-8")
    proc = subprocess.Popen(argv, stdout=subprocess.PIPE, stderr=errf,
                            stdin=subprocess.DEVNULL, env=env, text=True, encoding="utf-8",
                            errors="replace")
    log(f"listener bắt đầu, pid {proc.pid}")
    for line in proc.stdout:
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            ev = json.loads(line)
        except Exception:
            continue
        if ev.get("event") != "message":
            continue
        try:
            handle(ev, conn, threads)
        except Exception as e:  # noqa: BLE001 - một tin lỗi không được làm sập listener
            log(f"lỗi khi xử lý tin: {e}")
    rc = proc.wait()
    errf.close()
    log(f"listener dừng, mã {rc}")


def main():
    if "--dry-run" in sys.argv:
        threads = w.load_threads()
        log(f"dry-run: theo dõi {len(threads)} nhóm")
        return
    conns = zalo_cli.connections()
    if not conns:
        log("KHONG_CO_KET_NOI_ZALO")
        return
    conn = conns[0]
    threads = asyncio.run(w.all_groups(zalo_cli, conn))
    log(f"khởi động: theo dõi {len(threads)} nhóm")
    while True:
        try:
            run_listener_once(conn, threads)
        except Exception as e:  # noqa: BLE001
            log(f"listener lỗi: {e}")
        time.sleep(RESTART_WAIT)


if __name__ == "__main__":
    main()
