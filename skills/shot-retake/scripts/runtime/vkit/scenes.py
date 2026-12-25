"""One-shot retakes and A/B openings, with identical protected body checks."""
from __future__ import annotations

import re

from .core import Problem, bytes_id, ensure, file_id, local_file, ratio, sentence, whole, write_doc
from .edit import preview
from .media import extract_frames, inspect_media
from .plan import build_plan, check_binding, ref_entries, resolve_range, text_items
from .shots import CAN_EDIT, samples


def copy_srt(source, out, duration):
    p = local_file(source)
    ensure(p.suffix.lower() == ".srt" and 0 < p.stat().st_size < 3_000_000,
           "Supply a small UTF-8 SRT sidecar")
    # Check and copy the same bytes, including any BOM and CRLF line endings.
    with p.open("rb") as source_data:
        data = source_data.read(3_000_000)
    ensure(0 < len(data) < 3_000_000, "Supply a small UTF-8 SRT sidecar")
    initial = bytes_id(data)
    try:
        plain = data.decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")
    except UnicodeDecodeError as e:
        raise Problem("Use UTF-8 SRT captions") from e
    ensure(not re.search(r"[\x00-\x08\x0b-\x0c\x0e-\x1f]", plain), "Unexpected control in SRT")
    items = re.split(r"\n(?:[ \t]*\n)+", plain.strip())
    pattern = r"(\d{2,3}):([0-5]\d):([0-5]\d),(\d{3})"
    last = 0
    for cue in items:
        lines = cue.splitlines()
        ensure(len(lines) >= 3 and re.fullmatch("[0-9]+", lines[0].strip()), "Number each SRT cue")
        ensure(all(t.strip() and not re.search(r"\d+:\d+:\d+[,.]\d+\s*-->", t) for t in lines[2:]),
               "Check SRT text and separate cues with a blank line")
        m = re.fullmatch(pattern + r"\s+-->\s+" + pattern, lines[1].strip())
        ensure(m, "Unreadable SRT cue timing")
        v = list(map(int, m.groups()))
        start, end = [((v[j] * 60 + v[j+1]) * 60 + v[j+2]) * 1000 + v[j+3] for j in (0, 4)]
        ensure(last <= start < end <= round(duration * 1000),
               "Check out-of-range or overlapping SRT cues")
        last = end
    target = out / "source.srt"
    with target.open("xb") as dst:
        dst.write(data)
    ensure(file_id(target) == initial == file_id(p), "Subtitle sidecar changed")
    return {"asset": initial, "cues": len(items), "copied_without_retiming": True}


def swap(path, out, *, purpose, candidate=None, candidate_rights=None, candidate_in=None,
         start=None, end=None, table=None, shot=None, rights=None, locks=None, change="",
         language="en", cta_start=None, captions=None, references=None):
    ensure(purpose in ("retake", "hook"), "Choose an interior retake or opening swap")
    sentence(change, "requested change")
    text_items(locks, "protected details", required=True)
    src = inspect_media(path)
    if purpose == "hook" and table is None and start is None:
        start = 0
    a, b = resolve_range(src, start, end, table, shot)
    ensure(rights in CAN_EDIT or (rights is None and table and table["rights"] in CAN_EDIT),
           "Use an original you own or have permission to edit")
    extra = {}
    if cta_start is not None:
        ensure(purpose == "hook" and b <= whole(cta_start, "CTA frame") < src["count"],
               "The call to action must be wholly inside the protected body")
        extra["cta"] = {"en": f"Keep the call to action from frame {cta_start} onward.",
                        "zh": f"从第 {cta_start} 帧起保留结尾的行动提示。"}
    caption_info = None
    if captions is not None:
        checked = copy_srt(captions, out, ratio(src["duration"]))
        caption_info = {"asset": checked["asset"], "local": True}
        write_doc(out / "captions.json", checked)
        extra["captions"] = {"en": "Original captions copied to source.srt. Check their wording against the new picture.",
                             "zh": "原字幕原样保存在 source.srt。请对照新画面复核字幕文意。"}
    plan = build_plan(src, start=start, end=end, table=table, shot=shot, purpose=purpose,
                      rights=rights, action="replace" if candidate else "reshoot",
                      locks=locks, change=change, candidate=inspect_media(candidate) if candidate else None,
                      candidate_in=candidate_in, candidate_rights=candidate_rights,
                      refs=ref_entries(references))
    if candidate is None:
        points = sorted(set(samples(a, b) + [f for f in (a-1, b) if 0 <= f < src["count"]]))
        context = extract_frames(path, src, points, out / "context", width=420)
        write_doc(out / "plan.json", plan)
        note = {"schema": "vs/needed-1", "status": "needs-existing-take", "frames": b - a,
                "fps": src["fps"], "width": src["width"], "height": src["height"],
                "notes": extra, "plan": plan["digest"], "captions": caption_info, "submitted": False,
                "context": context["digest"], "live_quote": None, "references": len(plan["references"])}
        write_doc(out / "needed.json", note)
        from .pickup import pickup_page
        pickup_page(out, plan, note, src, references, language)
        check_binding(plan, src, table, references=references)
        return note
    extra["change"] = sentence(change, "requested change")
    extra["locks"] = " · ".join(plan["locks"])
    return preview(path, candidate, plan, out, language=language, table=table, additional=extra,
                   caption_info=caption_info, references=references)
