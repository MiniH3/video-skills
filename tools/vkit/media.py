"""Local-only media inspection, frame indexing and unambiguous time conversions."""
from __future__ import annotations

from bisect import bisect_right
from fractions import Fraction
from pathlib import Path

from .core import (Problem, command, ensure, file_id, fraction_string, loads, local_file,
                   ratio, seal, seconds, whole, write_doc)

DEMUXERS = ("mov,mp4,m4a,3gp,3g2,mj2,matroska,webm,avi,png_pipe,jpeg_pipe,"
            "webp_pipe,gif,apng,wav,aiff,flac,mp3,aac,ogg,mpegts,mpeg")
PICTURE_INPUTS = {"png_pipe", "jpeg_pipe", "webp_pipe"}
PROBE_FIELDS = (
    "format=format_name,start_time,duration:"
    "stream=index,codec_type,codec_name,width,height,pix_fmt,sample_aspect_ratio,"
    "r_frame_rate,avg_frame_rate,time_base,start_pts,duration_ts,nb_frames,channels,"
    "channel_layout,sample_rate,color_range,color_space,color_transfer,color_primaries,"
    "field_order:"
    "stream_disposition=attached_pic:stream_side_data=rotation,displaymatrix,side_data_type"
)


def source_options(path):
    p = local_file(path)
    ensure(p.stat().st_size > 0, "This media file is empty")
    opts = ["-protocol_whitelist", "file", "-format_whitelist", DEMUXERS, "-threads", "2"]
    # Prevent implicit numbered-image sequences and playlist readers.
    with p.open("rb") as fp:
        header = fp.read(16)
    if header.startswith(b"\x89PNG\r\n\x1a\n"):
        opts += ["-f", "png_pipe"]
    elif header.startswith(b"\xff\xd8\xff"):
        opts += ["-f", "jpeg_pipe"]
    elif header.startswith(b"RIFF") and header[8:12] == b"WEBP":
        opts += ["-f", "webp_pipe"]
    return opts + ["-i", p]


def probe(path, show, select=()):
    return loads(command(["ffprobe", "-v", "error", *select, "-show_entries", show,
                          "-of", "json", *source_options(path)]))


def ffmpeg(inputs, options, *, binary=False):
    args = ["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-xerror", "-n",
            "-filter_threads", "2", "-filter_complex_threads", "2"]
    for path in inputs:
        args.extend(source_options(path))
    return command(args + list(options), binary=binary)


def _maybe_ratio(value):
    try:
        return ratio(value)
    except (ValueError, TypeError, ZeroDivisionError):
        return None


def _start(stream):
    if "start_pts" in stream and stream.get("time_base"):
        return fraction_string(int(stream["start_pts"]) * ratio(stream["time_base"]))
    return None


def _audio_info(stream):
    rec = {"stream": stream["index"], "codec": stream["codec_name"],
           "channels": stream.get("channels"), "layout": stream.get("channel_layout"),
           "sample_rate": int(stream.get("sample_rate", 0)), "start": _start(stream)}
    if "duration_ts" in stream and "time_base" in stream:
        rec["duration"] = fraction_string(int(stream["duration_ts"]) * ratio(stream["time_base"]))
    return rec


def _frame_clock(stream, frames):
    """Identify true CFR despite the millisecond rounding in common Matroska files."""
    timebase = ratio(stream.get("time_base"), "stream time base")
    raw = [f.get("best_effort_timestamp") for f in frames]
    ensure(raw and all(type(t) is int for t in raw),
           "No full presentation timestamp sequence. Remux a copy before using frame ranges")
    ticks = [t - raw[0] for t in raw]
    ensure(all(x < y for x, y in zip(ticks, ticks[1:])), "Frame timestamps are not increasing")
    n = len(ticks)
    declared = [x for x in (_maybe_ratio(stream.get("avg_frame_rate")),
                            _maybe_ratio(stream.get("r_frame_rate"))) if x]
    duration_ticks = frames[-1].get("duration", frames[-1].get("pkt_duration"))
    if not duration_ticks and stream.get("duration_ts") and stream["duration_ts"] > ticks[-1]:
        duration_ticks = stream["duration_ts"] - ticks[-1]
    fps = None
    for candidate in declared:
        period = 1 / (candidate * timebase)
        if period < 1:
            continue
        # A tolerance below one tick keeps rounded timestamps while rejecting a true one-frame gap.
        if all(abs(t * period.denominator - i * period.numerator) < period.denominator
               for i, t in enumerate(ticks)):
            if duration_ticks and abs(duration_ticks - period) >= 1:
                continue
            fps = candidate
            break
    out = {"time_base": fraction_string(timebase), "count": n, "first_pts": raw[0],
           "start": fraction_string(raw[0] * timebase), "pts": ticks}
    if fps is not None:
        out.update(cadence="cfr", fps=fraction_string(fps),
                   duration=fraction_string(n / fps), duration_basis="frame_rate")
    else:
        if duration_ticks and duration_ticks > 0:
            end = (ticks[-1] + duration_ticks) * timebase
            basis = "last_packet"
        elif n > 1:
            end = (ticks[-1] * 2 - ticks[-2]) * timebase
            basis = "last_interval_estimate"
        else:
            raise Problem("No usable frame timing")
        out.update(cadence="vfr", fps=None, duration=fraction_string(end), duration_basis=basis)
    return out


