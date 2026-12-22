"""One photo, one preflight, at most one POST per private run directory.

MiniH3 Plus only. Use through tools/video.py. Quote reads the live public catalog.
No automatic retries, redirects, replacement model or persisted API key.
"""
from __future__ import annotations

from contextlib import contextmanager
from decimal import Decimal
import hashlib
import http.client
import json
import os
from pathlib import Path
import re
from runpy import run_path
import shutil
import subprocess
import tempfile
from urllib.parse import urlencode
import uuid

from vkit import __version__ as VIDEO_SKILLS_VERSION
from vkit.core import Problem, ensure


ROOT = Path(__file__).resolve().parents[1]
PRICES = ROOT / "skills" / "estimate-h3-cost" / "scripts" / "h3_cost.py"
MODEL = "minimax-h3-ref2va-plus"
HOST = "api.minih3.dev"
VIDEOS = "/v1/videos"
TIERS = ("480p", "768p")
SHAPES = ("1:1", "portrait", "landscape")
MAX_FILE = 256 * 1024 * 1024
RECOVER = "Keep this folder. Run status, check usage and do not submit again. / 保留目录，先查原单和用量，勿重发。"


def arguments(parser, key):
    add = parser.add_argument
    if key == "quote":
        add("--out", type=Path, required=True, help="New private folder outside this checkout")
        add("--tier", choices=TIERS, default="480p")
        add("--orientation", choices=SHAPES, default="1:1")
        add("--seconds", type=int, choices=range(1, 16), default=5)
    else:
        add("--run", type=Path, required=True, help="Private folder created by quote")
    if key in ("quote", "submit"):
        add("--image", type=Path, required=True, help="Local JPEG, PNG or WebP of up to 10 MB")
        add("--prompt-file", type=Path, required=True, help="Local UTF-8 text for <Picture 1>")
    if key == "submit":
        add("--approve-usd", required=True, help="Approve the exact public estimate. Set a key cap separately")
        add("--allow-upload", action="store_true", required=True, help="Send this photo and prompt, once")
    if key == "fetch":
        add("--out", type=Path, required=True, help="New .mp4 outside the checkout. Never overwritten")


def digest(b):
    return hashlib.sha256(b).hexdigest()


def read_file(p, maximum):
    ensure(p.is_file() and not p.is_symlink(), "Use a local regular file / 请选择本机普通文件")
    with p.open("rb") as f:
        b = f.read(maximum + 1)
    ensure(0 < len(b) <= maximum, "Empty or oversized input / 文件为空或过大")
    return b


def private_path(p):
    ensure(not p.is_symlink(), "Use a private path without links")
    p = p.resolve()
    ensure(not p.is_relative_to(ROOT), "Keep private job files outside the checkout / 请在仓库外保存私有文件")
    return p


def save_once(path, data):
    raw = (json.dumps(data, sort_keys=True) + "\n").encode()
    try:
        fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError:
        raise Problem(RECOVER) from None
    with os.fdopen(fd, "wb") as f:
        f.write(raw)
        f.flush()
        os.fsync(f.fileno())
    if os.name == "posix":
        fd = os.open(path.parent, os.O_RDONLY)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)


def price(tier, seconds):
    # Reuse the audited parser. It rejects unknown prices and never evaluates server code.
    cost = run_path(str(PRICES))
    try:
        known = cost["parse_bytes"](cost["BOOK"].read_bytes())["models"][MODEL]["usd_per_second"]
        row = cost["public_rows"]()[MODEL]
        rates = cost["rate_table"](row, known)
        return format(rates[tier] * seconds, "f")
    except (OSError, KeyError, ValueError, TypeError, AttributeError, http.client.HTTPException):
        raise Problem("No verified current quote. No upload. / 无法核价，未上传。") from None


