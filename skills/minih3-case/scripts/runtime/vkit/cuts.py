"""Read scene boundary suggestions. A person still decides which changes are cuts."""
from __future__ import annotations

from pathlib import Path
from statistics import median
import re

from .core import Problem, ensure, file_id, whole
from .media import ffmpeg


def scdet(path, media):
    result = ffmpeg([path], ["-map", f"0:{media['video_stream']}",
                             "-vf", "scdet=threshold=10,metadata=mode=print:file=-",
                             "-an", "-f", "null", "-"])
    scores = {}
    positions = []
    number = None
    for line in result.splitlines():
        match = re.match(r"frame:(\d+)\s+", line)
        if match:
            number = int(match.group(1))
        elif line.startswith("lavfi.scd.score="):
            scores[number] = line.split("=", 1)[1]
        elif line.startswith("lavfi.scd.time=") and number:
            positions.append(number)
    ensure(sorted(scores) == list(range(media["count"])), "Detector and decoder disagree on frame count")
    return positions, [{"frame": i, "scdet": scores[i]} for i in positions]


def pyscene(path, media, method, minimum):
    try:
        import scenedetect
        from scenedetect.detectors import AdaptiveDetector, ContentDetector
    except ImportError as exc:
        raise Problem("Install PySceneDetect separately or choose the built-in ffmpeg method") from exc
    ensure(media["cadence"] == "cfr" and media["video_streams"] == 1 and not media["cover_art"]
           and media["rotation"] == 0 and media["start"] == "0/1",
           "For this input use ffmpeg or mark frames manually")
    if minimum is None:
        minimum = 15
    whole(minimum, "minimum scene length", 1)
    detector = (AdaptiveDetector if method == "adaptive" else ContentDetector)(min_scene_len=minimum)
    try:
        scenes = scenedetect.detect(str(Path(path).resolve()), detector, start_in_scene=True)
        ensure(scenes and scenes[-1][1].frame_num == media["count"],
               "PySceneDetect and ffprobe disagree on frame count. Review manually")
        frames = [start.frame_num for start, _ in scenes if start.frame_num]
    except Problem:
        raise
    except Exception as exc:
        raise Problem("PySceneDetect could not read this file. Use ffmpeg or manual cuts") from exc
    return frames, [{"frame": i, "library": scenedetect.__version__, "min_frames": minimum}
                    for i in frames]


def canonical_cuts(cuts, count):
    ensure(isinstance(cuts, list), "Provide an ordered list of cut frames")
    ensure(all(whole(i, "cut", 1) < count for i in cuts),
           "Cuts are interior positions. Do not include frame 0 or the end")
    ensure(cuts == sorted(set(cuts)), "Cut frames must be strictly increasing, without duplicates")
    return cuts


def detect(path, media, method, *, manual=None, minimum=None):
    ensure(media.get("kind") == "video", "Cut detection needs a video")
    ensure(file_id(path) == media["asset"], "The file no longer matches the inspection")
    if method == "manual":
        ensure(minimum is None, "Specify cut locations for the manual method")
        result = canonical_cuts(manual, media["count"])
        details = [{"frame": i, "source": "operator"} for i in result]
    else:
        ensure(manual is None, "Use the manual method for explicit cuts")
        if method == "review":
            ensure(minimum is None, "Use a manual cut list to change the review suggestions")
            return review_edges(path, media)
        if method == "cross-check":
            return cross_check(path, media, minimum)
        elif method == "ffmpeg":
            ensure(minimum is None, "FFmpeg keeps all candidates above its threshold")
            result, details = scdet(path, media)
        elif method in ("content", "adaptive"):
            result, details = pyscene(path, media, method, minimum)
        else:
            raise Problem("Choose review, cross-check, ffmpeg, adaptive, content or manual")
    canonical_cuts(result, media["count"])
    return {"method": method, "cuts": result, "candidates": details}