def display_angle(stream, frames):
    """Accept a single axis-aligned rotation. A vertical mirror can report zero degrees."""
    # Rotation alone cannot identify mirrors. Read the 16.16 axes and 2.30 last
    # column. A translation accompanying a camera rotation is allowed for viewing.
    unit = 1 << 16
    directions = {0: (unit, 0, 0, unit), 90: (0, -unit, unit, 0),
                  180: (-unit, 0, 0, -unit), 270: (0, unit, -unit, 0)}
    why = "Unverified, mirrored or changing display transform. Make and check an upright copy"
    angle = None
    for j, entry in enumerate([stream, *frames]):
        for side in entry.get("side_data_list", []):
            if (side.get("side_data_type") != "Display Matrix" and
                    not set(side).intersection(("rotation", "displaymatrix"))):
                continue
            reported = side.get("rotation")
            matrix = side.get("displaymatrix")
            ensure(type(reported) in (int, float) and reported % 360 in directions and
                   isinstance(matrix, str), why)
            value = int(reported % 360)
            try:
                rows = [[int(x) for x in line.split(":", 1)[1].split()]
                        for line in matrix.splitlines() if line.strip()]
            except (IndexError, ValueError) as exc:
                raise Problem(why) from exc
            ensure(len(rows) == 3 and all(len(r) == 3 for r in rows), why)
            (a, b, u), (c, d, v), (x, y, w) = rows
            ensure((a, b, c, d) == directions[value] and (u, v, w) == (0, 0, 1 << 30), why)
            ensure(value or (x == y == 0), why)
            if angle is None:
                ensure(j <= 1 or value == 0, why)
                angle = value
            else:
                ensure(angle == value, why)
    return angle or 0


def inspect_media(path):
    p = local_file(path)
    identity = file_id(p)
    info = probe(p, PROBE_FIELDS)
    streams = info.get("streams", [])
    videos = [v for v in streams if v.get("codec_type") == "video" and
              not v.get("disposition", {}).get("attached_pic")]
    tracks = [_audio_info(v) for v in streams if v.get("codec_type") == "audio"]
    extra = [v["codec_type"] for v in streams if v.get("codec_type") not in ("audio", "video")]
    covers = sum(bool(v.get("disposition", {}).get("attached_pic")) for v in streams)
    ensure(videos or tracks, "No video, image or audio track was found")
    kind = "audio"
    container = info["format"]["format_name"]
    record = {"schema": "vs/media-1", "asset": identity, "bytes": p.stat().st_size,
              "container": container, "video_streams": len(videos), "audio": tracks,
              "other_tracks": extra, "cover_art": covers, "warnings": []}
    warnings = record["warnings"]
    if not videos:
        d = _maybe_ratio(info.get("format", {}).get("duration"))
        record["duration"] = fraction_string(d) if d else None
    else:
        stream = videos[0]
        idx = stream["index"]
        ensure(stream.get("width", 0) > 0 and stream.get("height", 0) > 0, "Missing picture size")
        entries = ("frame=best_effort_timestamp,duration,pkt_duration,width,height,pix_fmt:"
                   "frame_side_data=rotation,displaymatrix,side_data_type")
        frames = probe(p, entries, ("-select_streams", str(idx), "-show_frames")).get("frames", [])
        ensure(frames, "No decodable frames")
        if len(videos) > 1:
            warnings.append("Only the first non-cover video stream is indexed")
        if any(f.get("width") != stream["width"] or f.get("height") != stream["height"] or
               f.get("pix_fmt") != stream.get("pix_fmt") for f in frames):
            raise Problem("Picture format changes within this clip. Split it before inspection")
        angle = display_angle(stream, frames)
        width, height = stream["width"], stream["height"]
        if angle in (90, 270):
            width, height = height, width
        color = {k: stream.get(k) for k in ("color_range", "color_space", "color_transfer", "color_primaries")}
        record.update(video_stream=idx, codec=stream["codec_name"], width=width, height=height,
                      rotation=angle, pixel_format=stream.get("pix_fmt"), color=color,
                      field_order=stream.get("field_order"), sar=stream.get("sample_aspect_ratio"))
        if container in PICTURE_INPUTS and len(frames) == 1:
            kind = "image"
            record.update(count=1, start="0/1", duration=None, fps=None, cadence="still")
        else:
            kind = "video"
            record.update(_frame_clock(stream, frames))
            if record["cadence"] == "vfr":
                warnings.append("Variable timing. Keep original presentation times for review")
            if record["duration_basis"] == "last_interval_estimate":
                warnings.append("Last frame duration is estimated")
            if record["start"] != "0/1":
                warnings.append("Times are relative to the first displayed frame")
        if angle:
            warnings.append("Display rotation is applied when extracting pictures")
    if len(tracks) > 1 or covers or extra:
        warnings.append("Additional streams require a separate delivery decision")
    ensure(file_id(p) == identity, "Input changed while being inspected")
    record["kind"] = kind
    return seal(record)


