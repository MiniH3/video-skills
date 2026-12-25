"""Measure a read independently of the editorial timing. Never record audio or retime a cut."""
from fractions import Fraction
import hashlib
import math
import struct

from .core import (contained, digest, ensure, fields, fraction_string, local_file, ratio,
                   read_doc, seal, whole, write_doc, write_text)
from .read_ui import write_page
from .review import dual, h
from .shots import CAN_EDIT, table_csv

LIMIT_MS = 300_000


def wav_time(path):
    """One ordinary PCM RIFF per line. Count complete sample frames, including silence."""
    size = path.stat().st_size
    ensure(44 <= size <= 64 * 1024**2, "Use a 44-byte to 64 MiB PCM WAV for one line")
    sha = hashlib.sha256()
    with path.open("rb") as f:
        def take(n):
            data = f.read(n)
            ensure(len(data) == n, "The WAV file ends before the declared boundary")
            sha.update(data)
            return data

        magic, length, kind = struct.unpack("<4sI4s", take(12))
        ensure((magic, kind, length) == (b"RIFF", b"WAVE", size-8), "Check the RIFF/WAVE size")
        fmt, sample_count = None, None
        blocks = 0
        while f.tell() < size:
            blocks += 1
            ensure(blocks <= 1024, "Too many chunks in the WAV")
            key, n = struct.unpack("<4sI", take(8))
            ensure(n <= size - f.tell(), "Truncated WAV chunk")
            if key == b"fmt ":
                ensure(fmt is None and n in (16, 18), "Supply one basic PCM format chunk")
                fmt = struct.unpack("<HHIIHH", take(16))
                codec, channels, rate, byte_rate, step, bits = fmt
                ensure(codec == 1 and channels in (1, 2) and 8000 <= rate <= 192000
                       and bits in (8, 16, 24, 32), "Use mono or stereo integer PCM at 8–192 kHz")
                ensure(step == channels * (bits // 8) and byte_rate == rate * step,
                       "Inconsistent sample width or rate")
                if n == 18:
                    ensure(take(2) == b"\0\0", "Unsupported WAV extension")
            elif key == b"data":
                ensure(fmt is not None and sample_count is None and n > 0 and n % step == 0,
                       "Use one complete WAV data chunk after its format")
                sample_count = n // step
                ensure(sample_count * 1000 <= LIMIT_MS * rate, "Keep each read under five minutes")
                neutral = b"\x80" if bits == 8 else b"\0"
                left, signal = n, False
                while left:
                    buf = take(min(65536, left))
                    signal = signal or buf != neutral * len(buf)
                    left -= len(buf)
                ensure(signal, "An all-silent track cannot stand in for a read")
            else:
                ensure(key in {b"LIST", b"JUNK", b"bext", b"iXML", b"fact", b"cue ", b"PAD "},
                       "Use a simple uncompressed WAV without extra audio streams")
                left = n
                while left:
                    left -= len(take(min(left, 65536)))
            if n % 2 and f.tell() < size:
                take(1)
        ensure(sample_count is not None and not f.read(1), "Supply a complete WAV recording")
    return Fraction(sample_count, rate), {"method": "wav", "sample_frames": sample_count,
            "sample_rate": rate, "channels": channels, "bits": bits, "sha256": sha.hexdigest()}


def read_measurements(path, basis, ids):
    p = local_file(path)
    obj = fields(read_doc(p), ("schema", "basis", "lines"), label="read-through")
    ensure(obj["schema"] == "vs/read-through-1" and obj["basis"] == basis,
           "This read belongs to another scene or dialogue revision")
    rows = obj["lines"]
    ensure(isinstance(rows, list) and 1 <= len(rows) <= len(ids), "Supply one timing per read line")
    seen, results = set(), {}
    for row in rows:
        ensure(isinstance(row, dict) and row.get("id") in ids and row["id"] not in seen,
               "A spoken line is missing from the current scene or repeated")
        key = row["id"]
        seen.add(key)
        if "wav" in row:
            fields(row, ("id", "wav", "rights"), label="recorded line")
            ensure(row["rights"] in CAN_EDIT, "Confirm permission to check the recording")
            duration, record = wav_time(contained(p.parent, row["wav"]))
            record["rights"] = row["rights"]
        else:
            fields(row, ("id", "method", "milliseconds"), label="timed line")
            ensure(row["method"] in ("manual", "stopwatch"), "Use manual or stopwatch timing")
            if row["milliseconds"] is None and row["method"] == "manual":
                continue
            ms = whole(row["milliseconds"], "read duration in milliseconds", 1)
            ensure(ms <= LIMIT_MS, "Keep each read under five minutes")
            duration, record = Fraction(ms, 1000), {"method": row["method"], "milliseconds": ms}
        results[key] = duration, record
    ensure(results, "Enter at least one read duration or attach a WAV")
    return results


def prepare(out, scene, fps, lines, title, lang, path):
    """One read can be applied to an adaptation and its boards even after a panel split."""
    if not lines:
        ensure(path is None, "This scene has no spoken lines to time")
        return ""
    rate = ratio(fps)
    basis = digest({"scene": scene, "fps": fraction_string(rate), "lines": lines})
    ids = {line["id"] for line in lines}
    ensure(len(ids) == len(lines), "Duplicate voice line IDs")
    source = {"schema": "vs/read-through-1", "basis": basis, "lines": [
        {"id": v["id"], "method": "manual", "milliseconds": None} for v in lines]}
    write_doc(out / "read-through.template.json", source)
    probed = read_measurements(path, basis, ids) if path is not None else {}
    rows, spill = [], []
    for line in lines:
        key = line["id"]
        budget = line["end"] - line["start"]
        row = {"id": key, "start": line["start"], "end": line["end"],
               "budget_frames": budget, "read_frames": None, "over_frames": None,
               "status": "unmeasured", "source_timing": line["timing"], "evidence": None}
        if key in probed:
            elapsed, evidence = probed[key]
            count = math.ceil(elapsed * rate)
            row.update(read_frames=count, over_frames=max(0, count - budget),
                       status="over" if count > budget else "fits",
                       evidence={**evidence, "duration": fraction_string(elapsed)})
            if count > budget:
                spill.append(key)
        rows.append(row)
    summary = seal({"schema": "vs/read-report-1", "basis": basis, "fps": fraction_string(rate),
                    "read_count": len(probed), "line_count": len(lines), "over": spill,
                    "all_fit": len(probed) == len(lines) and not spill, "content_checked": False,
                    "timing_changed": False, "lines": rows})
    write_doc(out / "read-report.json", summary)
    table = [{**r, "method": r["evidence"]["method"] if r["evidence"] else "",
              "seconds": r["evidence"]["duration"] if r["evidence"] else ""} for r in rows]
    write_text(out / "read-report.csv", table_csv(table, ("id", "start", "end", "budget_frames",
             "read_frames", "over_frames", "seconds", "method", "source_timing", "status")))
    write_page(out, title, lines, rate, summary, lang, LIMIT_MS)
    n, t = len(probed), len(lines)
    s = '<section class="panel stack"><div class="row"><h2>' + dual("Read-through", "逐句试读") + '</h2>'
    s += '<span class="mono">' + dual(f"{n}/{t} timed", f"已核 {n}/{t} 句时长") + '</span></div>'
    if spill:
        s += '<p class="hint">' + dual("Over budget", "超时") + ' · ' + h(" · ".join(spill)) + '</p>'
    s += '<p class="meta">' + dual(
        "A timing check measures length only. Verify words and pauses. The planned cuts and captions stay unchanged.",
        "这里只核时长。请另核用词和停顿，原剪点与字幕保持不变。") + '</p>'
    s += '<nav><a class="button" href="read-through.html">' + dual("Time each line", "打开试读表") + '</a> · '
    s += '<a href="read-report.csv" download>' + dual("Timing results", "时长核对表") + '</a></nav></section>'
    return s
