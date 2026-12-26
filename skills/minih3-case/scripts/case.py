#!/usr/bin/env python3
"""See a shot, quote it with no account, then run only the approved plan."""
from __future__ import annotations

import argparse
from copy import deepcopy
from datetime import datetime, timezone
from decimal import Decimal
from fractions import Fraction
import json
import os
from pathlib import Path
import re
import shutil
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import service as svc
from vkit.core import ensure, Problem, file_id, local_file, loads, seal, verify
from vkit.media import inspect_media
from vkit.plan import ensure_edit_source

CASES = loads((HERE / "cases.json").read_text(encoding="utf-8"))
NOTICE = ("Public USD estimate. Check your account rate and key cap. No retries, optional tools or "
          "extra generations included. / 按公开价估算，请核账号费率和密钥限额。未含重拍或另外的工具。")


def private(folder):
    p = svc.jobs.private_path(folder)
    if HERE.parents[1].name == "skills" and (HERE.parents[2] / "tools/video.py").is_file():
        ensure(not p.is_relative_to(HERE.parents[2]), "Use a private folder outside this repository.")
    return p


def prices(key, first, table):
    c = CASES[key]
    shots = deepcopy(c["takes"][:1] if first else c["takes"])
    for shot in shots:
        shot["usd"] = svc.money(table[shot["tier"]] * shot["seconds"])
    return shots, svc.money(sum(Decimal(shot["usd"]) for shot in shots))


def summary(key, shots, total):
    c = CASES[key]
    mode = c["mode"] if len(shots) == len(c["takes"]) else "single"
    title, inputs, check = [c["zh"], c["en"]], [c["inputs_zh"], c["inputs_en"]], [c["review_zh"], c["review_en"]]
    if mode == "single" and len(c["takes"]) == 2:
        title = ["仅第一条 · " + title[0], "First take only · " + title[1]]
        if key == "splash":
            inputs = ["第一款的单张商品图", "One photo of the first product"]
        check = {
            "splash": ["核对这款鞋的鞋跟和搭扣。", "Check this shoe’s heel and fastening."],
            "outfit": ["核准换装帧和夹克样式。", "Check the change frame and jacket."],
            "trailer": ["检查第一镜动作和模型车轮廓。", "Check the first action and the model silhouette."],
        }[key]
    delivery = {"single": ["take-1.mp4"], "join": ["take-1.mp4","take-2.mp4","review/teaser.mp4"],
                "pair": ["take-1.mp4","take-2.mp4","review/pair.mp4"],
                "hook": ["take-1.mp4","review/master.mkv","review/after.mp4","review/index.html"],
                "retake": ["take-1.mp4","review/master.mkv","review/after.mp4","review/index.html"]}
    return dict(case=key, title=title, model=svc.MODEL, estimated_usd=total,
                paid_requests=len(shots), price_source=svc.costs.SOURCE, server_price_cap=False,
                outputs=delivery[mode]+["review/take-*/frames.json"], muted_preview=mode in ("pair","join"),
                source_on_submit=svc.jobs.source_headers(), opt_out="MINIH3_NO_SOURCE=1",
                shots=[dict(seconds=s["seconds"], tier=s["tier"], usd=s["usd"], images=s["images"],
                            usd_per_second=svc.money(Decimal(s["usd"])/s["seconds"])) for s in shots],
                orientation=c["orientation"], inputs=inputs,
                needed_images=max(max(s["images"]) for s in shots), local_edit=c["mode"] in ("retake","hook"),
                check=check, skill=c["skill"],
                basis="live", uploaded=False, new_submissions=0, notice=NOTICE)


def source_edit(key, path, start, end, duration, orientation, rights):
    if CASES[key]["mode"] not in ("retake", "hook"):
        ensure(path is None and start is None and end is None, "Only opening or retake can use a local cut.")
        return None
    ensure(path, "Provide --original locally. It is never uploaded. / 请指定本机原片。")
    path = local_file(path)
    src = ensure_edit_source(inspect_media(path))
    fps = Fraction(src["fps"])
    if key == "opening":
        ensure(start is None and end is None, "Opening always replaces the first three seconds.")
        start, end = 0, round(3 * fps)
    else:
        ensure(type(start) is int and type(end) is int and start > 0,
               "Select a middle interval with --start and --end (exclusive, zero-based frames).")
    ensure(0 <= start < end < src["count"] and end-start <= duration * fps,
           "Check the cut and source length. Leave an unchanged tail and keep the insert within its duration.")
    shape = ("1:1" if src["width"] == src["height"] else
             ("portrait" if src["width"] < src["height"] else "landscape"))
    ensure(orientation == shape, "Choose --orientation to match the local cut before paying.")
    ensure(rights in ("owned","licensed-for-edit"), "Confirm edit rights with --rights.")
    return dict(path=str(path), asset=src["asset"], start=start, end=end, fps=src["fps"],
                length=src["count"], width=src["width"], height=src["height"], rights=rights)


