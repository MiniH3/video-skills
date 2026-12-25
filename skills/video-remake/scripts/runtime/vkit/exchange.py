"""Narrow interchange. Never fetch, evaluate or follow arbitrary links in other packages."""
from __future__ import annotations

from bisect import bisect_left
from html import escape
import json
import math
from pathlib import Path
import re

from .core import Problem, contained, ensure, fraction_string, local_file, ratio, seconds, write_text
from .media import frame_time
from .shots import check_table

FENCE = chr(96) * 3


def _plain(x):
    return " ".join(x.split()).replace("|", "/").replace(chr(96), "'").replace("<", "‹").replace(">", "›")


def _md_text(x):
    return re.sub(r"([\\\[\]_*#!])", r"\\\1", escape(_plain(x), quote=False))


def _front(items):
    return "---\n" + "\n".join(items) + "\n---\n\n"


def _tokens(body):
    return max(1, math.ceil(len(body.encode("utf-8")) / 3))


def _number(value):
    s = seconds(value, 9)
    return s if "." in s else s + ".0"


def _part(path, category, lines, body):
    size = _tokens(body)
    write_text(path, _front(["videomd: 1", "part: " + category, *lines, f"tokens: {size}"]) + body)
    return size


def export_videomd(data, root):
    """Single chronological VIDEO.md v1 package with a local alias and no raw clip."""
    check_table(data)
    root = Path(root)
    (root / "video" / "shots").mkdir(parents=True, exist_ok=False)
    src, rows = data["source"], data["shots"]
    cn = data["language"] == "zh"
    label = ("镜头", "可见", "推测", "声音", "构图", "叙事作用") if cn else (
        "Shot", "Observed", "Inferred", "Sound", "Framing", "Role")
    items = []
    sizes = []
    for r in rows:
        number = r["number"]
        start = _number(ratio(r["time_in"], positive=False))
        stop = _number(ratio(r["time_out"]))
        ensure(start != stop, "This timeline exceeds the VIDEO.md decimal precision of this exporter")
        line = f"#{number:02d} {start}-{stop}"
        if r["observed"]:
            line += " | seen " + _plain(r["observed"])
        items.append(line)
        body = [f"# {label[0]} {number}", f"{r['id']} · [{r['start']}, {r['end']})"]
        for heading, key in zip(label[1:], ("observed", "inferred", "sound", "framing", "role")):
            if r[key]:
                body.extend([f"## {heading}", _md_text(r[key])])
        filename = root / "video" / "shots" / f"{number:02d}.md"
        sizes.append(_part(filename, "shot", [f"shot: {number}", f"time: [{start}, {stop}]"],
                           "\n\n".join(body)))
    body = ("# 时间轴" if cn else "# Timeline") + "\n\n" + FENCE + "videomd-timeline\n"
    body += "\n".join(items) + "\n" + FENCE
    cost = _part(root / "video" / "timeline.md", "timeline", [f"shots: {len(rows)}"], body)
    checksum = src["asset"].split(":", 1)[1]
    name = "clip-" + checksum[:12]
    default = ("按时间排列的镜头记录，未标注的内容待看片。" if cn else
               "A chronological shot sheet. Unannotated shots still need a viewing pass.")
    description = _plain(data["description"]) or default
    doc = ["videomd: 1", "name: " + name,
           "description: " + json.dumps(description, ensure_ascii=False),
           "source:", "  file: source-video", f'  sha256: "{checksum}"',
           "  duration: " + _number(ratio(src["duration"])),
           "  size: " + str(src["width"]) + "x" + str(src["height"])]
    if src["fps"]:
        doc.append("  fps: " + _number(ratio(src["fps"])))
    doc.extend([f"shots: {len(rows)}", "lang: " + data["language"]])
    status = (("剪点已核" if cn else "Cut positions confirmed") if data["confirmed_cuts"]
              else ("剪点待核" if cn else "Cut positions need review"))
    label1, label2 = ("镜头顺序", "逐镜记录") if cn else ("Chronological cuts", "Individual shot notes")
    body = (f"# {name}\n\n{_md_text(description)}\n\n{status}\n\n{FENCE}videomd-map\n"
            f"video/timeline.md | {cost} | {label1}\n"
            f"video/shots/*.md | {max(sizes)} | {label2}\n{FENCE}\n")
    write_text(root / "VIDEO.md", _front(doc) + body)


def _bounded_text(path):
    p = local_file(path)
    ensure(p.stat().st_size < 4_000_000, "Choose a smaller VIDEO.md timeline")
    return p.read_text(encoding="utf-8-sig")


