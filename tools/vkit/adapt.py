"""Turn reviewed source units and human/agent writing into an auditable timed scene."""
from __future__ import annotations

from fractions import Fraction
import re

from .core import (Problem, bytes_id, ensure, fields, fraction_string, ident, local_file, ratio,
                   read_doc, seal, seconds, sentence, verify, whole, write_doc, write_text)
from .plan import text_items
from .rehearsal import prepare as prepare_read
from .review import dual, h, heading, pg, pill
from .roles import cast_summary, normalize_cast, write_cast
from .shots import CAN_EDIT, check_table, rights_value, table_csv


def ratios(value):
    ensure(isinstance(value, str) and re.fullmatch(r"[1-9]\d{0,3}:[1-9]\d{0,3}", value),
           "Provide a positive aspect ratio, e.g. 9:16")
    a, b = map(int, value.split(":"))
    ensure(Fraction(1, 4) <= Fraction(a, b) <= 4, "The panel renderer supports ratios from 1:4 to 4:1")
    return a, b


def contains_wording(text, wording):
    """Literal phrase with ASCII token boundaries. Do not match a longer model number."""
    edge = r"[a-zA-Z0-9_]"
    left = "(?<!" + edge + ")" if re.match(edge, wording[0]) else ""
    right = "(?!" + edge + ")" if re.match(edge, wording[-1]) else ""
    return re.search(left + re.escape(wording) + right, text) is not None


def _source(path, rights):
    p = local_file(path)
    if p.suffix.lower() == ".json":
        doc = read_doc(p)
        ensure(isinstance(doc, dict), "Expected a shot sheet or remake record")
        if doc.get("schema") == "vs/shots-1":
            check_table(doc)
            ensure(doc["confirmed_cuts"], "Review cuts before adapting the sheet")
            units = {r["id"]: " ".join((r["observed"], r["sound"], r["role"])).strip()
                     for r in doc["shots"]}
        else:
            verify(doc, "vs/remake-1")
            ensure(isinstance(doc["shots"], list), "Expected remake slots")
            units = {ident(r["id"]): " ".join((sentence(r["change"], blank=True),
                                               sentence(r["role"], blank=True))).strip()
                     for r in doc["shots"]}
            ensure(len(units) == len(doc["shots"]), "A remake slot was repeated")
        ensure(rights in (None, doc["rights"]), "Use the rights declared by the source record")
        rights, identity = doc["rights"], doc["digest"]
    else:
        ensure(p.stat().st_size <= 4_000_000, "Work with one scene at a time")
        with p.open("rb") as stream:
            data = stream.read(4_000_001)
        ensure(len(data) <= 4_000_000, "Work with one scene at a time")
        try:
            raw = data.decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")
        except UnicodeDecodeError as e:
            raise Problem("Provide plain UTF-8 text or a supported JSON sheet") from e
        text = sentence(raw, "scene", 4_000_000)
        # Paragraph boundaries are editorial units. Never split a sentence by a guessed duration.
        lines = [a.strip() for a in re.split(r"\n[ \t]*\n+", text) if a.strip()]
        units = {f"T{i:03d}": line for i, line in enumerate(lines, 1)}
        identity = bytes_id(data)
    ensure(units, "No source units found")
    ensure(rights_value(rights or "unknown") in CAN_EDIT,
           "Adapt only a source you own or have permission to adapt")
    return identity, units, rights


def _state(d, name):
    ensure(isinstance(d, dict), f"{name} must be an object")
    result = {sentence(k, "state key", 60): sentence(v, "state detail", 180) for k, v in d.items()}
    ensure(len(result) == len(d), "Two entries share a state key after trimming whitespace")
    return result


def _turns(rows, count):
    """One non-overlapping lane per beat. Times are relative to its start, in frames."""
    ensure(isinstance(rows, list), "Supply an ordered list of speaking turns")
    end, items = 0, []
    for row in rows:
        fields(row, ("speaker", "text", "start", "end"), ("timing",), "speaking turn")
        speaker = sentence(row["speaker"], "speaker", 80)
        ensure("\n" not in speaker and "\r" not in speaker, "Put one speaker name on a line")
        text = sentence(row["text"], "spoken line", 1200)
        a, b = whole(row["start"], "turn start"), whole(row["end"], "turn end")
        ensure(end <= a < b <= count,
               "Speaking turns must fit the beat in order. Handle simultaneous voices separately")
        timing = row.get("timing", "draft")
        ensure(timing in ("draft", "measured"), "Declare draft or measured timing")
        items.append({"speaker": speaker, "text": text, "start": a, "end": b, "timing": timing})
        end = b
    return items