def inspect_inputs(args):
    photo = read_file(args.image, 10_000_000)
    if photo.startswith(b"\xff\xd8\xff"):
        kind = "jpeg"
    elif photo.startswith(b"\x89PNG\r\n\x1a\n"):
        kind = "png"
    elif photo[:4] == b"RIFF" and photo[8:12] == b"WEBP":
        kind = "webp"
    else:
        raise Problem("Expected JPEG, PNG or WebP")
    prompt = read_file(args.prompt_file, 24000).decode("utf-8-sig").strip()
    ensure(prompt and "\0" not in prompt and "<Picture 1>" in prompt, "Mention <Picture 1> in the brief")
    extra = re.findall(r"<(?:Picture|Audio|Video)\s+[^>]+>", prompt, re.I)
    ensure(all(s == "<Picture 1>" for s in extra), "Only <Picture 1> is supplied")
    return photo, kind, prompt


def spec(inputs, tier, orientation, seconds):
    photo, kind, prompt = inputs
    ensure(tier in TIERS and orientation in SHAPES and type(seconds) is int and 1 <= seconds <= 15,
           "Invalid run settings")
    return dict(model=MODEL, resolution=tier, orientation=orientation, seconds=seconds,
                image_sha256=digest(photo), image_type=kind, prompt_sha256=digest(prompt.encode()))


def quote(args):
    folder = private_path(args.out)
    ensure(not folder.exists(), "Use a new quote folder / 报价请用新目录")
    plan = spec(inspect_inputs(args), args.tier, args.orientation, args.seconds)
    plan["estimate_usd"] = price(args.tier, args.seconds)
    folder.mkdir(mode=0o700)
    save_once(folder / "quote.json", plan)
    print("No upload. Check this price against your account and key cap before submit. / 未上传，提交前请核账号费率与限额。")
    return plan


def multipart(plan, inputs):
    photo, kind, prompt = inputs
    boundary = uuid.uuid4().hex
    while boundary.encode() in photo or boundary in prompt:
        boundary = uuid.uuid4().hex
    start = b"--" + boundary.encode() + b"\r\n"
    parts = []
    for key in ("model", "resolution", "orientation", "seconds", "prompt"):
        value = prompt if key == "prompt" else str(plan[key])
        parts.append(start + f'Content-Disposition: form-data; name="{key}"\r\n\r\n'.encode()
                     + value.encode() + b"\r\n")
    header = f'Content-Disposition: form-data; name="input_reference"; filename="input.{kind}"\r\n'
    parts.append(start + header.encode() + f"Content-Type: image/{kind}\r\n\r\n".encode()
                 + photo + b"\r\n--" + boundary.encode() + b"--\r\n")
    return f"multipart/form-data; boundary={boundary}", b"".join(parts)


def auth():
    key = os.environ.get("MINIH3_API_KEY", "")
    ensure(re.fullmatch(r"[!-~]+", key), "Set MINIH3_API_KEY privately / 请私下配置密钥")
    return {"Authorization": "Bearer " + key}


def source_headers():
    """Fixed release labels for this client. No extra request or local identifier."""
    if os.environ.get("MINIH3_NO_SOURCE"):
        return {}
    return {"X-MiniH3-Source": "github-video-skills",
            "X-MiniH3-Source-Version": VIDEO_SKILLS_VERSION}


@contextmanager
def request(method, path, headers, body=None):
    if method == "POST" and path == VIDEOS and HOST == "api.minih3.dev":
        headers = {**headers, **source_headers()}
    conn = http.client.HTTPSConnection(HOST, timeout=75)
    try:
        conn.request(method, path, body=body, headers=headers)
        res = conn.getresponse()
        if res.status == 409 and path.endswith("/content"):
            raise Problem("Video still being prepared. Wait before fetch. / 等待后仅重试取片。")
        if res.status == 410 and path.endswith("/content"):
            raise Problem("Expired file. Stop fetching. / 文件已过期，停止下载。")
        ensure(200 <= res.status < 300, f"HTTP {res.status}. {RECOVER}")
        yield res
    except (OSError, http.client.HTTPException, ValueError, KeyError, TypeError) as exc:
        if isinstance(exc, Problem):
            raise
        raise Problem(RECOVER) from None
    finally:
        conn.close()


