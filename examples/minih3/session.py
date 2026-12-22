"""MiniH3 interactive workflow examples. Start with python3 -ISB -i in a private folder.
Read the guide and confirm each upload and billable step separately. No request on import.
"""
import csv
from decimal import Decimal
import io
import sys

import http.client, json, os, re, uuid
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT / "tools"))
import h3_job as h3
from h3_job import source_headers


def _request(path, data=None, kind="application/json", request_id=None, *, submission=False):
    if path in ("/uploads", "/uploads?for=music"):
        host = "minih3.dev"
    elif re.fullmatch(r"/v1/tools/[a-z0-9_-]+(?:/[A-Za-z0-9_-]+)?", path):
        host = "api.minih3.dev"
    else:
        raise ValueError("Unknown path")
    key = os.environ.get("MINIH3_API_KEY")
    if not key or not re.fullmatch(r"[!-~]+", key):
        raise ValueError("Set MINIH3_API_KEY privately first")
    headers = {"Authorization": "Bearer " + key, "Content-Type": kind}
    if submission and data is not None and host == "api.minih3.dev":
        headers.update(source_headers())
    if request_id is not None:
        if path != "/v1/tools/clip-v1" or not re.fullmatch(r"[a-f0-9]{32}", request_id):
            raise ValueError("Use a fresh clip request ID for a new edit")
        headers["Idempotency-Key"] = request_id
    conn = http.client.HTTPSConnection(host, timeout=90)
    try:
        conn.request("GET" if data is None else "POST", path, data, headers)
        r = conn.getresponse()
        if r.getheader("Retry-After"):
            print("Retry-After", r.getheader("Retry-After"))
        if r.status not in (200, 201, 202):
            raise RuntimeError("HTTP %d. Stop and check the original request." % r.status)
        raw = r.read(32_000_001)
        if len(raw) > 32_000_000 or r.headers.get_content_type() != "application/json":
            raise RuntimeError("Check the original request before continuing")
        answer = json.loads(raw)
        if not isinstance(answer, dict) or answer.get("error"):
            raise RuntimeError("Check the original job and usage")
        return r.status, answer
    finally:
        conn.close()

def tool(route, body=None, request_id=None):
    allowed = {"breakdown-v1", "adapt-v1", "remake-v1", "records",
               "clip-v1", "bgm-v1", "subtitle-v1", "qc-v1", "fetch-kuaishou-v1"}
    if body is None:
        if not re.fullmatch(r"jobs/[A-Za-z0-9_-]+", route):
            raise ValueError("Check the job ID")
        data = None
    else:
        if route not in allowed:
            raise ValueError("Check the tool name")
        data = json.dumps(body, allow_nan=False).encode()
    # Label paid submissions only. The free remake plan and segment preparation stay unlabelled.
    submit = route in {"breakdown-v1", "clip-v1", "bgm-v1", "subtitle-v1", "qc-v1", "fetch-kuaishou-v1"}
    if route == "adapt-v1" and isinstance(body, dict):
        submit = body.get("stage") in ("outline", "script", "shots", "all") and "edits" not in body
    return _request("/v1/tools/" + route, data, request_id=request_id, submission=submit)

def upload(file, music=False):
    p = Path(file)
    types = {".mp4": "video/mp4", ".mov": "video/quicktime", ".mp3": "audio/mpeg",
             ".wav": "audio/wav", ".m4a": "audio/mp4", ".jpg": "image/jpeg",
             ".jpeg": "image/jpeg", ".png": "image/png", ".webp": "image/webp"}
    kind = types.get(p.suffix.lower())
    if not kind or (music and not kind.startswith("audio/")):
        raise ValueError("Check the file type")
    limit = 64 if kind.startswith("video/") else 10 if kind.startswith("image/") else 20
    if p.is_symlink() or not p.is_file() or not 0 < p.stat().st_size <= limit * 1_000_000:
        raise ValueError("Check the file and its size")
    raw = p.read_bytes()
    if not 0 < len(raw) <= limit * 1_000_000:
        raise ValueError("Check size again")
    print(p.name, kind, len(raw))
    if input("Allowed to send this file? / 确认授权并上传？ [yes] ") != "yes":
        raise ValueError("Upload cancelled")
    path = "/uploads?for=music" if music else "/uploads"
    return _request(path, raw, kind)[1]["id"]

