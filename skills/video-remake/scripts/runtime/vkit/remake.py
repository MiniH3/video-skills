"""Map an authorized rhythm to new work, with source locks and optional existing takes."""
from __future__ import annotations

from fractions import Fraction

from .core import (contained, digest, ensure, fields, file_id, fraction_string, ident, local_file,
                   ratio, read_doc, seal, seconds, sentence, whole, write_doc, write_text)
from .edit import (_color_args, audio_options, compare, frame_hashes, playback, sound_check, _same_pcm,
                   preview)
from .media import exact_range, ffmpeg, inspect_media
from .plan import ACTIONS, build_plan, ensure_edit_source, ensure_match, text_items
from .review import dual, h, heading, pg, pill
from .shots import CAN_EDIT, check_table, rights_value, sheet, table_csv


def rhythm_source(path):
    doc = read_doc(path)
    fields(doc, ("schema", "fps", "rights", "shots"), ("description",), "rhythm")
    ensure(doc["schema"] == "vs/rhythm-1", "Expected vs/rhythm-1")
    ensure(rights_value(doc["rights"]) != "unknown", "Confirm the right to analyze this rhythm")
    rate = ratio(doc["fps"], "target fps")
    rows = []
    ticks = 0
    ensure(isinstance(doc["shots"], list) and doc["shots"], "Write one or more beats")
    for s in doc["shots"]:
        fields(s, ("id", "frames", "role"), ("observed", "sound", "framing"), "beat")
        end = ticks + whole(s["frames"], "beat frames", 1)
        rows.append({"id": ident(s["id"]), "role": sentence(s["role"], "beat role"),
                     "start": ticks, "end": end, "time_in": fraction_string(ticks / rate),
                     "time_out": fraction_string(end / rate),
                     "observed": sentence(s.get("observed", ""), "observation", blank=True),
                     "framing": sentence(s.get("framing", ""), "framing", blank=True),
                     "sound": sentence(s.get("sound", ""), "sound", blank=True)})
        ticks = end
    ensure(len({r["id"] for r in rows}) == len(rows), "Duplicate reference beat ID")
    return {"schema": "vs/rhythm-1", "rights": doc["rights"], "shots": rows,
            "digest": digest(doc), "source": {"count": ticks, "fps": fraction_string(rate),
                                              "duration": fraction_string(ticks / rate)}}


def template(src):
    return {"schema": "vs/remake-brief-1", "basis": src["digest"], "title": "",
            "new_goal": "", "locks": [], "shots": [
                {"id": r["id"], "action": "missing", "change": "", "keep": []}
                for r in src["shots"]]}