def lines(beat):
    """Lift the one-line shortcut or multiple turns to a single absolute timeline."""
    turns = beat.get("turns", [])
    if beat["dialogue"]:
        turns = [{"speaker": "", "text": beat["dialogue"], "start": 0,
                  "end": beat["voice_frames"] or beat["frames"],
                  "timing": "measured" if beat["voice_frames"] else "draft"}]
    return [{**t, "id": f'{beat["id"]}-{i:02d}', "beat": beat["id"],
             "start": beat["start"] + t["start"], "end": beat["start"] + t["end"]}
            for i, t in enumerate(turns, 1)]


def spoken_text(line):
    return (line["speaker"] + " · " if line["speaker"] else "") + line["text"]


def dialogue_csv(items):
    return table_csv(items, ("id", "beat", "speaker", "start", "end", "timing", "text"))


def project_fields(spec):
    rate = ratio(spec["fps"], "fps")
    ratios(spec["aspect"])
    frames = whole(spec["total_frames"], "total frames", 1)
    ensure(isinstance(spec["beats"], list) and spec["beats"], "Provide one or more timed beats")
    return {"title": sentence(spec["title"], "title", 180),
            "goal": sentence(spec["goal"], "new goal", 900),
            "audience": sentence(spec["audience"], "audience", 360),
            "fps": fraction_string(rate), "aspect": spec["aspect"], "total_frames": frames,
            "duration": fraction_string(frames / rate)}


def continuity(prev, curr):
    """List missing or changing detail fields across two beats or two individual panels."""
    link = {"from": prev["id"], "beat": curr["id"]}
    left, right = prev["exit"], curr["entry"]
    overlap = sorted(left.keys() & right.keys())
    if not overlap:
        return [{"type": "continuity_undocumented", **link}]
    warnings = []
    for k in overlap:
        if left[k] != right[k]:
            warnings.append({"type": "check_continuity", **link, "item": k,
                             "before": left[k], "after": right[k]})
    for k in sorted(left.keys() ^ right.keys()):
        warnings.append({"type": "partial_continuity", **link, "item": k,
                         "missing": "entry" if k in left else "exit"})
    return warnings


def normalize_beats(rows, project, *, traced):
    ticks = 0
    beats, warnings, ids = [], [], set()
    for row in rows:
        must = ["id", "frames", "location", "on_screen"]
        if traced:
            must += ["from", "reason"]
        fields(row, must, ("sound", "dialogue", "voice_frames", "turns", "entry", "exit", "assets", "cast"), "beat")
        key = ident(row["id"], "beat ID")
        ensure(key not in ids, "Duplicate beat ID")
        ids.add(key)
        count = whole(row["frames"], "beat frames", 1)
        dialogue = sentence(row.get("dialogue", ""), "dialogue", 1200, blank=True)
        voice = row.get("voice_frames")
        turns = _turns(row.get("turns", []), count)
        ensure(not turns or (not dialogue and voice is None), "Choose dialogue or timed turns in a beat")
        if voice is not None:
            ensure(dialogue and whole(voice, "measured voice frames", 1) <= count,
                   f"{key} has no room for the supplied voice timing")
        elif dialogue or any(t["timing"] == "draft" for t in turns):
            warnings.append({"type": "check_voice_length", "beat": key})
        r = {"id": key, "frames": count, "start": ticks, "end": ticks + count,
             "location": sentence(row["location"], "location", 240),
             "on_screen": sentence(row["on_screen"], "visible action", 1500),
             "dialogue": dialogue, "sound": sentence(row.get("sound", ""), "sound", 900, blank=True),
             "voice_frames": voice, "entry": _state(row.get("entry", {}), "entry"),
             "exit": _state(row.get("exit", {}), "exit"),
             "assets": text_items(row.get("assets", []), "assets")}
        if turns:
            r["turns"] = turns
        if "cast" in row:
            r["cast"] = normalize_cast(row["cast"], turns, dialogue)
        if traced:
            r["reason"] = sentence(row["reason"], "change or addition rationale", 800)
            ensure(isinstance(row["from"], list), "Reference the original IDs or use [] for new material")
            r["from"] = [ident(x, "source unit") for x in row["from"]]
            ensure(len(r["from"]) == len(set(r["from"])), "Repeated origin in a beat")
        if beats:
            warnings.extend(continuity(beats[-1], r))
        beats.append(r)
        ticks += count
    ensure(ticks == project["total_frames"], f"Beat lengths sum to {ticks} frames. Reconcile the target duration")
    return beats, warnings