def check(job):
    code, result = tool("jobs/" + job)
    print(code, result.get("status"), result.get("breakdown_id"), result.get("version"))
    if code == 200:
        if result.get("status") in ("failed", "canceled", "cancelled"):
            raise RuntimeError("Review the original job. Do not resubmit")
        return result

def fetch_one():
    link = input("Authorized share URL / 有权使用的分享链接 ").strip()
    if link and input("Approve retrieval cost? / 同意抓取费？ [yes] ") == "yes":
        return tool("fetch-kuaishou-v1", {"url": link})[1]
    raise ValueError("Cancelled")


def analyze():
    origin = input("Source / 片源 [local, kuaishou, link, task] ").strip()
    if origin == "local":
        src = {"upload_id": video_upload}
    elif origin == "kuaishou":
        src = {"video_url": item["media_url"]}
    elif origin == "link":
        from urllib.parse import urlsplit
        url = input("Authorized video URL / 授权视频直链 ").strip()
        address = urlsplit(url)
        if address.scheme != "https" or not address.hostname or address.username is not None:
            raise ValueError("Check the HTTPS media link")
        src = {"video_url": url}
    elif origin == "task":
        task = input("Completed video ID / 已完成的视频编号 ").strip()
        if not re.fullmatch(r"(?:task|cl|bg|st)_[A-Za-z0-9_-]+", task):
            raise ValueError("Check the video ID")
        src = {"task_id": task}
    else:
        raise ValueError("Choose one source")
    mode = input("Contents / 内容 [shot, adapt, all] ").strip()
    if mode not in ("shot", "adapt", "all"):
        raise ValueError("Choose shot, adapt or all")
    parts = ["shot"] if mode == "shot" else ["shot", "story", "asset"]
    if mode == "all":
        parts.append("script")
    seconds = float(input("Actual seconds / 实际秒数 "))
    if not 0 < seconds <= 1800:
        raise ValueError("Check duration")
    import math
    cents = math.ceil(seconds / 60) * {"shot": 2, "adapt": 25, "all": 30}[mode]
    print(origin, seconds, parts, "List USD 2026-12-20", f"{cents / 100:.3f}")
    if input("Send for analysis and pay? / 同意交给模型分析并付费？ [yes] ") != "yes":
        raise ValueError("Cancelled")
    body = {**src, "seconds": seconds, "contents": parts, "model": "minimax", "async": True}
    return tool("breakdown-v1", body)[1]["job_id"]


def outline():
    text = Path("scene.txt").read_text(encoding="utf-8")
    language = input("Text language, e.g. en or zh / 原文语言 ").strip()
    if not language or not 20 <= len(text) <= 20000:
        raise ValueError("Check language and source length")
    if input("Rights and price approved? / 有权改编且同意付费？ [yes] ") != "yes":
        raise ValueError("Cancelled")
    spec = {"content": text, "seconds": 15, "orientation": "portrait",
            "language": language, "rights_confirmed": True}
    return tool("adapt-v1", {"stage": "outline", "text": spec, "async": True})[1]


def private_dir():
    here = Path.cwd().resolve()
    if any((p / ".git").exists() for p in (here, *here.parents)):
        raise ValueError("Use a private directory outside Git / 请在 Git 之外运行")
    return h3.private_path(here)