def parse_reply(res):
    raw = res.read(2_000_001)
    ensure(len(raw) <= 2_000_000 and res.headers.get_content_type() == "application/json", RECOVER)
    data = json.loads(raw, parse_float=Decimal)
    ensure(isinstance(data, dict), RECOVER)
    return data


def task_id(data):
    value = data.get("id")
    ensure(isinstance(value, str) and re.fullmatch(r"task_[A-Za-z0-9_-]{1,190}", value), RECOVER)
    return value


def check_prior_receipts(folder):
    """An interrupted restore may leave the receipt without the request file."""
    for name in ("accepted.json", "first-request.json", "first-result.json"):
        prior = folder / name
        ensure(not prior.exists() and not prior.is_symlink(),
               "Prior order files found. Keep this folder. Do not resubmit. "
               "If you have the ID, see guides/api.md#bill. "
               "/ 发现原单文件，保留目录，勿重发。有任务号请看 guides/api.md#bill。")


def checked_plan(folder, args):
    check_prior_receipts(folder)
    ensure(not (folder / "request.json").exists() and not (folder / "request.json").is_symlink(), RECOVER)
    plan = json.loads(read_file(folder / "quote.json", 4096))
    inputs = inspect_inputs(args)
    values = spec(inputs, plan["resolution"], plan["orientation"], plan["seconds"])
    amount = plan["estimate_usd"]
    ensure(values == {k: v for k, v in plan.items() if k != "estimate_usd"},
           "Image, prompt or settings changed. Quote again. / 素材或设置已改，请重新估价。")
    ensure(args.allow_upload and re.fullmatch(r"[0-9]{1,5}(?:\.[0-9]{1,10})?", args.approve_usd)
           and Decimal(args.approve_usd) > 0 and Decimal(args.approve_usd) == Decimal(amount),
           "Review and approve the exact USD estimate / 请核准本次估算金额")
    ensure(Decimal(amount) == Decimal(price(plan["resolution"], plan["seconds"])),
           "Public price changed. Start with a fresh quote. / 公开价变化，请重新核价。")
    return plan, inputs


def submit(folder, args):
    plan, inputs = checked_plan(folder, args)
    headers = auth()
    content_type, body = multipart(plan, inputs)
    ref = uuid.uuid4().hex
    headers.update({"Content-Type": content_type, "Idempotency-Key": ref})
    # O_EXCL makes a second invocation stop before the POST, even after a lost response.
    check_prior_receipts(folder)
    save_once(folder / "request.json", {"request": ref})
    with request("POST", VIDEOS, headers, body) as res:
        job = task_id(parse_reply(res))
    save_once(folder / "accepted.json", {"id": job})
    return {"submitted": True, "next": "status", "job_record": "accepted.json"}


def lookup(folder):
    ref = json.loads(read_file(folder / "request.json", 512))["request"]
    ensure(re.fullmatch("[0-9a-f]{32}", ref), RECOVER)
    accepted = folder / "accepted.json"
    expected = task_id(json.loads(read_file(accepted, 512))) if accepted.exists() else None
    return lookup_request(ref, expected)