def starter(basis, units):
    return {"schema": "vs/adaptation-brief-1", "basis": basis, "title": "", "goal": "",
            "audience": "", "fps": "24", "aspect": "9:16", "total_frames": 0, "locked_text": [],
            "beats": [{"id": f"B{n:02d}", "from": [k], "reason": "", "frames": 0,
                       "location": "", "on_screen": "", "dialogue": "", "sound": "",
                       "assets": [], "entry": {}, "exit": {}} for n, k in enumerate(units, 1)],
            "omitted": []}


def cue_time(frame, fps):
    ms = round(1000 * frame / fps)
    seconds_total, milli = divmod(ms, 1000)
    hours, rem = divmod(seconds_total, 3600)
    minutes, sec = divmod(rem, 60)
    return f"{hours:02d}:{minutes:02d}:{sec:02d},{milli:03d}"


def cues(beats, rate):
    items = []
    for beat in beats:
        for line in lines(beat):
            text = " ".join(spoken_text(line).split())
            begin, end = line["start"], line["end"]
            ensure(cue_time(begin, rate) != cue_time(end, rate), "Subtitle cue collapsed at millisecond precision")
            safe = text.replace("-->", "→").replace("<", "‹").replace(">", "›")
            items.append(f"{len(items)+1}\n{cue_time(begin, rate)} --> {cue_time(end, rate)}\n{safe}")
    return "\n\n".join(items)


def warning_label(item):
    key = h(item["beat"])
    if item["type"] == "check_voice_length":
        return key + " · " + dual("Time the spoken line", "实测对白时长")
    if item["type"] == "check_screen_wording":
        return key + " · " + dual("Confirm the protected detail in the panels", "核对分镜里的保留细节") + " · " + h(item["wording"])
    pair = h(item["from"]) + " → " + key
    if item["type"] == "continuity_undocumented":
        return pair + " · " + dual("Confirm how these shots connect", "待核两个动作如何衔接")
    if item["type"] == "partial_continuity":
        where = dual("Missing entrance state", "缺少入镜状态") if item["missing"] == "entry" else dual(
            "Missing exit state", "缺少出镜状态")
        return pair + " · " + h(item["item"]) + " · " + where
    return (pair + " · " + h(item["item"]) + " · " + h(item["before"]) + " → " + h(item["after"]))