def save_local(name, payload):
    """Write once. Keep service records, links and edit notes private."""
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,94}\.(?:csv|json|md|txt)", name):
        raise ValueError("Use a simple file name")
    out = private_dir() / name
    if not isinstance(payload, str):
        payload = json.dumps(payload, indent=2, ensure_ascii=False, allow_nan=False) + "\n"
    if not payload.strip():
        raise ValueError("No data")
    with os.fdopen(os.open(out, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "w",
                   encoding="utf-8", newline="") as f:
        f.write(payload)
        f.flush()
        os.fsync(f.fileno())
    print("Saved / 已保存", name)


def row_sets(data):
    """Find actual arrays of objects without assuming a particular shot schema."""
    found = []

    def walk(value, path):
        if isinstance(value, list):
            if value and all(isinstance(item, dict) for item in value):
                found.append((path, value))
        elif isinstance(value, dict):
            for key, item in value.items():
                walk(item, [*path, str(key)])

    walk(data, [])
    if not found:
        raise ValueError("No row arrays. Read the Markdown report or the saved JSON.")
    for i, (path, rows) in enumerate(found, 1):
        print(i, json.dumps(path, ensure_ascii=False), len(rows), json.dumps(list(rows[0])[:12]))
    return [rows for _, rows in found]


def as_csv(rows):
    def safe_cell(value):
        s = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False, allow_nan=False)
        if re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]", s):
            raise ValueError("Control character in data. Inspect the JSON.")
        if s.lstrip("\ufeff \t\r\n").startswith(("=", "+", "-", "@")) or s.startswith(("\t", "\r", "\n")):
            return "'" + s
        return s

    if not isinstance(rows, list) or not rows or not all(isinstance(row, dict) for row in rows):
        raise ValueError("Choose a non-empty list of rows")
    keys = list(dict.fromkeys(k for row in rows for k in row))
    if not keys:
        raise ValueError("No columns")
    text = io.StringIO()
    writer = csv.writer(text, lineterminator="\r\n", quoting=csv.QUOTE_ALL)
    writer.writerow([safe_cell(k) for k in keys])
    for row in rows:
        writer.writerow([safe_cell(row.get(k, "")) for k in keys])
    return text.getvalue()


def choose_rows(groups):
    n = int(input("Number of the shot rows / 镜头行的列表编号 "))
    if not 1 <= n <= len(groups):
        raise ValueError("Check the list number")
    return as_csv(groups[n - 1])


def report_for(breakdown_id, language):
    if language not in ("en", "zh") or not re.fullmatch(r"bi_[0-9A-Za-z_-]+", breakdown_id):
        raise ValueError("Check the breakdown ID and language")
    status_code, result = tool("records", {"action": "report", "record_id": breakdown_id, "language": language})
    if status_code != 200 or not isinstance(result.get("markdown"), str):
        raise ValueError("Inspect the record before continuing")
    print("Language / 语言", result.get("language", "?"))
    return result["markdown"]


def next_run(session, action, **fields):
    """Keep the most recent signed run unchanged. Only prepare segment one."""
    if action not in ("record", "plan", "approve_budget", "submit_body", "next", "resume"):
        raise ValueError("Unsupported step")
    if "run" in fields or not session.get("run"):
        raise ValueError("Check the latest run")
    if action == "record":
        if fields.get("event") == "segment":
            if fields.get("n") != 1 or fields.get("status") not in ("submitted", "accepted"):
                raise ValueError("Only the first segment is supported")
            h3.task_id({"id": fields["task_id"]})
        elif fields.get("event") != "adapt":
            raise ValueError("Record an approved adaptation or segment one")
    if action == "submit_body" and (fields != {"n": 1} or type(fields["n"]) is not int):
        raise ValueError("Prepare segment one only")
    if action == "plan" and fields.get("video_model", h3.MODEL) != h3.MODEL:
        raise ValueError("This example uses Plus only")
    code, updated = tool("remake-v1", {"action": action, "run": session["run"], **fields})
    if code != 200 or not updated.get("run"):
        raise ValueError("Expected a new signed run. Check before going further")
    return updated


def approve_plan(session):
    quoted = session["quote"]["h3_total"]
    target = dollars(str(quoted))
    print("All planned video segments / 计划内全部视频段 USD", str(target))
    amount = dollars(input("Only with approval, enter that exact USD total / 经同意再输入相同总额 ").strip())
    if amount != target:
        raise ValueError("Approval cancelled / 已取消")
    return next_run(session, "approve_budget", amount=float(amount))