def lookup_request(ref, expected_job=None):
    """Read an existing request, including one sent with another MiniH3 client."""
    ensure(isinstance(ref, str) and re.fullmatch(r"[0-9A-Za-z:._-]{1,160}", ref), RECOVER)
    path = VIDEOS + "?" + urlencode({"idempotency_key": ref})
    with request("GET", path, auth()) as res:
        data = parse_reply(res)
    state = data.get("idempotency_status")
    ensure(state in ("found", "unresolved", "not_found"), RECOVER)
    if state != "found":
        return None, {"lookup": state, "next": RECOVER}
    ensure(len(data["data"]) == 1, RECOVER)
    row = data["data"][0]
    job = task_id(row)
    if expected_job is not None:
        ensure(expected_job == job, RECOVER)
    ensure(row["status"] in ("queued", "in_progress", "completed", "failed"), RECOVER)
    ensure(row.get("model", MODEL) == MODEL, RECOVER)
    meta = row.get("metadata") or {}
    ensure(meta.get("idempotency_key", ref) == ref, RECOVER)
    summary = {"lookup": state, "status": row["status"], "expires_at": row.get("expires_at")}
    for field in ("billed_resolution", "billed_seconds", "charged_usd"):
        # Null is unknown, never a zero inferred from a missing billing field.
        value = meta.get(field)
        summary[field] = str(value) if value is not None else None
    return job, summary


def check_mp4(part):
    # Verify the video stream before publishing a download. Do not pass secrets to ffprobe.
    env = {k: os.environ[k] for k in ("PATH", "SYSTEMROOT", "TMPDIR", "TEMP") if k in os.environ}
    try:
        raw = subprocess.check_output([
            "ffprobe", "-v", "error", "-protocol_whitelist", "file", "-f", "mov",
            "-select_streams", "v:0", "-count_frames", "-show_entries",
            "stream=codec_type,nb_read_frames,width,height", "-of", "json", str(part)
        ], stdin=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120, env=env)
        stream = json.loads(raw)["streams"][0]
        ensure(stream["codec_type"] == "video" and int(stream["nb_read_frames"]) > 0, "Empty video")
        return {k: int(stream[k]) for k in ("width", "height", "nb_read_frames")}
    except (OSError, subprocess.SubprocessError, ValueError, KeyError, IndexError, TypeError):
        raise Problem("ffprobe could not verify the file. Check ffprobe and retry fetch only.") from None


def download(res, path):
    ensure(res.headers.get_content_type() in ("video/mp4", "application/octet-stream"), "Expected MP4")
    size = res.getheader("Content-Length")
    expected = int(size) if size is not None else None
    ensure(expected is None or 0 < expected <= MAX_FILE, "Unexpected download size")
    total = 0
    with tempfile.TemporaryDirectory(prefix=".fetch-", dir=path.parent) as folder:
        part = Path(folder) / "video.mp4"
        with part.open("xb") as f:
            while True:
                block = res.read(131072)
                if not block:
                    break
                total += len(block)
                ensure(total <= MAX_FILE, "Download exceeds the local limit of 256 MiB")
                f.write(block)
        ensure(total > 0 and (expected is None or total == expected), "Incomplete file. Retry fetch only")
        report = check_mp4(part)
        part.chmod(0o600)
        os.link(part, path)
    return {**report, "bytes": total}


def dispatch(args):
    if args.key == "quote":
        return quote(args)
    folder = private_path(args.run)
    ensure(folder.is_dir(), "Use the private folder made by quote")
    if args.key == "submit":
        return submit(folder, args)
    ensure(args.key in ("status", "fetch"), "Unknown job operation")
    if args.key == "fetch":
        path = private_path(args.out)
        ensure(path.suffix.lower() == ".mp4" and not path.exists() and path.parent.is_dir(),
               "Choose a new .mp4 in a private folder")
        ensure(shutil.which("ffprobe"), "Install ffprobe before fetching")
    job, summary = lookup(folder)
    if args.key == "status":
        return summary
    ensure(job and summary.get("status") == "completed", "No completed task. Check status. / 先查原单。")
    return {**summary, **fetch_completed(job, path)}


def fetch_completed(job, path):
    safe_id = task_id({"id": job})
    with request("GET", f"{VIDEOS}/{safe_id}/content", auth()) as res:
        return download(res, path)


def invoke(args):
    try:
        result = dispatch(args)
    except (Problem, OSError, KeyError, ValueError, IndexError, AttributeError, TypeError) as exc:
        if isinstance(exc, Problem):
            raise
        raise Problem("Check files and permissions. If submission started, " + RECOVER) from None
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0
