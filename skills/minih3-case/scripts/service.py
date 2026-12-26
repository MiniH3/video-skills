"""Exact Plus transport. Only buy() can start an upload or a new paid job."""
from __future__ import annotations

from decimal import Decimal
import http.client
import importlib.util
import json
from pathlib import Path
import re
import ssl
import sys
import time
from urllib.parse import urlsplit
import uuid

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "runtime"))
def bundled(name):
    # A skill run must not change another client's imports or attribution version.
    spec = importlib.util.spec_from_file_location("minih3_case_" + name, HERE / "runtime" / (name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


costs = bundled("h3_cost")
jobs = bundled("h3_job")
from vkit.core import ensure, file_id, loads, local_file, Problem
from vkit.media import inspect_media

VERSION = "0.3.0"
MODEL = jobs.MODEL
ensure(MODEL == "minimax-h3-ref2va-plus" and jobs.HOST == "api.minih3.dev", "Unexpected destination")
jobs.VIDEO_SKILLS_VERSION = VERSION
STOP = "Keep the run and check the original. Do not resubmit. / 只查原单，保留本地目录，不要重发。"


def rates():
    known = costs.parse_bytes(costs.BOOK.read_bytes())["models"][MODEL]["usd_per_second"]
    return costs.rate_table(costs.public_rows()[MODEL], known)


def money(n):
    return format(n, "f")


def plus():
    with jobs.request("GET", "/v1/models", jobs.auth()) as r:
        body = jobs.parse_reply(r)
    ensure(not body.get("has_more") and isinstance(body.get("data"), list) and
           any(isinstance(m, dict) and m.get("id") == MODEL for m in body["data"]),
           "Plus access not confirmed. Stop here. / 无法确认 Plus 权限，停止。")


def image_file(path):
    p = local_file(path)
    b = jobs.read_file(p, 10_000_000)
    if b.startswith(b"\x89PNG\r\n\x1a\n"):
        mime = "image/png"
    elif b.startswith(b"\xff\xd8\xff"):
        mime = "image/jpeg"
    elif b[:4] == b"RIFF" and b[8:12] == b"WEBP":
        mime = "image/webp"
    else:
        raise Problem("Use JPG, PNG or WebP.")
    m = inspect_media(p)
    w, h = m["width"], m["height"]
    ensure(m["kind"] == "image" and min(w, h) >= 256 and max(w, h) <= 5760
           and 2*h <= 5*w and 2*w <= 5*h and not m["rotation"],
           "Use one upright still. Sides 256–5760 pixels, aspect ratio 0.4–2.5.")
    ensure(jobs.digest(b) == jobs.digest(jobs.read_file(p, 10_000_000)), "Image changed")
    return {"sha256": jobs.digest(b), "bytes": len(b), "mime": mime, "width": w, "height": h}, b


def _temporary_upload(meta, b):
    # Only used for a multi-picture take. Do not persist, log or independently visit its URL.
    c = http.client.HTTPSConnection("minih3.dev", timeout=100, context=ssl.create_default_context())
    try:
        c.request("POST", "/uploads", body=b, headers={**jobs.auth(), "Content-Type": meta["mime"]})
        r = c.getresponse()
        ensure(r.status in (200, 201), "Temporary upload failed. No video request for this take.")
        data = jobs.parse_reply(r)
    finally:
        c.close()
    u = urlsplit(data["url"])
    host = u.hostname or ""
    ensure(u.scheme == "https" and not u.username and not u.password and u.port in (None, 443)
           and (host == "minih3.dev" or host.endswith(".minih3.dev")
                or (host.endswith((".r2.cloudflarestorage.com", ".amazonaws.com")) and u.query))
           and all(data.get(k) == meta[k] for k in ("bytes", "mime", "sha256")),
           "Upload receipt did not match the approved photo. Stop.")
    return data["url"]


def _form(fields, meta, b):
    boundary = uuid.uuid4().hex
    assert_safe = boundary.encode() not in b and boundary not in fields["prompt"]
    ensure(assert_safe, "Unsafe multipart boundary")
    start = b"--" + boundary.encode() + b"\r\n"
    chunks = [start + f'Content-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode()
              for k, v in fields.items()]
    mime = meta["mime"]
    chunks.append(start + ('Content-Disposition: form-data; name="input_reference"; '
                  f'filename="reference.{mime.split("/")[1]}"\r\nContent-Type: {mime}\r\n\r\n').encode()
                  + b + b"\r\n--" + boundary.encode() + b"--\r\n")
    return "multipart/form-data; boundary=" + boundary, b"".join(chunks)


def reprice(plan):
    table = rates()
    for take in plan["shots"]:
        ensure(Decimal(take["usd"]) == table[take["tier"]] * take["seconds"],
               "Price changed. Stop and request a new quote. / 公开价变动，先核原单，再重新报价。")


def buy(plan, folder, photos):
    """One approval covers exactly the listed takes. No POST retry, even after lost responses."""
    ensure(len(plan["shots"]) in (1, 2), "Check the number of takes")
    ensure([m for m, _ in photos] == plan["photos"], "Photos changed")
    for meta, b in photos:
        ensure(jobs.digest(b) == meta["sha256"], "Photo bytes changed")
    ensure({p.name for p in folder.iterdir()} == {"plan.json"}, STOP)
    plus()
    reprice(plan)
    jobs.save_once(folder / "started.json", {"digest": plan["digest"], "count": len(plan["shots"])})
    for i, s in enumerate(plan["shots"], 1):
        unit = folder / f"take-{i}"
        unit.mkdir(mode=0o700)
        picked = [photos[j-1] for j in s["images"]]
        fields = dict(model=MODEL, prompt=s["brief"], seed=s["seed"], resolution=s["tier"],
                      orientation=plan["orientation"], seconds=s["seconds"])
        if len(picked) == 1:
            kind, body = _form(fields, *picked[0])
        else:
            t = time.monotonic()
            fields["images"] = [_temporary_upload(*item) for item in picked]
            ensure(time.monotonic() - t < 350, "Upload links may expire. Stop.")
            kind, body = "application/json", json.dumps(fields, ensure_ascii=False).encode()
        if i > 1 or len(picked) > 1:
            reprice(plan)
        ref = uuid.uuid4().hex
        headers = {**jobs.auth(), "Content-Type": kind, "Idempotency-Key": ref}
        jobs.check_prior_receipts(unit)
        jobs.save_once(unit / "request.json", {"request": ref})
        with jobs.request("POST", jobs.VIDEOS, headers, body) as resp:
            data = jobs.parse_reply(resp)
            job = jobs.task_id(data)
        jobs.save_once(unit / "accepted.json", {"id": job})
        ensure(data.get("model", MODEL) == MODEL and data.get("status") != "failed", STOP)
        charge = (data.get("metadata") or {}).get("charged_usd")
        ensure(charge is None or Decimal(str(charge)) == Decimal(s["usd"]), STOP)
    return {"accepted": len(plan["shots"]), "estimate_usd": plan["total_usd"], "next": "resume"}


def _regular(folder, name):
    p = folder / name
    ensure(not p.is_symlink(), STOP)
    return p


def existing(plan, folder, download):
    ensure(loads(jobs.read_file(_regular(folder, "started.json"), 1024).decode()) ==
           {"digest": plan["digest"], "count": len(plan["shots"])}, STOP)
    rows = []
    for i, s in enumerate(plan["shots"], 1):
        unit = _regular(folder, f"take-{i}")
        item = {"take": i, "expected_usd": s["usd"]}
        rows.append(item)
        if not _regular(unit, "request.json").is_file():
            item.update(status="no_request_receipt", next=STOP)
            continue
        _regular(unit, "accepted.json")
        job, data = jobs.lookup(unit)
        item.update(data)
        item["verify_rate"] = (str(item.get("billed_seconds")) != str(s["seconds"])
                               or item.get("billed_resolution") != s["tier"])
        if not job or data.get("status") != "completed" or not download:
            continue
        raw = _regular(folder, f"take-{i}.mp4")
        proof = _regular(unit, "download.json")
        if proof.exists():
            doc = loads(jobs.read_file(proof, 4096).decode())
            ensure(doc["job_sha256"] == jobs.digest(job.encode()) and file_id(raw) == doc["file"], STOP)
        else:
            ensure(not raw.exists(), "Unverified existing output. Preserve it separately. " + STOP)
            jobs.fetch_completed(job, raw)
            m = jobs.check_mp4(raw)
            jobs.save_once(proof, dict(job_sha256=jobs.digest(job.encode()), file=file_id(raw), **m))
        item["file"] = raw.name
    complete = all(r.get("file") for r in rows)
    paid = [Decimal(r["charged_usd"]) for r in rows if r.get("charged_usd") is not None]
    total = sum(paid, Decimal(0)) if len(paid) == len(rows) else None
    return {"takes": rows, "files_ready": complete, "estimate_usd": plan["total_usd"],
            "reported_usd": money(total) if total is not None else None,
            "check_billing": total is None or any(r.get("verify_rate", True) or
                       Decimal(r["charged_usd"]) != Decimal(r["expected_usd"]) for r in rows),
            "new_submissions": 0}