def dollars(value):
    if not re.fullmatch(r"[0-9]{1,6}(?:\.[0-9]{1,8})?", value) or Decimal(value) <= 0:
        raise ValueError("Check the USD amount")
    return Decimal(value)


def packet_info(packet):
    """Reject unknown shapes. Use the server-issued request and key only."""
    if not packet.get("run"):
        raise ValueError("Missing newest run")
    body = packet["body"]
    if body["model"] != h3.MODEL or not body.get("images") or not isinstance(body["images"], list):
        raise ValueError("This example needs Plus and approved images")
    seconds = body["seconds"]
    tier = re.fullmatch(r"(480p|768p)(?:横|竖)", body["resolution"])
    if not tier or type(seconds) is not int or not 5 <= seconds <= 15:
        raise ValueError("Check the tier and segment length in the official plan")
    keys = [v for k, v in packet["headers"].items() if k.lower() == "idempotency-key"]
    if len(keys) != 1 or not isinstance(keys[0], str) or not re.fullmatch(r"rm_[0-9A-Za-z_-]{1,140}-s1-a1", keys[0]):
        raise ValueError("Missing or unfamiliar request key. Stop and check the official client.")
    if not all(isinstance(s, str) and s.startswith("https://") for s in body["images"]):
        raise ValueError("Expected approved HTTPS picture references")
    raw = json.dumps(body, ensure_ascii=False, allow_nan=False, separators=(",", ":")).encode()
    return keys[0], raw, tier[1], seconds


def segment_price(packet):
    _, _, tier, seconds = packet_info(packet)
    return h3.price(tier, seconds)


def prepare_first(approved):
    path = private_dir() / "first-packet.json"
    if path.exists() or (path.parent / "first-request.json").exists():
        raise ValueError("Use the saved packet and check for a submission first")
    packet = next_run(approved, "submit_body", n=1)
    h3.save_once(path, packet)
    return packet


def read_packet():
    raw = h3.read_file(private_dir() / "first-packet.json", 16_000_000)
    return json.loads(raw)


def send_first():
    """One explicitly approved, billable POST from the n=1 example. Never retry automatically."""
    root = private_dir()
    path = root / "first-request.json"
    if path.exists() or (root / "first-result.json").exists():
        raise ValueError("Check the first request. Do not send again.")
    packet = read_packet()
    request_key, raw, tier, seconds = packet_info(packet)
    headers = h3.auth()
    amount = h3.price(tier, seconds)
    print("One paid segment / 单段付费提交", h3.MODEL, tier, seconds, "s · USD", amount)
    if dollars(input("Enter the approved one-segment USD amount / 输入确认的单段金额 ").strip()) != dollars(amount):
        raise ValueError("Cancelled")
    if input("Send this segment once and pay? / 付费提交一次？ [yes] ") != "yes":
        raise ValueError("Cancelled")
    headers.update({"Content-Type": "application/json", "Idempotency-Key": request_key})
    h3.save_once(path, {"request": request_key})
    with h3.request("POST", h3.VIDEOS, headers, raw) as reply:
        job = h3.task_id(h3.parse_reply(reply))
    h3.save_once(root / "first-result.json", {"id": job})
    return job


def find_first():
    """Use only the original request key, including after a lost HTTP response."""
    folder = private_dir()
    key = json.loads(h3.read_file(folder / "first-request.json", 512))["request"]
    receipt = folder / "first-result.json"
    expected = h3.task_id(json.loads(h3.read_file(receipt, 512))) if receipt.exists() else None
    job, summary = h3.lookup_request(key, expected)
    print(summary)
    return job, summary


def download_first():
    job, summary = find_first()
    if not job or summary.get("status") != "completed":
        raise ValueError("Wait for the original video")
    return h3.fetch_completed(job, private_dir() / "first.mp4")


if __name__ == "__main__":
    private_dir()
    print("Ready. No request sent. / 就绪，尚未发送请求。")