def _card_fields(header, media):
    """Read plain scalar metadata for the primary source only, without evaluating YAML."""
    version = re.findall(r"^videomd[ \t]*:[ \t]*([^\n]*)$", header, re.M)
    ensure(len(version) == 1 and version[0].strip() == "1", "Expected one VIDEO.md v1 version")
    sizes = re.findall(r"^shots[ \t]*:[ \t]*([^\n]*)$", header, re.M)
    ensure(not sizes or (len(sizes) == 1 and re.fullmatch(r"[0-9]{1,8}", sizes[0].strip())),
           "Specify one integer shot count")
    lines = header.splitlines()
    sources = [(i, s.split(":", 1)[1].strip()) for i, s in enumerate(lines)
               if re.match(r"^source[ \t]*:", s)]
    ensure(len(sources) <= 1, "Multiple primary VIDEO.md sources")
    marker = "unverified"
    if sources:
        line, value = sources[0]
        detail = []
        if not value or value.startswith("#"):
            for part in lines[line+1:]:
                if not part.strip() or part.lstrip().startswith("#"):
                    continue
                if not part.startswith(" "):
                    break
                detail.append(part.strip())
        else:
            ensure(value.startswith("{") and value.endswith("}"),
                   "Use a simple indented source map or a one-line flow map")
            detail = [s.strip() for s in value[1:-1].split(",")]
        # A related video's fingerprint and an incidental mention in prose do not identify this file.
        candidates = [s.split(":", 1)[1].strip() for s in detail if re.match(
            r"""^['"]?sha256['"]?[ \t]*:""", s)]
        if candidates:
            ensure(len(candidates) == 1, "Multiple source fingerprints")
            match = re.fullmatch(r"""(['"]?)([0-9a-fA-F]{64})\1(?:[ \t]+#.*)?""", candidates[0])
            ensure(match and "sha256:" + match[2].lower() == media["asset"],
                   "The package fingerprint does not match this video")
            marker = "matches"
    return marker, int(sizes[0]) if sizes else None


def _piece(text):
    ensure(text.startswith("---\n") and "\n---\n" in text, "Missing timeline header")
    header = text[4:].split("\n---\n", 1)[0]
    for key, value in (("videomd", "1"), ("part", "timeline")):
        declared = re.findall("^" + key + r"[ \t]*:[ \t]*([^\n]*)$", header, re.M)
        ensure(len(declared) == 1 and declared[0].strip() == value, "Expected a VIDEO.md v1 timeline part")
    count = re.findall(r"^shots[ \t]*:[ \t]*([^\n]*)$", header, re.M)
    ensure(len(count) == 1 and re.fullmatch(r"[0-9]{1,8}", count[0].strip()), "Missing timeline shot count")
    blocks = re.findall(r"^" + FENCE + r"videomd-timeline[ \t]*\n(.*?)^" + FENCE +
                        r"[ \t]*$", text, re.M | re.S)
    ensure(len(blocks) <= 1, "Use only one continuous block per timeline file")
    if not blocks:
        ensure(FENCE + "videomd-timeline" not in text, "Incomplete timeline block")
        return int(count[0]), None
    lines = [x.strip() for x in blocks[0].splitlines() if x.strip()]
    ensure(0 < len(lines) == int(count[0]), "A timeline part disagrees with its shot count")
    return len(lines), lines


def _timeline_files(root):
    total, rows = _piece(_bounded_text(contained(root, "video/timeline.md")))
    folder = contained(root, "video/timeline", must_exist=False)
    ensure(not folder.exists() or folder.is_dir(), "Expected a timeline subdirectory")
    if rows is not None:
        ensure(not folder.exists() or not any(folder.glob("*.md")), "Mixed single and multi-part timelines")
        return rows, 1
    ensure(folder.is_dir(), "No timeline block or numbered parts")
    parts = []
    for p in folder.iterdir():
        if p.suffix.lower() != ".md":
            continue
        ensure(re.fullmatch(r"[0-9]{2,8}\.md", p.name) and len(parts) < 2000,
               "Use numbered local timeline parts only")
        parts.append(contained(root, "video/timeline/" + p.name))
    ensure(parts and sum(p.stat().st_size for p in parts) <= 16 * 1024 * 1024,
           "Supply numbered timeline parts up to 16 MiB in total")
    lines = []
    for p in sorted(parts):
        _, items = _piece(_bounded_text(p))
        ensure(items is not None, "A numbered timeline file is missing its block")
        lines.extend(items)
    ensure(len(lines) == total, "Timeline parts do not add up to the total shot count")
    return lines, len(parts)


