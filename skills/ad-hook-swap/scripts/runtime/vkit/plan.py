"""A single shot order. A plan is local evidence, never a purchase authorization."""
from __future__ import annotations

from .core import (contained, ensure, fields, fraction_string, ident, local_file, ratio, read_doc,
                   seal, sentence, verify, whole)
from .media import exact_range, frame_time, inspect_media, summary
from .shots import asset_id, CAN_EDIT, check_table, rights_value, shot_id

ACTIONS = ("keep", "replace", "reshoot", "generate", "missing")
PURPOSES = ("remake", "retake", "hook", "generic")


def text_items(values, name, *, required=False):
    ensure(isinstance(values, list) and (not required or len(values) > 0),
           f"Provide a list for {name}")
    items = [sentence(x, name, 800) for x in values]
    ensure(len(set(items)) == len(items), f"Duplicate {name}")
    return items


def ref_entries(path):
    """Bind user-selected, local reference files with one intended use per entry."""
    if path is None:
        return []
    p = local_file(path)
    data = fields(read_doc(p), ("schema", "items"), label="references")
    ensure(data["schema"] == "vs/references-1" and isinstance(data["items"], list),
           "Expected vs/references-1")
    items = []
    for row in data["items"]:
        fields(row, ("id", "file", "rights", "use", "exclude"), ("start", "end", "expected_asset"), "reference")
        src = contained(p.parent, row["file"])
        m = inspect_media(src)
        if "expected_asset" in row:
            ensure(asset_id(row["expected_asset"]) == m["asset"], "The selected reference picture changed")
        permitted = text_items(row["use"], "use", required=True)
        restricted = text_items(row["exclude"], "exclude", required=True)
        ensure(not set(permitted).intersection(restricted), "Resolve conflicting reference instructions")
        ref = {"id": ident(row["id"]), "asset": m["asset"], "kind": m["kind"],
               "rights": rights_value(row["rights"]), "use": permitted, "exclude": restricted}
        if m["kind"] == "video":
            a, b = exact_range(m, row.get("start", 0), row.get("end", m["count"]))
            ref.update(start=a, end=b, duration=fraction_string(frame_time(m, b) - frame_time(m, a)))
        else:
            ensure(set(row).isdisjoint(("start", "end")), "Use frame ranges only for video references")
        items.append(ref)
    ensure(len({r["id"] for r in items}) == len(items), "Reference IDs must be unique")
    ensure(len({r["asset"] for r in items}) == len(items), "Duplicate reference. Combine its instructions")
    return items


def resolve_range(media, start, end, table=None, shot=None):
    if table is None:
        ensure(shot is None, "Specify a shot sheet when using a shot ID")
        return exact_range(media, start, end)
    check_table(table, media)
    ensure(table["confirmed_cuts"], "Review and confirm cuts before binding a shot")
    ensure(shot is not None and start is None and end is None,
           "Give one stable shot ID from the sheet instead of a second range")
    r = next((r for r in table["shots"] if r["id"] == shot), None)
    ensure(r is not None, "This shot ID does not exist in the current sheet")
    return r["start"], r["end"]


def ensure_edit_source(media):
    ensure(media["kind"] == "video" and media["cadence"] == "cfr",
           "Use a constant-rate copy and confirm its new frame boundaries before editing")
    ensure(media["video_streams"] == 1 and not media["cover_art"] and not media["other_tracks"],
           "Separate alternate video, artwork, subtitles or data tracks before this edit")
    ensure(media["rotation"] == 0 and media["sar"] in (None, "0:1", "1:1"),
           "Make an upright, square-pixel copy first")
    ensure(media["field_order"] in (None, "unknown", "progressive"),
           "Convert interlaced footage explicitly")
    ensure(media["pixel_format"] in ("yuv420p", "yuv422p", "yuv444p"),
           "Use 8-bit planar YUV for lossless verification")
    ensure(media["color"].get("color_transfer") not in ("smpte2084", "arib-std-b67"),
           "Tone mapping requires a separate review")
    ensure(media["width"] % 2 == media["height"] % 2 == 0, "Use even dimensions for the viewing copy")
    ensure(media["start"] == "0/1", "Check and normalize the video start offset")
    ensure(len(media["audio"]) <= 1, "Explicitly select or mix multiple audio tracks")
    if media["audio"]:
        a = media["audio"][0]
        ensure(a["start"] == "0/1", "Check and normalize the audio offset")
        ensure(a["channels"] in (1, 2) and a["sample_rate"] > 0,
               "Use mono or stereo sound for this review")
    return media


def ensure_match(source, candidate):
    ensure_edit_source(source)
    ensure_edit_source(candidate)
    for key in ("fps", "width", "height", "pixel_format"):
        ensure(source[key] == candidate[key], f"Candidate and original differ in {key}")
    for key in ("color_range", "color_space", "color_transfer", "color_primaries"):
        a, b = source["color"][key], candidate["color"][key]
        ensure((a or "unknown") == (b or "unknown"), f"Check candidate {key} before cutting")


def protect(n, start, end):
    return [list(r) for r in ((0, start), (end, n)) if r[0] != r[1]]