def design(key, first, table, paths, direction, orientation, original, start, end, rights, at):
    c = CASES[key]
    shots, total = prices(key, first, table)
    orientation = orientation or c["orientation"]
    ensure(orientation in svc.jobs.SHAPES and type(first) is bool, "Check shape or scope.")
    ensure(not first or len(c["takes"]) == 2, "Use --first only for a pair.")
    want = max(max(t["images"]) for t in shots)
    ensure(len(paths) == want, f"Expected {want} photo(s). / 请按顺序提供 {want} 张图片。")
    ensure(not direction or (len(direction) == len(shots) and all(
        isinstance(d,str) and 0 < len(d.strip()) <= 3800 and "\x00" not in d for d in direction)),
        "When changing the brief, give one --brief per shot in order.")
    for i, shot in enumerate(shots):
        if direction:
            shot["brief"] = direction[i].strip()
        b = shot["brief"]
        tokens = set(re.findall(r"<[^<>]*>", b))
        ensure(tokens == {f"<Picture {j+1}>" for j in range(len(shot["images"]))}
               and "<" not in re.sub(r"<Picture \d+>", "", b) and len(b.encode()) <= 18000,
               "Use <Picture 1> and, for two inputs in a single take, <Picture 2> in upload order.")
        ensure(1 <= shot["seconds"] <= 15 and shot["tier"] in svc.jobs.TIERS
               and 1 <= shot["seed"] < 10**15, "Unknown shot settings.")
    shots_dir = [str(local_file(p)) for p in paths]
    photos = [svc.image_file(p) for p in paths]
    ensure(len({m["sha256"] for m, _ in photos}) == len(photos), "Use distinct pictures.")
    edit = source_edit(key, original, start, end, shots[0]["seconds"], orientation, rights)
    mode = "single" if first else c["mode"]
    return seal(dict(schema="minih3/case-1", version=svc.VERSION, case=key, first=first, mode=mode,
                     model=svc.MODEL, orientation=orientation, photos=[m for m, _ in photos],
                     paths=shots_dir, shots=shots, total_usd=total, local=edit, at=at)), photos


def quote(args):
    folder = private(args.run)
    ensure(not folder.exists() and folder.parent.is_dir(), "Use a fresh folder under an existing private parent.")
    ensure(shutil.which("ffmpeg") and shutil.which("ffprobe"), "Use FFmpeg and ffprobe for files or cost for price only.")
    p, _ = design(args.case, args.first, svc.rates(), args.image, args.brief, args.orientation,
                  args.original, args.start, args.end, args.rights, datetime.now(timezone.utc).isoformat())
    folder.mkdir(mode=0o700)
    svc.jobs.save_once(folder/"plan.json", p)
    s = summary(p["case"],p["shots"],p["total_usd"])
    s.update(orientation=p["orientation"], plan=p["digest"], next="review_with_user",
             briefs=[t["brief"] for t in p["shots"]],
             image_order=[Path(f).name for f in p["paths"]], seeds=[t["seed"] for t in p["shots"]],
             upload="Original photos incl. metadata, directions and generation settings. No original video.",
             output=p["mode"], local_only={k:v for k,v in (p["local"] or {}).items() if k not in ("asset","path")})
    return s


def read_plan(folder):
    data = loads(svc.jobs.read_file(folder/"plan.json", 150000).decode())
    plan = verify(data,"minih3/case-1")
    ensure(plan["case"] in CASES and plan["version"] == svc.VERSION and plan["model"] == svc.MODEL,
           "Check the original skill version. Do not resubmit.")
    return plan


