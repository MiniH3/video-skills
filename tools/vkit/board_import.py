"""Project an authorized v1 shot list onto an existing scene, never onto source media.

This reads a small field subset of script-to-shootable-storyboard. Validate the
full file upstream. There is no job submission, asset import or event compiler.
"""
from decimal import Decimal
from fractions import Fraction
import json
import re

from .core import (_bad_number, _pairs, bytes_id, digest, ensure, fraction_string, local_file,
                   ratio, seal, whole)
from .shots import CAN_EDIT


# Only a direct spatial interpretation. A POV or a group angle alone gives no scale.
SCALE = {"extreme_wide": "wide", "wide": "wide", "full": "wide",
         "medium_wide": "medium", "medium": "medium",
         "medium_close": "close", "close_up": "close",
         "extreme_close_up": "detail", "insert": "detail"}
MOVES = {"locked", "handheld_static", "pan", "tilt", "dolly_in", "dolly_out",
         "truck_left", "truck_right", "pedestal_up", "pedestal_down", "arc",
         "crane", "zoom_in", "zoom_out", "follow", "compound"}


def _key(x):
    ensure(isinstance(x, str) and 3 <= len(x) <= 128 and
           re.fullmatch(r"[A-Za-z][A-Za-z0-9]*(?:[-_.:][A-Za-z0-9]+)*", x),
           "Check the shot list identifiers")
    return x


def _num(x, limit=86400):
    ensure(type(x) in (Decimal, int), "Use JSON numbers for time and screen coordinates")
    if isinstance(x, Decimal):
        ensure(x.is_finite() and -12 <= x.as_tuple().exponent <= 6, "Unsupported numeric precision")
    ensure(0 <= x <= limit, "Check the range of times or coordinates in the shot list")
    return Fraction(x)


def _focus(composition, subject, origin):
    ensure(isinstance(composition, dict) and isinstance(composition["subject_ids"], list)
           and subject in composition["subject_ids"], "The primary subject must be framed at both ends")
    regions = composition["screen_regions"]
    ensure(isinstance(regions, list), "Supply composition anchors")
    hits = [r["anchor"] for r in regions if r["subject_id"] == subject]
    ensure(len(hits) == 1, "Provide one unambiguous anchor for the primary subject")
    x, y = (_num(hits[0][k], 1) for k in ("x", "y"))
    if origin == "bottom-left":
        y = 1 - y
    return [int(v * 100 + Fraction(1, 2)) for v in (x, y)]


def read_shot_list(file, rights, origin, basis, info, beats):
    """Keep existing beat text and IDs. Project one scene with exact edit boundaries."""
    ensure(rights in CAN_EDIT, "Set --list-rights to confirm permission to use this layout")
    ensure(origin in ("top-left", "bottom-left"), "Confirm --anchor-origin for the input drawing")
    path = local_file(file)
    ensure(path.stat().st_size <= 16 * 1024 * 1024, "Provide one small shot list")
    raw = path.read_bytes()
    doc = json.loads(raw.decode("utf-8-sig"), object_pairs_hook=_pairs, parse_float=Decimal,
                     parse_constant=_bad_number)
    ensure(isinstance(doc, dict) and doc.get("schema_version") == "1.0.0" and
           "shot_list_id" in doc and "job_id" in doc and "field_provenance" in doc,
           "Export a standalone shot list 1.0.0 and validate it upstream")
    _key(doc["shot_list_id"])
    _key(doc["job_id"])
    ensure(isinstance(doc.get("scene_ids"), list) and len(doc["scene_ids"]) == 1,
           "Work with one scene at a time")
    scene = _key(doc["scene_ids"][0])
    rows = doc.get("shots")
    ensure(isinstance(rows, list) and 1 <= len(rows) <= 500,
           "Supply between 1 and 500 panels for one scene")
    fps = ratio(info["fps"])
    slots, audit, seen = [], [], set()
    index = frame = 0
    for i, shot in enumerate(rows, 1):
        ensure(whole(shot["sequence"], "shot sequence", 1) == i, "Keep shots in sequence starting at 1")
        key = _key(shot["shot_id"])
        ensure(key not in seen, "Repeated shot ID")
        seen.add(key)
        ensure(shot["scene_id"] == scene and index < len(beats), "A shot is outside the timed scene")
        beat = beats[index]
        ensure(shot["beat_ids"] == [beat["id"]],
               "Each shot must match one existing beat ID in order. Split spanning shots upstream")
        plan = shot["timing"]
        clock = plan["timebase_rate"]
        ensure(clock["drop_frame"] is False and _num(clock["frames_per_second"], 240) == fps,
               "Use matching non-drop-frame clocks. No implicit retiming")
        edit, full, before, after = (_num(shot[name]) for name in (
            "edit_duration_seconds", "capture_or_generation_duration_seconds",
            "head_handle_seconds", "tail_handle_seconds"))
        ensure(edit > 0 and (edit * fps).denominator == 1,
               "An edit must occupy a positive whole number of frames")
        ensure(full >= before + edit + after, "The planned take does not cover the edit and both handles")
        ensure(plan["calculation_status"] == "computed"
               and 0 < _num(plan["critical_path_duration_seconds"]) <= edit,
               "Resolve event timing before importing this shot")
        n = int(edit * fps)
        ensure(frame + n <= beat["end"], "A shot exceeds the available beat duration")
        size = shot["dominant_shot_size"]
        move = shot["camera_motion"]["motion_type"]
        ensure(size in SCALE and move in MOVES, "Select an explicit shot size and camera motion upstream")
        subject = _key(shot["primary_subject_id"])
        code = f"P{i:02d}"
        slots.append({"id": code, "beat": beat["id"], "frames": n, "framing": SCALE[size],
                      "move": move, "shape": "object", "action": beat["on_screen"],
                      "focus": _focus(shot["start_composition"], subject, origin),
                      "to": _focus(shot["end_composition"], subject, origin)})
        # Record the original ordinal and lengths, never stage notes, asset paths or setup names.
        audit.append({"sequence": i, "panel": code, "edit_frames": n, "scale": size,
                      "take_seconds": fraction_string(full), "head_seconds": fraction_string(before),
                      "tail_seconds": fraction_string(after)})
        frame += n
        if frame == beat["end"]:
            index += 1
    ensure(index == len(beats), "Some beat frames are missing from the shot list")
    form = {"schema": "vs/coverage-1", "basis": basis, "shots": slots}
    record = seal({"schema": "vs/shot-import-1", "profile": "script-to-shootable-storyboard/1.0.0",
                   "scene": basis, "source": bytes_id(raw), "rights": rights, "origin": origin,
                   "fps": info["fps"], "items": audit, "coverage": digest(form),
                   "full_schema_checked": False, "original_media_checked": False,
                   "status": "proposal"})
    return form, record