def review_edges(path, media):
    """Keep FFmpeg's raw proposals, flag flash returns and expose chroma-only jumps.

    This conservative local heuristic compares tiny RGB arrays. It is deliberately
    inspectable. A rapid pan and a montage can look alike. Nothing is approved here.
    """
    raw, details = scdet(path, media)
    ffscore = {row["frame"]: row["scdet"] for row in details}
    n = media["count"]
    raw_rgb = ffmpeg([path], ["-map", f"0:{media['video_stream']}",
                              "-vf", "scale=16:16:flags=area,format=rgb24", "-an",
                              "-fps_mode", "passthrough", "-c:v", "rawvideo", "-threads", "1",
                              "-f", "rawvideo", "-"], binary=True)
    stride = 16 * 16 * 3
    ensure(len(raw_rgb) == stride * n, "Frame counts differ. Mark cuts manually")

    def thumb(i):
        return raw_rgb[i * stride:(i + 1) * stride]

    def delta(i, j):
        return sum(abs(x - y) for x, y in zip(thumb(i), thumb(j))) / (255 * stride)

    jumps = [0.] + [delta(i - 1, i) for i in range(1, n)]
    events = set(raw)
    events.update(i for i, jump in enumerate(jumps) if jump >= .115)
    positions = []
    candidates = []
    flags = {}
    for i in sorted(events):
        neighborhood = jumps[max(1, i - 3):i] + jumps[i + 1:i + 4]
        if len(neighborhood) >= 3 and jumps[i] < 2.4 * median(neighborhood):
            flags.setdefault(i, []).append("sustained_motion_or_fast_edit")
        for j in range(i + 1, min(n, i + 4)):
            if j not in events or delta(i - 1, j) >= .05:
                continue
            if any(sum(thumb(k)) < .88 * 255 * stride for k in range(i, j)):
                if j - i <= 2:
                    for t in (i, j):
                        flags.setdefault(t, []).append("brief_return")
            else:
                for t in (i, j):
                    flags.setdefault(t, []).append("possible_flash")
            break
    for i in sorted(events):
        reasons = sorted(set(flags.get(i, [])))
        proposed = not any(x in reasons for x in ("possible_flash", "sustained_motion_or_fast_edit"))
        entry = {"frame": i, "rgb_change": f"{jumps[i]:.4f}", "scdet": ffscore.get(i),
                 "in_draft": proposed, "review": reasons}
        if proposed:
            positions.append(i)
        candidates.append(entry)
    # Intervals are review hints only. A dissolve has no single ground-truth cut frame.
    ranges = []
    start = None
    for i in range(1, n + 1):
        if i < n and .011 <= jumps[i] <= .09 and i not in positions:
            if start is None:
                start = i
        elif start is not None:
            if i - start >= 5 and delta(start - 1, i - 1) >= .20:
                ranges.append({"start": start, "end": i, "review": "possible_gradual_transition"})
            start = None
    return {"method": "review", "cuts": canonical_cuts(positions, n),
            "candidates": candidates, "transitions": ranges}


def cross_check(path, media, minimum=None):
    """Let an editor resolve disagreements. The default draft stays intact."""
    minimum = 15 if minimum is None else whole(minimum, "minimum scene length", 1)
    draft = review_edges(path, media)
    proposals = {"review": set(draft["cuts"])}
    for name in ("adaptive", "content"):
        points, _ = pyscene(path, media, name, minimum)
        proposals[name] = set(canonical_cuts(points, media["count"]))
    import scenedetect
    entries = {entry["frame"]: entry for entry in draft["candidates"]}
    for frame in sorted(set().union(*proposals.values())):
        row = entries.setdefault(frame, {
            "frame": frame, "in_draft": False, "review": [], "scdet": None, "rgb_change": None})
        row["suggested_by"] = [k for k, group in proposals.items() if frame in group]
        if len(row["suggested_by"]) != len(proposals):
            row["review"].append("detectors_disagree")
    return {**draft, "method": "cross-check",
            "cross_check": {"library": "PySceneDetect", "version": scenedetect.__version__,
                            "min_frames": minimum, "draft": "review",
                            "cuts": {k: sorted(group) for k, group in proposals.items()}},
            "candidates": [entries[i] for i in sorted(entries)]}
