"""Turn one editable timing sheet into review notes, a frame map and a local HTML player.

One flat picture track. The source positions use the same frame rate as the edit.
No account, uploads, media rendering or automatic approval.
"""
import argparse
import csv
import io
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "tools"))
from vkit.adapt import cue_time
from vkit.core import Problem, ensure, fraction_string, ident, package, ratio, write_doc, write_text
from vkit.media import inspect_media
sys.path.insert(0, str(HERE))
from player import player

FIELDS = ("id", "fps", "start", "end_exclusive", "source", "source_in",
          "action_en", "action_zh", "check_en", "check_zh")


def integer(value):
    ensure(isinstance(value, str) and re.fullmatch(r"[0-9]{1,9}", value), "Use whole frame numbers")
    return int(value)


def sheet(file):
    ensure(file.is_file() and not file.is_symlink() and file.stat().st_size < 1_000_000, "Select one CSV under 1 MB")
    with file.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, strict=True)
        ensure(reader.fieldnames == list(FIELDS), "Keep the original column headings")
        slots = list(reader)
    ensure(0 < len(slots) <= 500, "Use 1 to 500 rows")
    seen = set()
    rate = ratio(slots[0]["fps"])
    ensure(1 <= rate <= 240, "Check the exact frames per second")
    current = 0
    for row in slots:
        ensure(None not in row and all(isinstance(x, str) for x in row.values()), "Missing or extra cells")
        slot = ident(row["id"])
        ensure(slot not in seen and ratio(row["fps"]) == rate, f"{slot} needs a unique ID and common frame rate")
        seen.add(slot)
        start, stop = integer(row["start"]), integer(row["end_exclusive"])
        ensure(start == current < stop, f"{slot} must start at frame {current} and have positive length")
        ensure(stop <= rate * 86400, "Split timelines longer than 24 hours")
        row.update(start=start, end_exclusive=stop)
        ident(row["source"], "source label")
        if row["source_in"].strip():
            row["source_in"] = integer(row["source_in"])
        else:
            row["source_in"] = ""
        for key in FIELDS[6:]:
            s = row[key].strip()
            ensure(0 < len(s) <= 400 and not re.search(r"[\x00-\x1f]|-->|^[=+@-]", s),
                   f"{slot} needs one plain line for {key}")
            row[key] = s
        current = stop
    return rate, slots


def measure(media, fps, count):
    meta = inspect_media(media)
    ensure(meta["kind"] == "video", "Supply a finished video")
    result = {"frames": meta["count"], "cadence": meta["cadence"], "fps": meta.get("fps"),
              "width": meta["width"], "height": meta["height"], "audio_tracks": len(meta["audio"])}
    same_clock = meta["cadence"] == "cfr" and meta.get("fps") and ratio(meta["fps"]) == fps
    result["offset_frames"] = meta["count"] - count if same_clock else None
    result["timing"] = "different clock" if not same_clock else "length mismatch" if result["offset_frames"] else "same length"
    return result


def library(folder, language):
    entries = []
    for i in range(1, 25):
        code = f"{i:02}"
        source = HERE / "sheets" / (code + ".csv")
        rate, rows = sheet(source)
        paths = list(HERE.glob(code + "-*.md"))
        ensure(len(paths) == 1 and re.fullmatch(r"[0-9]{2}-[a-z0-9-]+\.md", paths[0].name), "Need one matching guide")
        guide = paths[0].read_text(encoding="utf-8")
        english = re.search(r"^# " + code + " · (.+)$", guide, re.M)
        chinese = re.search(r"^\*\*" + code + r" · (.+?)\*\*", guide, re.M)
        ensure(english and chinese, "Check guide titles for " + code)
        entries.append(dict(id=code, fps=fraction_string(rate), rate=float(rate), rows=rows,
                            en=english.group(1), zh=chinese.group(1), link=paths[0].name,
                            sheet=source.read_text(encoding="utf-8")))
    player(folder, entries, language, "review.html")


def publish(out, fps, rows, report, lang, code):
    stamps = []
    clock = io.StringIO()
    writer = csv.writer(clock, lineterminator="\n")
    writer.writerow(("id", "start", "end_exclusive", "in_seconds", "out_seconds",
                     "source", "source_in", "source_end_exclusive"))
    beats = []
    for n, row in enumerate(rows, 1):
        a, b = row["start"], row["end_exclusive"]
        take = row["source_in"]
        writer.writerow((row["id"], a, b, fraction_string(a / fps), fraction_string(b / fps),
                         row["source"], take, take + b - a if take != "" else ""))
        role = row["action_" + lang]
        caption = (row["id"] + " · " + role).replace("<", "‹").replace(">", "›")
        stamps.append(f"{n}\n{cue_time(a, fps)} --> {cue_time(b, fps)}\n{caption}")
        beats.append(dict(id=row["id"], frames=b-a, role=role))
    write_text(out / "cut-list.csv", clock.getvalue())
    write_text(out / "review-notes.srt", "\n\n".join(stamps) + "\n")
    write_doc(out / "rhythm.json", dict(schema="vs/rhythm-1", fps=fraction_string(fps),
                                         rights="reference-only", shots=beats))
    write_doc(out / "report.json", report)
    entry = dict(id=code, fps=fraction_string(fps), rate=float(fps), rows=rows, media=report.get("media"))
    player(out, [entry], lang)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    which = parser.add_mutually_exclusive_group(required=True)
    which.add_argument("--library", action="store_true", help="Build the single offline page for all 24 tasks")
    which.add_argument("--task", help="01 to 24")
    which.add_argument("--sheet", type=Path, help="Your edited copy of a sheet")
    parser.add_argument("--media", type=Path, help="Compare a local video to the plan with ffprobe")
    parser.add_argument("--language", choices=("en", "zh"), default="en")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    file = args.sheet
    if args.task is not None:
        if not re.fullmatch(r"\d{1,2}", args.task) or not 1 <= int(args.task) <= 24:
            parser.error("Pick a task from 01 to 24")
        file = HERE / "sheets" / f"{int(args.task):02}.csv"
    try:
        if args.library:
            ensure(not args.media, "Select one task or edited sheet for a file check")
            with package(args.out) as folder:
                library(folder, args.language)
            print(args.out / "review.html")
            return 0
        fps, rows = sheet(file)
        n = rows[-1]["end_exclusive"]
        report = dict(planned_frames=n, fps=fraction_string(fps), planned_seconds=fraction_string(n / fps))
        if args.media:
            report["media"] = measure(args.media, fps, n)
        with package(args.out) as folder:
            publish(folder, fps, rows, report, args.language, file.stem if args.task else "custom")
    except (Problem, csv.Error, KeyError, OSError, ValueError, TypeError) as exc:
        parser.error(str(exc) if isinstance(exc, Problem) else "Check the sheet, media and destination")
    print(args.out / "index.html")
    if args.media:
        print(report["media"])
        if report["media"]["offset_frames"] != 0:
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
