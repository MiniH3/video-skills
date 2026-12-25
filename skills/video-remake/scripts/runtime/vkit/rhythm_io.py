"""Read only the public ReelBench timing columns. No foreign paths, scripts or notes are read as inputs."""
from decimal import Decimal
from fractions import Fraction
import json

from .core import (_bad_number, _pairs, bytes_id, ensure, fraction_string, local_file,
                   ratio, seal, seconds, write_doc)
from .review import dual, h, heading, pg
from .shots import rights_value


def _clock(value):
    ensure(type(value) in (int, Decimal), "Supply JSON numbers for each time")
    if isinstance(value, Decimal):
        ensure(value.is_finite() and -12 <= value.as_tuple().exponent <= 6, "Unexpected time precision")
    ensure(0 <= value <= 86400, "Only local shot lists of at most 24 hours are supported")
    return Fraction(value)


def read_reelbench(file, target_fps, rights, language):
    """One-way timing handoff. The new rhythm is reference-only at a chosen target rate."""
    ensure(rights_value(rights) != "unknown", "Confirm permission to study this timing")
    ensure(target_fps is not None, "Set --target-fps for the new rhythm")
    fps = ratio(target_fps, "target frame rate")
    ensure(1 <= fps <= 240, "Use a target rate between 1 and 240")
    path = local_file(file)
    ensure(path.stat().st_size <= 16 * 1024 * 1024, "Supply a small shot list")
    raw = path.read_bytes()
    src = bytes_id(raw)
    doc = json.loads(raw.decode("utf-8-sig"), object_pairs_hook=_pairs,
                     parse_float=Decimal, parse_constant=_bad_number)
    ensure(isinstance(doc, dict) and isinstance(doc.get("meta"), dict) and
           isinstance(doc.get("seedCuts"), list) and isinstance(doc.get("manualCuts"), list),
           "Expected a ReelBench shot list with meta, seedCuts and manualCuts")
    duration = _clock(doc["meta"]["durationSeconds"])
    shots = doc["shots"]
    ensure(isinstance(shots, list) and 1 <= len(shots) <= 20000, "Expected 1–20000 shots")
    intervals, rows = [], []
    source_time, frame = Fraction(0), 0
    for i, old in enumerate(shots, 1):
        key = f"S{i:02d}"
        ensure(isinstance(old, dict) and old["id"] == key, f"Check the numbering near {key}")
        a, b, length = (_clock(old[k]) for k in ("start", "end", "seconds"))
        ensure(a == source_time and b > a and b - a == length,
               f"Check the start, end and duration at {key}. No gaps or overlaps")
        # Quantize each absolute boundary once. On a tie choose the later frame.
        end = int(b * fps + Fraction(1, 2))
        ensure(end > frame, f"{key} would disappear. Choose a higher target rate or revise upstream")
        intervals.append({"id": key, "frames": end - int(frame),
                          "role": f"Reference interval {i}" if language == "en" else f"节奏参考 {i}"})
        rows.append({"id": key, "start_seconds": fraction_string(a), "end_seconds": fraction_string(b),
                     "start": int(frame), "end": end, "end_error_seconds": fraction_string(end/fps - b)})
        source_time, frame = b, end
    ensure(duration == source_time, "The last shot and the reported running time disagree")
    info = {"schema": "vs/rhythm-1", "rights": "reference-only", "fps": fraction_string(fps),
            "description": "Timing reference from ReelBench " + src, "shots": intervals}
    record = seal({"schema": "vs/timing-import-1", "format": "ReelBench shots.json",
                   "source": src, "input_rights": rights, "original_media_checked": False,
                   "target_fps": info["fps"], "target_frames": int(frame), "boundaries": rows,
                   "status": "review-only", "preserved": ["order", "id", "timing_columns"],
                   "rounding": "nearest absolute boundary, half up"})
    return info, record


def import_reelbench(file, target_fps, rights, language, out):
    rhythm, log = read_reelbench(file, target_fps, rights, language)
    target = out / "rhythm.json"
    write_doc(target, rhythm)
    write_doc(out / "timing.json", log)
    intro = dual("Only shot timing was imported. Check the new pace before making a plan. "
                 "The original file, descriptions, audio and motion measurements stay with their owner.",
                 "只读取镜号和时序。先核对新节拍。原片、描述、音频和运动测量均未导入。")
    body = heading(dual("Reference only", "仅参考节奏"), dual("Check the new timing", "复核新节拍"), intro)
    body += '<section class="panel stack"><div class="row"><strong class="mono">' + h(log["target_fps"])
    body += f' fps · {log["target_frames"]} f</strong><a href="rhythm.json" download>' + dual(
        "Download rhythm", "下载节奏表") + '</a></div><p>'
    body += dual("Each end is rounded once to the nearest target frame. Ties go forward. "
                 "The differences below refer to the supplied times, which may have already been rounded.",
                 "每个结束时间独立对齐到最近的目标帧，恰好半帧时向后取整。误差相对输入秒数计算，原表本身可能已经取整。")
    body += '</p><p class="meta">' + dual(
        "No original footage was checked. Use the new rhythm as a guide for your own material.",
        "没有核对源视频。新节奏表只供安排自己的素材。") + '</p></section>'
    labels = [dual("Shot", "镜号"), dual("End", "结束"), dual("Frames", "目标帧段"), dual("Drift", "尾差")]
    body += '<div class="interval labels">' + "".join("<span>"+s+"</span>" for s in labels) + '</div>'
    for row in log["boundaries"]:
        stamp = seconds(ratio(row["end_seconds"]), 5)
        delta = seconds(1000*ratio(row["end_error_seconds"], positive=False), 3)
        body += (f'<div class="interval"><strong>{h(row["id"])}</strong>'
                 f'<span>{h(stamp)} s</span><span>[{row["start"]}, {row["end"]})</span>'
                 f'<span>{h(delta)} ms</span></div>')
    css = """.interval{display:grid;grid-template-columns:.8fr 1.2fr 1.6fr 1.25fr;
    gap:.4em;padding:10px 2px;border-bottom:1px solid var(--line);font:clamp(.72rem,2vw,1rem)/1.5 var(--mono)}
    .interval span:last-child{text-align:right}.interval.labels{font-family:inherit;font-weight:600}"""
    pg(out, "Rhythm import", "节奏导入", language, body, css=css)
    return target