def adaptation(source, out, *, rights=None, brief=None, language="en", read_through=None):
    basis, units, rights = _source(source, rights)
    if brief is None:
        ensure(read_through is None, "Use --read-through with a completed adaptation brief")
        form = starter(basis, units)
        write_doc(out / "brief.json", form)
        guide = {"schema": "vs/source-index-1", "basis": basis, "units": [
            {"id": k, "characters": len(v)} for k, v in units.items()]}
        write_doc(out / "units.json", guide)
        return guide
    spec = read_doc(brief)
    fields(spec, ("schema", "basis", "title", "goal", "audience", "fps", "aspect", "total_frames",
                  "locked_text", "beats", "omitted"), label="adaptation brief")
    ensure(spec["schema"] == "vs/adaptation-brief-1" and spec["basis"] == basis,
           "The source changed. Review the mapping against its current version")
    project = project_fields(spec)
    beats, warnings = normalize_beats(spec["beats"], project, traced=True)
    used = {k for b in beats for k in b["from"]}
    ensure(used and used.issubset(set(units)), "Check the source IDs. One or more beats must use the source")
    dropped = {}
    ensure(isinstance(spec["omitted"], list), "Document any omission with its reason")
    for row in spec["omitted"]:
        fields(row, ("id", "reason"), label="omission")
        k = ident(row["id"])
        ensure(k not in dropped and k not in used, "An omitted unit was used or listed twice")
        dropped[k] = sentence(row["reason"], "omission rationale")
    ensure(used | set(dropped) == set(units), "Account for every original unit or explain why it was removed")
    locked = text_items(spec["locked_text"], "locked text")
    trace = []
    for text in locked:
        origin = {k for k, v in units.items() if contains_wording(v, text)}
        ensure(origin, "A protected literal does not occur in the supplied source")
        matched = [b for b in beats if origin.intersection(b["from"]) and
                   (contains_wording(b["on_screen"], text) or
                    any(contains_wording(t["text"], text) for t in lines(b)))]
        ensure(matched, "Protected wording was lost or moved to an unrelated beat")
        for b in matched:
            trace.append({"wording": text, "source": " ".join(sorted(origin.intersection(b["from"]))),
                          "beat": b["id"], "on_screen": contains_wording(b["on_screen"], text),
                          "line_ids": " ".join(t["id"] for t in lines(b) if contains_wording(t["text"], text))})
    if trace:
        write_text(out / "wording.csv", table_csv(trace, ("wording", "source", "beat", "on_screen", "line_ids")))
    event = seal({"schema": "vs/beats-1", **project, "rights": rights, "basis": basis,
                  "source_units":list(units), "wording_trace":trace, "locked_text":locked,
                  "beats":beats, "warnings":warnings, "omitted":dropped})
    write_doc(out / "beats.json", event)
    rows = [{"beat": r["id"], "source": " ".join(r["from"]) or "(new)", "reason": r["reason"],
             "start": r["start"], "end": r["end"], "action": r["on_screen"],
             "dialogue": " / ".join(spoken_text(t) for t in lines(r))} for r in beats]
    rows += [{"beat": "(omit)", "source": k, "reason": v, "start": "", "end": "",
              "action": "", "dialogue": ""} for k, v in dropped.items()]
    write_text(out / "mapping.csv", table_csv(rows, ("beat", "source", "reason", "start", "end",
                                                      "action", "dialogue")))
    script = cues(beats, ratio(project["fps"]))
    speech = [t for b in beats for t in lines(b)]
    has_cast = write_cast(out, beats, speech)
    if script:
        write_text(out / "dialogue-draft.srt", script)
        write_text(out / "dialogue.csv", dialogue_csv(speech))
    body = heading(dual("Adaptation", "改编"), h(project["title"]), h(project["goal"]))
    body += ('<section class="panel stack"><div class="group">' + pill(project["aspect"], project["aspect"]) +
             '<strong class="mono">' + h(seconds(ratio(project["duration"]))) + ' s</strong>' +
             h(project["audience"]) + '</div><nav><a href="beats.json">JSON</a> · '
             '<a href="mapping.csv" download>CSV</a>')
    if script:
        body += ' · <a href="dialogue-draft.srt" download>' + dual("Draft cues", "对白时间草稿") + '</a>'
        body += ' · <a href="dialogue.csv" download>' + dual("Voice sheet", "对白表") + '</a>'
    if trace:
        body += ' · <a href="wording.csv" download>' + dual("Wording trace", "保留原文核对表") + '</a>'
    if has_cast:
        body += ' · <a href="cast.csv" download>' + dual("Cast by beat", "分段角色表") + '</a>'
    body += '</nav><p class="meta">' + dual("Check factual claims and time the read before recording.",
                                            "请复核事实依据并试读对白，字幕为时间草稿。") + '</p></section>'
    body += prepare_read(out, event["digest"], project["fps"], speech, project["title"], language, read_through)
    if warnings:
        body += '<div class="panel stack"><h2>' + dual("Review before shooting", "拍摄前核对") + '</h2>'
        body += "".join('<p class="hint">' + warning_label(i) + '</p>' for i in warnings) + '</div>'
    for r in beats:
        links = " + ".join(h(k) for k in r["from"]) or dual("New", "新增")
        body += (f'<section class="panel stack"><div class="row"><h2>{h(r["id"])} · {h(r["location"])}</h2>'
                 f'<span class="mono">[{r["start"]}, {r["end"]})</span></div><p>{h(r["on_screen"])}</p>')
        body += cast_summary(r)
        for t in lines(r):
            flag = dual("Draft", "暂定") if t["timing"] == "draft" else dual("Measured", "已标实测")
            body += (f'<p><small class="mono">[{t["start"]}, {t["end"]}) · {flag}</small> '
                     '<strong>' + h(spoken_text(t)) + '</strong></p>')
        if r["sound"]:
            body += '<p>' + dual("Sound", "声音") + " · " + h(r["sound"]) + '</p>'
        body += '<p class="meta">' + links + ' → ' + h(r["reason"]) + '</p></section>'
    if dropped:
        body += '<section class="panel stack"><h2>' + dual("Omissions", "删去的内容") + '</h2>'
        body += "".join('<p>' + h(k) + " · " + h(v) + "</p>" for k, v in dropped.items()) + '</section>'
    pg(out, "Adaptation", "改编", language, body)
    return event