def _assemble(path, source, src, mapped, inputs, out, language, intent, context):
    """A single input can be used for more than one slot, with explicit frame intervals."""
    ensure_edit_source(source)
    ensure(all(r["action"] in ("keep", "replace") for r in mapped),
           "Resolve every missing, reshoot or generation slot before local assembly")
    replacements = [r for r in mapped if r["action"] == "replace"]
    ensure(replacements, "Nothing to replace. Reuse the existing original")
    out.mkdir()
    if len(replacements) == 1:
        r = replacements[0]
        takepath, m = inputs[r["id"]]
        plan = build_plan(source, action="replace", rights=src["rights"], purpose="remake",
                          table=src, shot=r["id"], locks=r["locks"], change=r["change"],
                          candidate=m, candidate_in=r["in"], candidate_rights=r["candidate_rights"])
        return preview(path, takepath, plan, out, language=language, table=src, additional=intent,
                       context=context)
    rate = ratio(source["fps"])
    originals = [r for r in mapped if r["action"] == "keep"]
    filters, pieces, files = [], [], [path]
    if len(originals) > 1:
        labels = "".join(f"[k{i}]" for i in range(len(originals)))
        filters.append(f"[0:v:0]split={len(originals)}" + labels)
    base_frames = frame_hashes(path, source)
    expected = []
    used = 0
    for j, row in enumerate(mapped):
        num = row["end"] - row["start"]
        if row["action"] == "keep":
            label = f"[k{used}]" if len(originals) > 1 else "[0:v:0]"
            offset = row["start"]
            used += 1
            expected.extend(base_frames[offset:offset + num])
        else:
            take, m = inputs[row["id"]]
            label = f"[{len(files)}:v:0]"
            files.append(take)
            offset = row["in"]
            expected.extend(frame_hashes(take, m)[offset:offset + num])
        tag = f"[part{j}]"
        filters.append(f"{label}trim=start_frame={offset}:end_frame={offset + num},setpts=PTS-STARTPTS{tag}")
        pieces.append(tag)
    filters.append("".join(pieces) + f"concat=n={len(pieces)}:v=1:a=0,"
                   f"settb={rate.denominator}/{rate.numerator},setpts=N[outv]")
    target = out / "master.mkv"
    ffmpeg(files, ["-filter_complex", ";".join(filters), "-map", "[outv]", "-map", "0:a:0?",
                   "-map_metadata", "-1", "-map_chapters", "-1", "-c:v", "ffv1", "-level", "3",
                   "-pix_fmt", source["pixel_format"], "-threads", "2", "-r", source["fps"],
                   "-fps_mode", "cfr", "-c:a", "pcm_s32le", "-fflags", "+bitexact",
                   *audio_options(path, source), *_color_args(source), target])
    m = inspect_media(target)
    ensure_match(source, m)
    got = frame_hashes(target, m)
    audio = sound_check(path, source)
    assembled_audio = sound_check(target, m)
    ensure(got == expected and _same_pcm(audio, assembled_audio),
           "The assembled timeline failed the frame or audio comparison")
    results = []
    for row in mapped:
        a, b = row["start"], row["end"]
        diff = sum(x != y for x, y in zip(base_frames[a:b], got[a:b]))
        ensure((row["action"] == "keep") == (diff == 0), "A planned replacement made no visible change")
        take_id, start = ((source["asset"], a) if row["action"] == "keep" else (row["candidate"], row["in"]))
        results.append({"shot": row["id"], "action": row["action"], "range": [a, b],
                        "take": take_id, "in": start, "frame_list": digest(got[a:b]),
                        "changed": diff, "expected_frames": b - a, "matched": True})
    for file, meta in inputs.values():
        ensure(file_id(file) == meta["asset"], "An asset changed during assembly")
    players = [playback(path, out / "before.mp4", source), playback(target, out / "after.mp4", m)]
    notes = {**intent, "checks": {"en": "All source and replacement spans matched their assigned frames. See conform.json.",
                        "zh": "已按指定素材核对保留段与替换段各帧，逐镜记录见 conform.json。"}}
    proof = seal({"schema":"vs/assembly-proof-1", "source":source["asset"], "master":m["asset"],
                  "context":context, "timeline":results, "frame_list":digest(expected),
                  "same_audio":True, "source_audio":audio, "result_audio":assembled_audio})
    comparison = compare(path, target, out, a=source, b=m, purpose="remake",
                         players=players, additional=notes, language=language, assembly=proof, context=context)
    record = seal({"schema": "vs/conform-1", "source": source["asset"], "master": m["asset"],
                   "proof":proof["digest"], "context":context, "result_audio":assembled_audio,
                   "timeline": results, "same_audio": True, "source_audio": audio,
                   "frame_list": digest(expected), "comparison": comparison["digest"],
                   "visual_review": "pending", "playback": players})
    write_doc(out / "conform.json", record)
    return record