def submit(args):
    folder = private(args.run)
    p = read_plan(folder)
    ensure(args.allow_upload and args.plan == p["digest"] and
           re.fullmatch(r"[0-9]{1,5}(?:\.[0-9]{1,10})?",args.approve_usd)
           and Decimal(p["total_usd"]) == Decimal(args.approve_usd) > 0,
           "Confirm upload, the reviewed plan and the exact total USD. / 只接受确认过的素材、计划和总价。")
    ensure({x.name for x in folder.iterdir()} == {"plan.json"},svc.STOP)
    edit = p["local"] or {}
    original = edit.get("path")
    start, end = (edit.get("start"),edit.get("end")) if p["case"] == "retake" else (None,None)
    new, photos = design(p["case"], p["first"], svc.rates(), p["paths"],
                         [t["brief"] for t in p["shots"]], p["orientation"], original,
                         start, end, edit.get("rights"), p["at"])
    ensure(new == p, "Changed price, inputs or settings. Stop. / 价格、素材或规格改变，停止提交。")
    return svc.buy(p, folder, photos)


def collect(args):
    folder = private(args.run)
    plan = read_plan(folder)
    wait = getattr(args, "wait", 0)
    ensure(0 <= wait <= 7200, "Use --wait 0..7200 seconds.")
    finish = time.monotonic() + wait
    while True:
        report = svc.existing(plan, folder, args.action == "resume")
        rows = report["takes"]
        if report["files_ready"]:
            from finish import render
            report.update(render(plan, folder, zh=getattr(args, "zh", False)))
            return report
        if (time.monotonic() >= finish or not all(r.get("status") in
               ("completed","queued","in_progress") for r in rows)):
            report["next"] = ("resume" if all(r.get("status") in ("queued","in_progress","completed")
                                               for r in rows) else svc.STOP)
            return report
        time.sleep(min(45, max(0, finish-time.monotonic())))


def main(argv=None):
    os.umask(0o077)
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--version", action="version", version=svc.VERSION)
    subs = parser.add_subparsers(dest="action", required=True)
    for name in ("list", "cost", "quote", "submit", "status", "resume", "check"):
        a = subs.add_parser(name, allow_abbrev=False)
        if name in ("quote","cost"):
            a.add_argument("case",choices=tuple(CASES))
            a.add_argument("--first",action="store_true", help="Only the first take of a two-take recipe")
        if name in ("quote","submit","status","resume"):
            a.add_argument("--run",type=Path,required=True)
        if name == "quote":
            a.add_argument("--image",type=Path,action="append",required=True)
            a.add_argument("--brief",action="append",default=[],help="Replace the public direction for each shot")
            a.add_argument("--orientation",choices=svc.jobs.SHAPES)
            a.add_argument("--original",type=Path,help="Local edit only")
            a.add_argument("--rights",choices=("owned","licensed-for-edit"))
            for arg in ("--start","--end"):
                a.add_argument(arg,type=int)
        if name == "submit":
            a.add_argument("--approve-usd",required=True)
            a.add_argument("--plan",required=True)
            a.add_argument("--allow-upload",action="store_true",required=True)
        if name == "resume":
            a.add_argument("--wait",type=int,default=0)
            a.add_argument("--zh",action="store_true")
    args = parser.parse_args(argv)
    if args.action == "list":
        return {k:[v["zh"],v["en"],v["inputs_zh"],v["inputs_en"]] for k,v in CASES.items()}
    if args.action == "cost":
        ensure(not args.first or len(CASES[args.case]["takes"])==2, "This is already one take.")
        return summary(args.case,*prices(args.case,args.first,svc.rates()))
    if args.action == "check":
        svc.plus()
        return {"model":svc.MODEL,"listed":True,"version":svc.VERSION,"new_submissions":0}
    if args.action == "quote":
        return quote(args)
    if args.action == "submit":
        return submit(args)
    return collect(args)


if __name__ == "__main__":
    try:
        print(json.dumps(main(), ensure_ascii=False, indent=2))
    except (KeyboardInterrupt, Exception) as exc:
        # Network and API exceptions may contain identifiers, headers or temporary URLs.
        safe = str(exc) if isinstance(exc, (Problem, svc.costs.PriceError)) else "Check local files, settings and connectivity."
        print(safe, file=sys.stderr)
        if sys.argv[1:2] in (["submit"],["status"],["resume"]):
            print(svc.STOP, file=sys.stderr)
        raise SystemExit(2)