def check_references(items):
    ensure(isinstance(items, list), "Use a list of local references")
    names, assets = set(), set()
    for item in items:
        is_video = item.get("kind") == "video" if isinstance(item, dict) else False
        keys = ("id", "asset", "kind", "rights", "use", "exclude")
        fields(item, keys + (("start", "end", "duration") if is_video else ()), label="reference record")
        tag = ident(item["id"], "reference ID")
        identity = asset_id(item["asset"])
        ensure(tag not in names and identity not in assets, "Duplicate reference identity")
        names.add(tag)
        assets.add(identity)
        rights_value(item["rights"])
        ensure(item["kind"] in ("image", "video", "audio"), "Unknown reference type")
        allowed = text_items(item["use"], "reference use", required=True)
        denied = text_items(item["exclude"], "reference exclusions", required=True)
        ensure(not set(allowed).intersection(denied), "Conflicting reference instructions")
        if is_video:
            ensure(whole(item["start"]) < whole(item["end"]), "Invalid video reference interval")
            ratio(item["duration"], "reference duration")


def check_binding(plan, media, table, *, references=None):
    """Check the supplied media and the current editorial decision, including rights."""
    check_plan(plan)
    ensure(summary(media) == plan["source"], "Source changed after planning")
    ensure(ref_entries(references) == plan["references"], "Reference files or their permitted uses changed")
    if plan["sheet"] is None:
        ensure(table is None, "Build a new plan for this shot sheet")
        return
    ensure(table is not None, "Supply the current shot sheet")
    a, b = resolve_range(media, None, None, table, plan["shot"])
    ensure(table["digest"] == plan["sheet"] and table["rights"] == plan["rights"] and
           (a, b) == (plan["start"], plan["end"]),
           "A revision to the shot sheet, interval or permissions needs a new plan and approval")


def check_plan(data):
    verify(data, "vs/plan-1")
    fields(data, ("schema", "digest", "source", "rights", "sheet", "shot", "purpose", "action",
                  "start", "end", "time_in", "time_out", "duration", "protected", "locks", "change",
                  "sound", "candidate", "references"), label="shot plan")
    src = data["source"]
    asset_id(src["asset"])
    if data["sheet"] is not None:
        asset_id(data["sheet"])
    check_references(data["references"])
    rights = rights_value(data["rights"])
    action = data["action"]
    purpose = data["purpose"]
    ensure(action in ACTIONS and purpose in PURPOSES, "Unknown plan action or purpose")
    a, b = exact_range(src, data["start"], data["end"])
    ensure(data["shot"] == shot_id(src["asset"], a, b), "Rebuild this plan after a boundary change")
    ensure(data["protected"] == protect(src["count"], a, b), "Protected range mismatch")
    ensure(data["sound"] == "source-only", "This edit keeps the original audio")
    ensure(purpose != "hook" or a == 0 < b < src["count"], "The opening must leave a body")
    ensure(purpose != "retake" or 0 < a < b < src["count"], "A retake needs a neighbor on both sides")
    left, right = ratio(data["time_in"], positive=False), ratio(data["time_out"])
    ensure(0 <= left < right <= ratio(src["duration"]) and right - left == ratio(data["duration"]),
           "Inconsistent duration")
    if src["cadence"] == "cfr":
        ensure((left, right) == (a / ratio(src["fps"]), b / ratio(src["fps"])),
               "Inconsistent start or end")
    sentence(data["change"], "change", blank=True)
    text_items(data["locks"], "locks")
    if action in ("keep", "replace", "generate"):
        ensure(rights in CAN_EDIT, "The original must be owned or licensed for editing")
    if action in ("replace", "generate"):
        ensure_edit_source(src)
        sentence(data["change"], "change")
        text_items(data["locks"], "locks", required=True)
        ensure(all(r["rights"] in CAN_EDIT for r in data["references"]),
               "Reference-only or unknown assets cannot be assigned to an edit")
    if action == "replace":
        c = data["candidate"]
        ensure(c is not None and c["rights"] in CAN_EDIT, "Missing candidate edit rights")
        fields(c, ("media", "rights", "start", "end"), label="candidate")
        ensure_match(src, c["media"])
        asset_id(c["media"]["asset"])
        exact_range(c["media"], c["start"], c["end"])
        ensure(c["end"] - c["start"] == b - a, "Candidate duration must match the edit")
    else:
        ensure(data["candidate"] is None, "Only a replacement can have a candidate")
    return data


def build_plan(media, *, action, rights, start=None, end=None, table=None, shot=None,
               purpose="generic", locks=None, change="", refs=None, candidate=None,
               candidate_rights=None, candidate_in=None):
    a, b = resolve_range(media, start, end, table, shot)
    if table is not None:
        ensure(rights in (None, table["rights"]), "The sheet and plan have different rights")
        rights = table["rights"]
    left, right = frame_time(media, a), frame_time(media, b)
    used = None
    if candidate is not None:
        ensure(action == "replace", "Choose replace when supplying an existing shot")
        if candidate_in is None:
            ensure(candidate.get("count") == b - a,
                   "Duration mismatch. Supply an explicit in-frame only for a deliberate trim")
        pos = 0 if candidate_in is None else whole(candidate_in, "candidate in-frame")
        used = {"media": summary(candidate), "rights": rights_value(candidate_rights or "unknown"),
                "start": pos, "end": pos + (b - a)}
    else:
        ensure(candidate_in is None and candidate_rights is None, "No candidate was supplied")
    doc = seal({"schema": "vs/plan-1", "source": summary(media), "rights": rights or "unknown",
                "sheet": table["digest"] if table else None, "shot": shot_id(media["asset"], a, b),
                "purpose": purpose, "action": action, "start": a, "end": b,
                "time_in": fraction_string(left), "time_out": fraction_string(right),
                "duration": fraction_string(right - left), "protected": protect(media["count"], a, b),
                "locks": text_items(locks or [], "locks"),
                "change": sentence(change, "change", blank=True), "sound": "source-only",
                "candidate": used, "references": refs or []})
    return check_plan(doc)
