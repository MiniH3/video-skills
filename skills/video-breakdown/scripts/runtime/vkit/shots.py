"""Editable shot sheets with stable identities for unchanged source intervals."""
from __future__ import annotations

import csv
from io import StringIO
import re

from .core import (digest, ensure, fields, fraction_string, ratio, seal, seconds,
                   sentence, verify, whole, write_doc, write_text)
from .cuts import canonical_cuts, detect
from .media import exact_range, extract_frames, frame_time, inspect_media, summary

RIGHTS = ("unknown", "reference-only", "owned", "licensed-for-edit")
CAN_EDIT = {"owned", "licensed-for-edit"}
NOTES = ("observed", "inferred", "sound", "framing", "role")
NO_NOTES = {key: "" for key in NOTES}


def rights_value(value):
    ensure(value in RIGHTS, "Choose unknown, reference-only, owned or licensed-for-edit")
    return value


def asset_id(token):
    ensure(isinstance(token, str) and re.fullmatch(r"sha256:[a-f0-9]{64}", token),
           "Expected a SHA-256 media identity")
    return token


def shot_id(asset, start, end):
    return "s-" + digest([asset_id(asset), start, end])[7:23]


def samples(start, end):
    return sorted({start, (start + end - 1) // 2, end - 1})


def clean_notes(row):
    return {k: sentence(row.get(k, ""), k, 1200, blank=True) for k in NOTES}


def check_table(data, media=None):
    verify(data, "vs/shots-1")
    fields(data,("schema","digest","source","rights","confirmed_cuts","language","description",
                 "revision","previous","changes","shots"),label="shot sheet")
    src = data["source"]
    ensure(src["kind"] == "video", "Expected a video shot sheet")
    asset_id(src["asset"])
    n = whole(src["count"], "source frame count", 1)
    rights_value(data["rights"])
    ensure(type(data["confirmed_cuts"]) is bool, "Confirm cut review with a boolean")
    ensure(data["language"] in ("en", "zh"), "Choose en or zh")
    rev = whole(data["revision"], "revision", 1)
    ensure((rev == 1) == (data["previous"] is None), "Check the sheet revision and previous digest")
    if rev > 1:
        asset_id(data["previous"])
    ensure(sentence(data["description"],"description",900,blank=True) == data["description"],
           "Unexpected description")
    if media is not None:
        ensure(summary(media) == src, "This shot sheet describes different media")
    rows = data["shots"]
    ensure(isinstance(rows, list) and rows, "At least one shot is required")
    start, t = 0, 0
    for number, row in enumerate(rows, 1):
        fields(row,("number","id","start","end","time_in","time_out","frames",*NOTES),label="shot")
        a, b = row["start"], row["end"]
        exact_range(src, a, b)
        ensure(whole(row["number"],"number",1) == number and a == start, "No gaps or overlaps are allowed")
        ensure(shot_id(src["asset"], a, b) == row["id"], "Shot identity does not match its range")
        left = ratio(row["time_in"], positive=False)
        right = ratio(row["time_out"])
        ensure(left == t and right > left, "Check time continuity")
        if src["cadence"] == "cfr":
            fps = ratio(src["fps"])
            ensure((a / fps, b / fps) == (left, right), "Frame and time ranges disagree")
        if media is not None:
            ensure((frame_time(media, a), frame_time(media, b)) == (left, right),
                   "Frame positions do not match the source")
        ensure(row["frames"] == samples(a, b) and all(type(i) is int for i in row["frames"]),
               "Unexpected evidence frames")
        ensure(all(row[k] == v for k, v in clean_notes(row).items()), "Unexpected annotation text")
        start, t = b, right
    ensure(start == n and t == ratio(src["duration"]), "The last frame is missing")
    keys = {r["id"] for r in rows}
    changes = data["changes"]
    lists = ("retained","added","retired","changed_notes","retired_with_notes")
    fields(changes, (*lists,"overlaps"), label="revision changes")
    def checked_ids(values):
        ensure(isinstance(values,list) and all(isinstance(v,str) and re.fullmatch("s-[a-f0-9]{16}",v)
               for v in values) and len(set(values)) == len(values), "Invalid revision IDs")
        return set(values)
    retained,added,removed,notes,retired_notes = (checked_ids(changes[k]) for k in lists)
    links = changes["overlaps"]
    ensure(not (added & retained) and keys == added | retained and not (removed & keys)
           and notes <= retained and retired_notes <= removed and (rev != 1 or not (retained or removed))
           and isinstance(links,dict) and set(links)==removed
           and all(v and checked_ids(v) <= added for v in links.values()),
           "Revision changes do not match the shot list")
    return data


def edit_template(table):
    return {"schema": "vs/edits-1", "source": table["source"]["asset"], "basis": table["digest"],
            "cuts": [r["start"] for r in table["shots"][1:]], "confirm_cuts": False,
            "notes": [{"id": r["id"], **clean_notes(r)} for r in table["shots"]]}


def validate_edits(edits, previous):
    ensure(previous is not None, "Provide the previous shot sheet with this edit file")
    fields(edits, ("schema", "source", "basis", "cuts", "confirm_cuts", "notes"), label="edits")
    ensure(edits["schema"] == "vs/edits-1" and edits["basis"] == previous["digest"]
           and edits["source"] == previous["source"]["asset"],
           "These edits refer to an older sheet or another video")
    ensure(type(edits["confirm_cuts"]) is bool and isinstance(edits["notes"], list),
           "Confirm cuts with true or false and provide a list of notes")
    old_ids = {r["id"]:r for r in previous["shots"]}
    notes = {}
    for row in edits["notes"]:
        fields(row, ("id",), NOTES, "annotation")
        ensure(row["id"] in old_ids and row["id"] not in notes,
               "Use each original shot ID at most once")
        notes[row["id"]] = clean_notes({**old_ids[row["id"]], **row})
    return notes


def sheet(media, cuts, *, rights="unknown", language="en", confirmed=False, previous=None,
          notes=None, description=""):
    ensure(media.get("kind") == "video", "A video is required")
    ensure(type(confirmed) is bool, "An explicit review flag is required")
    bounds = [0] + canonical_cuts(cuts, media["count"]) + [media["count"]]
    prior = {}
    if previous is not None:
        check_table(previous, media)
        prior = {r["id"]: r for r in previous["shots"]}
    notes = notes or {}
    records = []
    for number, (start, end) in enumerate(zip(bounds, bounds[1:]), 1):
        key = shot_id(media["asset"], start, end)
        row = dict(number=number, id=key, start=start, end=end,
                   time_in=fraction_string(frame_time(media, start)),
                   time_out=fraction_string(frame_time(media, end)), frames=samples(start, end))
        row.update(clean_notes(notes.get(key, prior.get(key, {}))))
        records.append(row)
    now = {r["id"] for r in records}
    removed = sorted(set(prior) - now)
    changed = [r["id"] for r in records if r["id"] in prior and
               clean_notes(r) != clean_notes(prior[r["id"]])]
    links = {k: [r["id"] for r in records if
                 r["start"] < prior[k]["end"] and prior[k]["start"] < r["end"]] for k in removed}
    diff = {"retained": sorted(set(prior) & now), "added": sorted(now - set(prior)),
            "retired": removed, "changed_notes": changed, "overlaps": links,
            "retired_with_notes": [k for k in removed if
                                   any(prior[k][t] or notes.get(k, {}).get(t) for t in NOTES)]}
    result = seal({"schema": "vs/shots-1", "source": summary(media), "rights": rights_value(rights),
                   "confirmed_cuts": confirmed, "language": language,
                   "description": sentence(description, "description", 900, blank=True),
                   "revision": 1 if previous is None else previous["revision"] + 1,
                   "previous": previous["digest"] if previous else None,
                   "changes": diff, "shots": records})
    return check_table(result, media)


def csv_safe(x):
    # Treat annotation strings as text even in spreadsheet readers with formula support.
    if isinstance(x, str) and re.match(r"^\s*[=+@\-\t\r\n＝＋＠－]", x):
        return "'" + x
    return x


def table_csv(rows, columns):
    result = StringIO(newline="")
    w = csv.writer(result, lineterminator="\r\n", quoting=csv.QUOTE_ALL)
    w.writerow(columns)
    for row in rows:
        w.writerow([csv_safe(row[k]) for k in columns])
    return "\ufeff" + result.getvalue()


def export_rows(data):
    items = []
    for r in data["shots"]:
        items.append({**r, "seconds": seconds(ratio(r["time_out"]) -
                                             ratio(r["time_in"], positive=False))})
    return table_csv(items, ["number", "id", "start", "end", "time_in", "time_out", "seconds", *NOTES])


def breakdown(path, out, *, method="review", manual=None, minimum=None, previous=None,
              edits=None, confirmed=False, rights=None, language=None, description=None,
              otio=False, timeline=None):
    from .exchange import import_timeline, export_videomd, export_otio
    from .review import breakdown_page
    media = inspect_media(path)
    ensure(media["kind"] == "video", "Choose a video file to break down")
    if previous is not None:
        check_table(previous, media)
    prior = previous or {}
    rights = prior.get("rights", "unknown") if rights is None else rights
    language = prior.get("language", "en") if language is None else language
    if description is None:
        description = prior.get("description", "")
    notes = {}
    ensure(sum(x is not None for x in (manual, edits, timeline)) <= 1,
           "Choose one source of cuts per run")
    if edits is not None:
        notes = validate_edits(edits, previous)
        manual = edits["cuts"]
        confirmed = confirmed or edits["confirm_cuts"]
    imported = None
    if timeline is not None:
        imported = import_timeline(timeline, media)
        manual = imported["cuts"]
    ensure(not confirmed or manual is not None,
           "Review the draft first. Confirm the exact positions with --edits, --cuts or --timeline")
    if manual is not None:
        ensure(method in ("manual", "review"), "Run the detector separately from supplied cuts or corrections")
        method = "manual"
    proposals = detect(path, media, method, manual=manual, minimum=minimum)
    result = sheet(media, proposals["cuts"], rights=rights, language=language,
                   confirmed=confirmed, previous=previous, notes=notes, description=description)
    gathered = {i for r in result["shots"] for i in r["frames"]}
    for c in proposals["candidates"]:
        gathered.update((c["frame"] - 1, c["frame"]))
    for item in proposals.get("transitions", []):
        gathered.update(samples(item["start"], item["end"]))
    extract_frames(path, media, sorted(gathered), out / "frames", width=384)
    write_doc(out / "source.json", media)
    write_doc(out / "shots.json", result)
    proposals["import"] = imported
    write_doc(out / "proposals.json", proposals)
    write_doc(out / "edits.json", edit_template(result))
    write_text(out / "shots.csv", export_rows(result))
    export_videomd(result, out / "videomd")
    if otio:
        export_otio(result, out / "cuts.otio")
    breakdown_page(out, result, media, proposals)
    return result