def summary(m):
    # A short display record has no digest of its own.
    r = {k: v for k, v in m.items() if k not in ("pts", "digest")}
    if m.get("duration"):
        r["seconds"] = seconds(ratio(m["duration"]))
    return r


def frame_time(media, frame):
    whole(frame, "frame")
    ensure(media.get("kind") == "video" and frame <= media["count"], "Frame is outside the timeline")
    if frame == media["count"]:
        return ratio(media["duration"])
    if media["cadence"] == "cfr":
        return frame / ratio(media["fps"])
    return media["pts"][frame] * ratio(media["time_base"])


def frame_at(media, time):
    t = ratio(time, "timestamp", positive=False)
    ensure(media.get("kind") == "video" and 0 <= t < ratio(media["duration"]),
           "Timestamp must lie in [0, duration)")
    if media["cadence"] == "cfr":
        return int(t * ratio(media["fps"]))
    return bisect_right(media["pts"], t / ratio(media["time_base"])) - 1


def exact_range(media, start, end):
    whole(start, "start")
    whole(end, "end", 1)
    ensure(media.get("kind") == "video" and start < end <= media["count"],
           "Expected a non-empty, in-bounds [start, end) frame range")
    return start, end


def frame_entry(media, i):
    t = frame_time(media, i) if media["kind"] == "video" else Fraction(0)
    entry = {"frame": i, "time": fraction_string(t), "seconds": seconds(t)}
    if "pts" in media:
        entry["source_pts"] = media["first_pts"] + media["pts"][i]
        entry["time_base"] = media["time_base"]
    return entry


def extract_frames(path, media, indices, out, *, width=None):
    """Exact display frames in source order. No guessed scene descriptions."""
    ensure(media["kind"] in ("image", "video"), "This file has no picture")
    ensure(file_id(path) == media["asset"], "Media changed. Inspect it again")
    order = sorted(set(whole(i, "frame") for i in indices))
    ensure(order and order[-1] < media["count"], "Choose at least one in-bounds frame")
    ensure(media["rotation"] in (0, 90, 180, 270), "Rotate this input to a right angle first")
    out = Path(out)
    out.mkdir(parents=True, exist_ok=False)
    if width is not None:
        whole(width, "width", 8)
    # image2 parses percent escapes in the whole pathname, including parent folders.
    pattern = Path(str(out.resolve()).replace("%", "%%")) / "take-%05d.png"
    result = []
    for j in range(0, len(order), 400):
        group = order[j:j + 400]
        expr = "+".join("eq(n\\,%d)" % n for n in group)
        filters = f"select={expr}"
        if width is not None and width < media["width"]:
            filters += f",scale={width}:-2:flags=lanczos"
        ffmpeg([path], ["-map", f"0:{media['video_stream']}", "-vf", filters,
                       "-fps_mode", "passthrough", "-frames:v", str(len(group)), "-threads", "2",
                       "-start_number", "0", pattern])
        for position, index in enumerate(group):
            new = out / f"frame-{index:07d}.png"
            stage = out / f"take-{position:05d}.png"
            ensure(stage.is_file() and stage.stat().st_size, "Could not extract all requested frames")
            stage.rename(new)
            result.append({**frame_entry(media, index), "path": new.name, "asset": file_id(new)})
    ensure(file_id(path) == media["asset"], "Source changed during extraction")
    report = seal({"schema": "vs/frames-1", "source": media["asset"], "items": result,
                   "requested_max_width": width})
    write_doc(out / "frames.json", report)
    return report