def remake(out, *, table=None, rhythm=None, source=None, cuts=None, rights=None, confirmed=False,
           brief=None, assemble=False, language="en", landmarks=None, new_cut=False,
           soundtrack=None, soundtrack_rights=None, mark_actions=False):
    """Inputs are independent. A timing-only request needs no source media."""
    ensure(sum(x is not None for x in (table, rhythm, cuts)) == 1,
           "Choose one shot sheet, hand-written rhythm or explicit cut list")
    ensure(not new_cut or (not assemble and source is None and cuts is None and not confirmed),
           "Use a reviewed sheet or rhythm alone for a new cut. Leave the original media out")
    ensure(new_cut or (soundtrack is None and soundtrack_rights is None),
           "A separate soundtrack is available only with --new-cut")
    media = inspect_media(source) if source is not None else None
    if table is not None:
        src = check_table(table, media)
        ensure(src["confirmed_cuts"], "Confirm the shot boundaries before remaking")
    elif rhythm is not None:
        ensure(source is None, "For footage, supply a sheet or explicit cuts")
        src = rhythm_source(rhythm)
    else:
        ensure(media is not None and confirmed, "Confirm the range list and provide its source")
        src = sheet(media, cuts, rights=rights or "unknown", language=language, confirmed=True)
        write_doc(out / "shots.json", src)
    ensure(src["rights"] != "unknown" and rights in (None, src["rights"]),
           "Confirm the permitted use of the source")
    if brief is None:
        ensure(not (assemble or new_cut or landmarks is not None or mark_actions),
               "Supply a completed brief before cutting or marking")
        form = template(src)
        write_doc(out / "brief.json", form)
        info = {"schema": "vs/remake-start-1", "status": "needs-brief",
                "source": src["digest"], "durations": [
                    {"id": r["id"], "start": r["start"], "end": r["end"], "role": r["role"]}
                    for r in src["shots"]]}
        write_doc(out / "slots.json", info)
        return info
    brief = local_file(brief)
    spec = read_doc(brief)
    fields(spec, ("schema", "basis", "title", "new_goal", "locks", "shots"), label="brief")
    ensure(spec["schema"] == "vs/remake-brief-1" and spec["basis"] == src["digest"],
           "The remake brief is stale. Review the revised sheet before reusing any assignments")
    title = sentence(spec["title"], "title", 160)
    goal = sentence(spec["new_goal"], "new goal")
    fixed = text_items(spec["locks"], "locks", required=True)
    ensure(isinstance(spec["shots"], list) and
           [r["id"] for r in spec["shots"]] == [s["id"] for s in src["shots"]],
           "Map each original interval exactly once and in order. Use adaptation for new timing")
    used, mapped = {}, []
    total = {a: Fraction(0) for a in ACTIONS}
    for given, old in zip(spec["shots"], src["shots"]):
        fields(given, ("id", "action", "change", "keep"), ("file", "rights", "in"), "slot")
        action = given["action"]
        ensure(action in ACTIONS, "Use keep, replace, reshoot, generate or missing")
        ensure(action != "keep" or (src["rights"] in CAN_EDIT and rhythm is None),
               "Keeping footage requires an editable original")
        local = text_items(given["keep"], "local locks")
        locks = list(dict.fromkeys(fixed + local))
        seconds_here = ratio(old["time_out"]) - ratio(old["time_in"], positive=False)
        total[action] += seconds_here
        row = {"id": old["id"], "start": old["start"], "end": old["end"], "role": old["role"],
               "time_in": old["time_in"], "time_out": old["time_out"],
               "duration": fraction_string(seconds_here), "action": action, "locks": locks,
               "change": sentence(given["change"], "change or rationale", blank=action == "keep")}
        if action == "replace":
            ensure(src["source"].get("fps"), "Reconfirm the target cadence before assigning a take")
            file = contained(brief.parent, given.get("file"))
            candidate = inspect_media(file)
            ensure_edit_source(candidate)
            ensure(given.get("rights") in CAN_EDIT, "Confirm edit rights to the candidate")
            ensure(candidate["fps"] == src["source"]["fps"], "The frame rate has changed")
            if rhythm is None and src["rights"] in CAN_EDIT and not new_cut:
                ensure_match(src["source"], candidate)
            if src["rights"] not in CAN_EDIT:
                ensure(candidate["asset"] != src["source"].get("asset"), "Do not reuse the reference pixels")
            duration = old["end"] - old["start"]
            offset = whole(given.get("in", 0), "in-frame")
            if "in" not in given:
                ensure(candidate["count"] == duration, "Supply a precise in-frame to trim a longer take")
            exact_range(candidate, offset, offset + duration)
            row.update({"in": offset, "candidate": candidate["asset"], "candidate_rights": given["rights"]})
            used[old["id"]] = file, candidate
        else:
            ensure(set(given).isdisjoint(("file", "in", "rights")), "Remove unused candidate fields")
        mapped.append(row)
    context = digest({"basis":src["digest"],"title":title,"goal":goal,"locks":fixed,"mapping":mapped})
    render, marks, fresh = None, None, None
    if used or landmarks is not None:
        from . import landmarks as points
        write_doc(out / "landmarks.template.json", points.template(src["digest"],mapped))
        if landmarks is not None:
            marks = points.check(src["digest"],mapped,used,landmarks,context)
            write_doc(out / "timing.json",marks)
            ensure(marks["ok"] or not (assemble or new_cut),
                   "A marked action does not fit. Run the brief without assembly to inspect timing.json")
    if mark_actions:
        from .mark_ui import make
        make(out,src,mapped,used,landmarks,language)
    if new_cut:
        from .new_cut import build
        fresh = build(out / "review",src,mapped,used,title,goal,language,context,marks,
                      soundtrack,soundtrack_rights)
    if assemble:
        ensure(media is not None and src["rights"] in CAN_EDIT,
               "Local assembly needs an editable original, including its audio")
        intent = {"title": title, "goal": goal, "locks":" · ".join(fixed)}
        render = _assemble(source, media, src, mapped, used, out / "review", language, intent, context)
    ensure(all(file_id(p)==m["asset"] for p,m in used.values()), "A candidate changed during mapping")
    if media is not None:
        ensure(file_id(source)==media["asset"], "The source changed during mapping")
    ensure(read_doc(brief)==spec, "Brief changed during mapping")
    if rhythm is not None:
        ensure(digest(read_doc(rhythm)) == src["digest"], "The rhythm changed during mapping")
    info = seal({"schema": "vs/remake-1", "basis": src["digest"], "title": title, "new_goal": goal,
                 "rights": src["rights"], "fps": src["source"]["fps"], "duration": src["source"]["duration"],
                 "shots": mapped, "action_seconds": {a: fraction_string(x) for a, x in total.items()},
                 "suggested_generation_count": sum(r["action"] == "generate" for r in mapped),
                 "context": context, "assembly": render["digest"] if render else None, "submitted": False,
                 "mark_check":marks["digest"] if marks else None,
                 "fresh_cut":fresh["digest"] if fresh else None})
    write_doc(out / "remake.json", info)
    csvrows = [{**r, "locked": " | ".join(r["locks"])} for r in mapped]
    write_text(out / "assignments.csv", table_csv(csvrows, ["id", "start", "end", "action", "locked", "change"]))
    actions = {"keep": ("Keep", "保留"), "replace": ("Existing take", "已有候选"),
               "generate": ("Generation proposal", "拟生成"), "reshoot": ("Shoot again", "另拍"),
               "missing": ("Unresolved", "待补")}
    body = heading(dual("Remake plan", "复刻安排"), h(title), h(goal))
    body += '<section class="panel stack"><div class="group">'
    for a, t in total.items():
        if t:
            en, zh = actions[a]
            body += pill(f"{en} · {seconds(t)} s", f"{zh} · {seconds(t)} 秒", a in ("missing", "generate"))
    body += '</div><p>' + dual("These are edit durations. No service request has been made.",
                               "以上是剪辑时长，未提交生成任务。") + '</p><nav>'
    if render:
        body += '<a class="button primary" href="review/index.html">' + dual("Watch the cut", "看剪辑对照") + '</a>'
    if fresh:
        body += '<a class="button primary" href="review/index.html">' + dual("Watch the new cut", "看自有素材新剪") + '</a>'
    if mark_actions:
        body += '<a class="button" href="motion.html">' + dual("Mark an action", "逐帧标动作") + '</a>'
    body += '<a href="assignments.csv" download>CSV</a> · <a href="remake.json">JSON</a></nav></section>'
    if used:
        body += points.panel(marks)
    for i, row in enumerate(mapped, 1):
        body += (f'<article class="panel stack"><div class="row"><h2>{i:02d} · '
                 f'[{row["start"]}, {row["end"]})</h2>' + pill(*actions[row["action"]]) + '</div>'
                 '<p>' + h(row["change"] or row["role"]) + '</p><div class="meta">' +
                 dual("Keep", "保留项") + ' · ' + h(" / ".join(row["locks"])) + '</div></article>')
    pg(out, "Remake plan", "复刻安排", language, body)
    return info
