"""Role notes for a beat, for a shot, and for the line that actually overlaps it."""
import unicodedata

from .core import ensure, fields, sentence, write_text
from .review import dual, h
from .shots import table_csv

PARTS = {"visible": ("In view", "出镜"), "offscreen": ("Off screen", "画外"),
         "mentioned": ("Mentioned only", "仅提及")}


def names(values):
    ensure(isinstance(values, list), "List character names, even when the list is empty")
    members = []
    for value in values:
        key = sentence(value, "role", 80)
        ensure(not any(c in key for c in "\r\n"), "One role name per item")
        members.append(key)
    ensure(len(set(members)) == len(members), "Duplicate character")
    return members


def normalize_cast(raw, turns, dialogue):
    fields(raw, ("visible",), ("offscreen", "mentioned"), "cast")
    ensure(not dialogue, "Use named turns with a cast list, including any off-screen voices")
    result = {k: names(raw.get(k, [])) for k in PARTS}
    members = [unicodedata.normalize("NFC", item).casefold() for part in result.values() for item in part]
    ensure(len(set(members)) == len(members), "Place each character in one cast category per beat")
    speakers = set(result["visible"] + result["offscreen"])
    ensure(all(item["speaker"] in speakers for item in turns),
           "Each speaker must match a visible or off-screen character in this beat")
    return result


def cast_summary(beat):
    if "cast" not in beat:
        return ""
    parts = []
    for kind, label in PARTS.items():
        people = beat["cast"][kind]
        if people or kind == "visible":
            text = h(" · ".join(people)) if people else dual("No one in view", "空镜或物件")
            parts.append("<p class=meta><b>" + dual(*label) + "</b> · " + text + "</p>")
    return "".join(parts)


def write_cast(out, beats, speech):
    """A speaking role without supplied visibility has explicitly unknown screen presence."""
    by_beat = {}
    for line in speech:
        by_beat.setdefault(line["beat"], []).append(line)
    rows = []
    for beat in beats:
        lines = by_beat.get(beat["id"], [])
        cast = beat.get("cast")
        if cast is None:
            cast = {"unknown": list(dict.fromkeys(line["speaker"] for line in lines))}
        for group, members in cast.items():
            for name in members:
                spoken = [line for line in lines if line["speaker"] == name]
                rows.append({"beat": beat["id"], "role": name, "presence": group,
                             "lines": " ".join(line["id"] for line in spoken),
                             "speaking_frames": sum(line["end"] - line["start"] for line in spoken)})
    if rows:
        write_text(out / "cast.csv", table_csv(rows, ("beat", "role", "presence", "lines",
                                                        "speaking_frames")))
    return bool(rows)


def apply_visibility(beat, row, given):
    if "visible" in given:
        visible = names(given["visible"])
        ensure("cast" in beat and set(visible) <= set(beat["cast"]["visible"]),
               "Panel visibility must be a subset of the on-screen beat cast")
        row["visible"] = visible


def check_visibility(beats, panels):
    groups = {}
    for row in panels:
        groups.setdefault(row["beat"], []).append(row)
    for beat in beats:
        if "cast" not in beat:
            continue
        items = groups[beat["id"]]
        if all("visible" in p for p in items):
            seen = {name for row in items for name in row["visible"]}
            ensure(seen == set(beat["cast"]["visible"]),
                   "An on-screen role is missing from every panel in a beat")


def write_panels(out, panels, speech):
    by_id = {s["id"]: s for s in speech}
    schedule, times = [], []
    for panel in panels:
        ref = panel["reference"]
        schedule.append({"panel": panel["id"], "beat": panel["beat"],
                         "cast_status": "declared" if "visible" in panel else "unknown",
                         "visible": " / ".join(panel.get("visible", [])),
                         "lines": " ".join(panel["line_ids"]), "frames": panel["frames"],
                         "reference": "attached" if ref else "diagram-only",
                         "asset": ref["asset"] if ref else "", "use": ref["use"] if ref else ""})
        for key in panel["line_ids"]:
            line = by_id[key]
            start = max(line["start"], panel["start"])
            end = min(line["end"], panel["end"])
            ensure(end > start, "Line must overlap the selected panel")
            presence = "unknown"
            if "visible" in panel and line["speaker"]:
                presence = "visible" if line["speaker"] in panel["visible"] else "offscreen"
            times.append({"panel": panel["id"], "line": key, "speaker": line["speaker"],
                          "presence": presence, "start": start, "end": end,
                          "frames": end - start, "carry_in": start > line["start"],
                          "carry_out": end < line["end"], "timing": line["timing"]})
    totals = {k: 0 for k in by_id}
    for row in times:
        totals[row["line"]] += row["frames"]
    ensure(all(totals[k] == line["end"] - line["start"] for k, line in by_id.items()),
           "The shot plan changed a dialogue interval")
    write_text(out / "panel-list.csv", table_csv(schedule, tuple(schedule[0])))
    if times:
        write_text(out / "line-spans.csv", table_csv(times, tuple(times[0])))