def import_timeline(root, media):
    """Import contiguous times from one VIDEO.md v1 timeline. Discard all non-time text."""
    root = Path(root)
    ensure(root.is_dir() and not root.is_symlink(), "Choose a directory containing VIDEO.md")
    card = _bounded_text(contained(root, "VIDEO.md"))
    ensure(card.startswith("---\n") and "\n---\n" in card, "Missing VIDEO.md version header")
    header = card[4:].split("\n---\n", 1)[0]
    marker, size = _card_fields(header, media)
    lines, parts = _timeline_files(root)
    ensure(0 < len(lines) <= media["count"], "No valid shot rows")
    ensure(size is None or size == len(lines), "The source card and timeline have different shot counts")
    ticks = [frame_time(media, i) for i in range(media["count"] + 1)]
    offsets = []

    def nearest(t):
        j = bisect_left(ticks, t)
        k = min((i for i in (j - 1, j) if 0 <= i < len(ticks)), key=lambda i: (abs(ticks[i] - t), -i))
        # On a variable clock, compare to the adjacent interval that actually contains t.
        edge = min(max(1, j), len(ticks)-1)
        interval = ticks[edge] - ticks[edge - 1]
        ensure(abs(ticks[k] - t) <= interval / 2, "Time is outside the nearest half frame")
        offsets.append(ticks[k] - t)
        return k

    edges = []
    last = 0
    cursor = 0
    for line in lines:
        item = re.fullmatch(r"#(\d+)\s+(\d+(?:\.\d+)?)-(\d+(?:\.\d+)?)(?:\s*\|.*)?", line)
        ensure(item is not None, "A timeline row has no readable shot number and time range")
        n = int(item[1])
        ensure(n > last, "Shot numbers must increase")
        t0, t1 = ratio(item[2], positive=False), ratio(item[3])
        ensure(t0 == cursor and t1 > t0, "A gap or overlap needs review before rounding")
        b = nearest(t1)
        ensure(b > (edges[-1] if edges else 0), "A shot collapsed after rounding")
        edges.append(b)
        cursor = t1
        last = n
    ensure(edges[-1] == media["count"], "The timeline does not span this file")
    return {"imported": "VIDEO.md v1 / time fields only", "cuts": edges[:-1],
            "fingerprint": marker, "parts": parts, "text_imported": False,
            "adjusted": sum(t != 0 for t in offsets),
            "max_abs_seconds": fraction_string(max(map(abs, offsets))),
            "rounding": "nearest absolute presentation boundary, half up"}


def export_otio(data, file):
    """Write and reopen an offline cut track. Each clip references its original frame span."""
    check_table(data)
    src = data["source"]
    ensure(src["cadence"] == "cfr", "Use VIDEO.md for variable timing. This OTIO export requires CFR")
    try:
        import opentimelineio as otio
    except ImportError as exc:
        raise Problem("Install OpenTimelineIO separately or omit the OTIO export") from exc
    rate = float(ratio(src["fps"]))
    t = lambda n: otio.opentime.RationalTime(n, rate)
    span = lambda a, n: otio.opentime.TimeRange(t(a), t(n))
    timeline = otio.schema.Timeline(name="Reviewed shots" if data["confirmed_cuts"] else "Draft shots")
    timeline.metadata["source_sha256"] = src["asset"]
    timeline.metadata["fps_fraction"] = src["fps"]
    track = otio.schema.Track(name="Cuts", kind=otio.schema.TrackKind.Video)
    timeline.tracks.append(track)
    for r in data["shots"]:
        ref = otio.schema.MissingReference(available_range=span(0, src["count"]))
        ref.metadata["source_sha256"] = src["asset"]
        clip = otio.schema.Clip(name=r["id"], media_reference=ref,
                                source_range=span(r["start"], r["end"] - r["start"]))
        clip.metadata["observed"] = r["observed"]
        track.append(clip)
    text = otio.core.serialize_json_to_string(timeline)
    back = otio.core.deserialize_json_from_string(text)
    rows = [(c.name, c.source_range.start_time.value, c.source_range.duration.value)
            for c in back.tracks[0]]
    expect = [(r["id"], r["start"], r["end"] - r["start"]) for r in data["shots"]]
    ensure(rows == expect and back.duration().value == src["count"], "OTIO round trip changed the timeline")
    write_text(file, text)
