"""Build an editable shot list, a timed paper animatic and separate composition diagrams."""
from __future__ import annotations


from .adapt import (_state, contains_wording, continuity, cues, dialogue_csv, lines, normalize_beats, project_fields, ratios,
                    spoken_text, warning_label)
from .core import (contained, digest, ensure, fields, ident, local_file, ratio, read_doc, seal,
                   seconds, sentence, verify, whole, write_doc, write_text)
from .media import extract_frames, inspect_media
from .plan import text_items
from .rehearsal import prepare as prepare_read
from .review import dual, h, heading, pg, pill
from .roles import apply_visibility, check_visibility, write_cast, write_panels
from .shots import CAN_EDIT, asset_id, table_csv

SCOPES = {"wide": ("Wide", "全景"), "medium": ("Medium", "中景"),
          "close": ("Close", "近景"), "detail": ("Detail", "特写")}
SHAPES = ("person", "object", "screen", "place", "boat", "letter", "window", "wheel", "lamp")


def get_beats(source):
    data = read_doc(source)
    ensure(isinstance(data,dict), "Expected a timed scene or beat sheet")
    if data.get("schema") == "vs/beats-1":
        verify(data, "vs/beats-1")
        fields(data, ("schema","digest","title","goal","audience","fps","aspect","total_frames",
                      "duration","rights","basis","source_units","wording_trace","locked_text",
                      "beats","warnings","omitted"),label="beat sheet")
        asset_id(data["basis"])
        info = project_fields(data)
        ensure(all(data[k]==v for k,v in info.items()), "Rebuild the project clock from its source")
        ensure(data["rights"] in CAN_EDIT, "Confirm the right to create panels")
        info["rights"] = data["rights"]
        info["locked_text"] = text_items(data["locked_text"], "protected wording")
        original = [{k: v for k, v in row.items() if k not in ("start", "end")} for row in data["beats"]]
        beats, warnings = normalize_beats(original, info, traced=True)
        ensure(beats == data["beats"] and warnings == data["warnings"], "Rebuild the beat sheet")
        used = {k for beat in beats for k in beat["from"]}
        dropped = data["omitted"]
        units = data["source_units"]
        ensure(isinstance(dropped,dict) and used and not used.intersection(dropped)
               and isinstance(units,list) and len(units)==len(set(units))
               and used | set(dropped)=={ident(i) for i in units},
               "Account for each origin exactly once as used or omitted")
        for reason in dropped.values():
            sentence(reason, "omission rationale")
        trace = data["wording_trace"]
        ensure(isinstance(trace,list) and {r["wording"] for r in trace} == set(info["locked_text"]),
               "The protected wording record has changed")
        lookup = {b["id"]:b for b in beats}
        for row in trace:
            fields(row,("wording","beat","source","on_screen","line_ids"),label="wording trace")
            b = lookup.get(row["beat"])
            term = row["wording"]
            ensure(b and row["source"].split() and set(row["source"].split()).issubset(b["from"]),
                   "A wording source belongs to another beat")
            ids = [v["id"] for v in lines(b) if contains_wording(v["text"],term)]
            ensure(row["on_screen"] is contains_wording(b["on_screen"],term)
                   and row["line_ids"] == " ".join(ids) and (ids or row["on_screen"]),
                   "A protected phrase is missing from the indicated beat")
        return data["digest"], info, beats, warnings
    fields(data, ("schema", "rights", "title", "goal", "audience", "fps", "aspect",
                  "total_frames", "beats"), label="scene")
    ensure(data["schema"] == "vs/scene-1" and data["rights"] in CAN_EDIT,
           "Use an owned scene or a scene licensed for editing")
    info = project_fields(data)
    info["rights"] = data["rights"]
    info["locked_text"] = []
    beats, warnings = normalize_beats(data["beats"], info, traced=False)
    return digest(data), info, beats, warnings


def coverage_form(identity, beats):
    slots = []
    for i, beat in enumerate(beats, 1):
        slots.append({"id": f"P{i:02d}", "beat": beat["id"], "frames": beat["frames"],
                      "framing": "wide" if i == 1 else "medium", "move": "static",
                      "shape": "object", "focus": [50, 50], "to": [50, 50],
                      "action": beat["on_screen"]})
        if "cast" in beat:
            slots[-1]["visible"] = beat["cast"]["visible"][:]
    return {"schema": "vs/coverage-1", "basis": identity, "shots": slots}


def _point(value):
    ensure(isinstance(value, list) and len(value) == 2 and
           all(type(i) is int and 0 <= i <= 100 for i in value),
           "A position is [x, y] in integer percentages from the upper left")
    return value


def _diagram(row, aspect):
    """Abstract blocking only. An arrow is screen travel, not an automatic camera command."""
    a, b = ratios(aspect)
    w = round(720 * a / min(a, b))
    ht = round(720 * b / min(a, b))
    x, y = row["focus"][0] * w / 100, row["focus"][1] * ht / 100
    tx, ty = row["to"][0] * w / 100, row["to"][1] * ht / 100
    size = {"wide": 104, "medium": 184, "close": 283, "detail": 389}[row["framing"]]
    ink = "#153e45"
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {ht}" '
             f'width="{w}" height="{ht}" role="img"><title>{h(row["id"])} · {h(row["shape"])}</title>',
             '<defs><marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.6" '
             'markerHeight="5.6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10Z" fill="#f47240"/></marker>'
             '<linearGradient id="wash" x1="0" y1="0" x2="0" y2="1">'
             '<stop offset="0" stop-color="#a9cdc6"/><stop offset="1" stop-color="#e0e8dc"/>'
             '</linearGradient></defs>',
             f'<rect width="{w}" height="{ht}" fill="url(#wash)"/>',
             f'<path fill="#84b3aa" d="M0 {ht*.68}L{w} {ht*.62}V{ht}H0Z"/>']
    for d in (1/3, 2/3):
        parts.append(f'<path d="M{w*d} 0V{ht}M0 {ht*d}H{w}" stroke="#fff" stroke-opacity=".72" '
                     'stroke-dasharray="10 9" stroke-width="2"/>')
    for ox, oy, sx, sy in ((28, 28, 1, 1), (w-28, 28, -1, 1),
                           (w-28, ht-28, -1, -1), (28, ht-28, 1, -1)):
        parts.append(f'<path d="M{ox+sx*37} {oy}H{ox}V{oy+sy*37}" fill="none" stroke="{ink}" stroke-width="4"/>')
    def shape(u, v, opacity):
        parts.append(f'<g opacity="{opacity}" transform="translate({u} {v}) scale({size/100})" fill="{ink}">')
        if row["shape"] == "window":
            parts.append('<rect x="-108" y="-72" width="216" height="144" rx="33"/>'
                         '<rect x="-97" y="-61" width="194" height="122" rx="24" fill="#37767c"/>'
                         '<path d="M-96 16H96M4-60V60" stroke="#153e45" stroke-width="5"/>'
                         '<circle cx="-43" cy="-19" r="13" fill="#ffeeb4"/>'
                         '<circle cx="46" cy="-19" r="13" fill="#ffeeb4"/>'
                         '<path d="M-55 26h27m-19 9h11m68-9h27m-22 10h14" stroke="#e5bd78" stroke-width="4"/>')
        elif row["shape"] == "letter":
            parts.append('<rect x="-66" y="-40" width="132" height="80" rx="5" fill="#ffedcc" '
                         'stroke="#153e45" stroke-width="3"/><path d="M-65-38L0 8L65-38M-65 38L-13 0M65 38L13 0" '
                         'fill="none" stroke="#826f52" stroke-width="2"/>'
                         '<circle cy="8" r="14" fill="#bc4326"/><path d="M0-1L3 6L9 8L3 10L0 17L-3 10L-9 8L-3 6Z" fill="#fbaf66"/>')
        elif row["shape"] == "wheel":
            parts.append('<circle r="54" fill="none" stroke="#173e43" stroke-width="12"/>'
                         '<circle r="19" fill="#173e43"/>')
            for i in range(8):
                parts.append(f'<rect width="9" height="78" x="-4.5" y="-76" rx="4" transform="rotate({45*i})"/>')
        elif row["shape"] == "boat":
            parts.append('<path d="M-123 15H121L95 53H-96Z"/><path d="M-62 13V-38H48L72 13Z"/>'
                         '<path d="M-36-39V-88M-55-69H-18" stroke="#173e43" stroke-width="8"/>'
                         '<path d="M-42-24h26v20h-26Zm42 0h28v20h-28Z" fill="#f8c264"/>'
                         '<path d="M-147 64H143M-83 78H31" stroke="#153e45" fill="none" stroke-width="5"/>')
        elif row["shape"] == "lamp":
            parts.append('<path d="M-44-36C-47-105 47-105 44-36" fill="none" stroke="#153e45" stroke-width="6"/>'
                         '<rect x="-38" y="-39" width="76" height="77" rx="8" fill="#f9d290"/>'
                         '<path d="M-53-35L-19-53H19L53-35ZM-44 36H44V68H-44Z"/>')
        elif row["shape"] == "person":
            parts.append('<circle cy="-48" r="28"/><path d="M-49 69V21Q-49-14 0-14T49 21V69Z"/>')
        elif row["shape"] == "screen":
            parts.append('<rect x="-36" y="-69" width="72" height="138" rx="10"/>'
                         '<rect x="-31" y="-58" width="62" height="111" rx="4" fill="#78ada5"/>'
                         '<rect x="-12" y="59" width="24" height="3" rx="1" fill="white"/>')
        elif row["shape"] == "place":
            parts.append('<path d="M-85 42V-20L-30-62L20-25V42ZM25 42V-13L66-5V42Z"/>'
                         '<rect x="-46" y="-10" width="22" height="52" fill="#f4c474"/>')
        else:
            parts.append('<path d="M-50-33L0-56L50-33V33L0 56L-50 33Z"/>'
                         '<path d="M-50-33L0-10L50-33M0-10V56" stroke="#a9cdc6" stroke-width="3" fill="none"/>')
        parts.append("</g>")
    if (x, y) != (tx, ty):
        shape(tx, ty, .28)
    shape(x, y, 1)
    if (x, y) != (tx, ty):
        parts.append(f'<path d="M{x} {y}L{tx} {ty}" stroke="#f47240" stroke-width="8" '
                     'fill="none" marker-end="url(#arrow)"/>')
    parts.append(f'<circle cx="{x}" cy="{y}" r="10" fill="#faaf63" stroke="#fff2d2" stroke-width="3"/>')
    parts.append("</svg>")
    return "".join(parts)


def storyboard(source, out, *, coverage=None, language="en",
               shot_list=None, list_rights=None, anchor_origin=None, read_through=None):
    basis, info, beats, warnings = get_beats(source)
    custom = coverage is not None
    ensure(shot_list is not None or (list_rights is None and anchor_origin is None),
           "Use --list-rights and --anchor-origin only with --shot-list")
    audit = None
    if custom:
        ensure(shot_list is None, "Use one set of panel instructions at a time")
        coverage = local_file(coverage)
        form = read_doc(coverage)
        fields(form, ("schema", "basis", "shots"), label="coverage")
        ensure(form["schema"] == "vs/coverage-1" and form["basis"] == basis,
               "These panels belong to another scene revision")
    else:
        if shot_list is None:
            form = coverage_form(basis, beats)
        else:
            from .board_import import read_shot_list
            form, audit = read_shot_list(shot_list, list_rights, anchor_origin, basis, info, beats)
            write_doc(out / "shot-import.json", audit)
        write_doc(out / "coverage.json", form)
    ensure(isinstance(form["shots"], list) and form["shots"], "Provide at least one panel")
    (out / "panels").mkdir()
    ids, used_assets = set(), {}
    rows, active, cursor = [], 0, 0
    for i, given in enumerate(form["shots"], 1):
        fields(given, ("id", "beat", "frames", "framing", "move", "shape", "focus", "to", "action"),
               ("reference", "entry", "exit", "visible"), "panel")
        key = ident(given["id"], "panel ID")
        ensure(key not in ids, "Duplicate panel ID")
        ids.add(key)
        ensure(active < len(beats), "More panels than the time budget allows")
        beat = beats[active]
        ensure(given["beat"] == beat["id"], f"Panels must cover {beat['id']} in order")
        count = whole(given["frames"], "panel frames", 1)
        ensure(cursor + count <= beat["end"], "Panel crosses a beat boundary")
        ensure(given["framing"] in SCOPES and given["shape"] in SHAPES, "Unknown framing or placeholder")
        image = f"panels/{i:03d}.svg"
        row = {"id": key, "number": i, "beat": beat["id"], "start": cursor, "end": cursor + count,
               "frames": count, "framing": given["framing"], "shape": given["shape"],
               "move": sentence(given["move"], "camera move", 240),
               "action": sentence(given["action"], "action", 1500),
               "location": beat["location"], "focus": _point(given["focus"]), "to": _point(given["to"]),
               "assets": beat["assets"], "diagram": image, "reference": None}
        apply_visibility(beat, row, given)
        for state, edge in (("entry", "start"), ("exit", "end")):
            base = beat[state] if row[edge] == beat[edge] else {}
            detail = _state(given.get(state, {}), state)
            ensure(all(detail[k] == base[k] for k in base.keys() & detail.keys()),
                   "The panel contradicts a beat boundary. Reconcile it in the source scene")
            row[state] = {**base, **detail}
        if rows:
            prev = rows[-1]
            prev_beat = beats[active-1] if prev["beat"] != row["beat"] else beat
            if (prev["beat"] == row["beat"] or prev["exit"] != prev_beat["exit"]
                    or row["entry"] != beat["entry"]):
                warnings.extend(continuity(prev, row))
        write_text(out / image, _diagram(row, info["aspect"]))
        if "reference" in given:
            ref = fields(given["reference"], ("file", "rights", "use"), label="panel reference")
            ensure(ref["rights"] in CAN_EDIT, "Confirm the right to make a local reference thumbnail")
            p = contained(coverage.parent, ref["file"])
            photo = inspect_media(p)
            ensure(photo["kind"] == "image", "Supply one authorized image per panel")
            base = "ref-%03d" % i
            stills = extract_frames(p, photo, [0], out / base, width=640)
            row["reference"] = {"asset": photo["asset"], "rights": ref["rights"],
                                "use": sentence(ref["use"], "reference use", 300),
                                "thumbnail_asset": stills["items"][0]["asset"], "index_digest": stills["digest"],
                                "thumbnail": base + "/frame-0000000.png"}
        for asset in beat["assets"]:
            used_assets.setdefault(asset, []).append(key)
        rows.append(row)
        cursor += count
        if cursor == beat["end"]:
            active += 1
    ensure(active == len(beats) and cursor == info["total_frames"], "Some beats have missing frames")
    check_visibility(beats, rows)
    for wording in info["locked_text"]:
        for beat in beats:
            if (contains_wording(beat["on_screen"], wording) and not any(
                    contains_wording(panel["action"], wording) for panel in rows if panel["beat"] == beat["id"])):
                warnings.append({"type": "check_screen_wording", "beat": beat["id"], "wording": wording})
    speech = [t for b in beats for t in lines(b)]
    for panel in rows:
        panel["line_ids"] = [turn["id"] for turn in speech
                             if turn["start"] < panel["end"] and turn["end"] > panel["start"]]
    link = {"layout_proposal": audit["digest"]} if audit else {}
    cast = {b["id"]: b["cast"] for b in beats if "cast" in b}
    if cast:
        link["cast_by_beat"] = cast
    rec = seal({"schema": "vs/board-1", **info, **link, "basis": basis, "composition": "specified" if custom
                else "suggested", "panels": rows, "asset_index": used_assets, "warnings": warnings,
                "voice_track": speech,
                "beat_audio": [{k: beat[k] for k in ("id", "start", "end", "dialogue", "sound", "voice_frames")}
                               for beat in beats],
                "handoffs": [{k: beat[k] for k in ("id", "entry", "exit")} for beat in beats]})
    write_doc(out / "board.json", rec)
    write_cast(out, beats, speech)
    write_panels(out, rows, speech)
    table = [{**r, "required": " / ".join(r["assets"]), "lines": " ".join(r["line_ids"])} for r in rows]
    write_text(out / "shot-list.csv", table_csv(table, ["id", "beat", "start", "end", "frames", "location",
                                                       "framing", "move", "action", "required", "lines", "diagram"]))
    if speech:
        write_text(out / "dialogue.csv", dialogue_csv(speech))
        write_text(out / "dialogue-draft.srt", cues(beats, ratio(info["fps"])))
    joins = []
    for left, right in zip(rows, rows[1:]):
        for item in sorted(left["exit"].keys() | right["entry"].keys()) or [""]:
            before, after = left["exit"].get(item, ""), right["entry"].get(item, "")
            state = "missing" if not before or not after else "same-text" if before == after else "review"
            joins.append({"from": left["id"], "to": right["id"], "frame": right["start"],
                          "item": item, "exit": before, "entry": after, "status": state})
    write_text(out / "joins.csv", table_csv(joins, ["from", "to", "frame", "item", "exit", "entry", "status"]))
    write_text(out / "assets.csv", table_csv([{"asset": k, "panels": " ".join(v)}
                                             for k, v in used_assets.items()], ["asset", "panels"]))
    timing = prepare_read(out, basis, info["fps"], speech, info["title"], language, read_through)
    if any(row["reference"] for row in rows):
        from .one_panel import chooser
        chooser(out, rec, language)
    _page(out, language, rec, beats, custom, timing)
    return rec


def _page(out, lang, rec, beats, custom, timing=""):
    fps = ratio(rec["fps"])
    n = rec["total_frames"]
    panels = rec["panels"]
    lookup = {b["id"]: b for b in beats}
    title = rec["title"]
    s = heading(dual("Storyboard", "分镜"), h(title), h(rec["goal"]))
    s += '<section class="panel stack"><div class="row"><strong class="mono">' + h(rec["aspect"]) + " · "
    s += h(seconds(n / fps)) + ' s · ' + dual(f"{len(panels)} shots", f"{len(panels)} 镜") + '</strong>'
    if "layout_proposal" in rec:
        s += pill("Imported proposal", "导入草案", True)
        s += '</div><p class="hint">' + dual(
            "Only edit time counts. Check subject positions and fill in each action in coverage.json. The scene supplies the text. Validate the full plan upstream.",
            "只按剪辑时长排镜。动作沿用本场节拍，请逐镜核对主体位置并在 coverage.json 里补动作。完整计划仍需在原工具校验。")
        s += ' <a href="shot-import.json">' + dual("Timing record", "时长记录") + '</a></p><div class="row">'
    else:
        s += pill("Specified blocking", "指定调度") if custom else pill("Suggested blocking", "调度待定", True)
    s += '</div><p class="meta">' + dual("These silent diagrams show blocking. Arrows show subject travel. Check separate reference stills before production.",
                                        "这是无声走位图。箭头表示主体在画内的运动，运镜另列。拍摄前另核参考图。") + '</p>'
    s += '<div class="grid player"><img id="paper" alt="Storyboard" src="panels/001.svg"><div class="stack">'
    s += '<h2 id="now"></h2><p id="caption"></p><p class="meta" id="spoken"></p><div class="controls nonprint">'
    s += '<button id="play" class="primary">' + dual("Play timing", "按时长预演") + '</button>'
    s += '<button id="stop">' + dual("Pause", "暂停") + '</button><output id="stamp"></output></div>'
    if any(row["reference"] for row in panels):
        s += ('<label class="group nonprint"><input type="checkbox" id="showRef">' +
              dual("Use reference stills when available", "有参考帧时优先看参考帧") + '</label>'
              '<p id="refMode" class="meta" role="status"></p>')
        s += '<a href="choose.html">' + dual("Choose a single still", "选择单格参考帧") + '</a>'
    s += f'<label>{dual("Frame","帧号")} <output id="num"></output><input id="head" type="range" value="0" min="0" max="{n-1}"></label>'
    s += '<nav><a href="shot-list.csv" download>' + dual("Shot list", "拍摄表") + '</a> · '
    s += '<a href="assets.csv" download>' + dual("Assets", "素材表") + '</a> · <a href="board.json">JSON</a>'
    s += ' · <a href="panel-list.csv" download>' + dual("Panel references", "逐格参考清单") + '</a>'
    if (out / "cast.csv").is_file():
        s += ' · <a href="cast.csv" download>' + dual("Cast", "角色表") + '</a>'
    if not custom:
        s += ' · <a href="coverage.json" download>' + dual("Edit layout", "编辑调度") + '</a>'
    if rec["voice_track"]:
        s += ' · <a href="dialogue.csv" download>' + dual("Voice sheet", "对白表") + '</a>'
        s += ' · <a href="line-spans.csv" download>' + dual("Line spans", "逐镜对白时长") + '</a>'
        s += ' · <a href="dialogue-draft.srt" download>' + dual("Draft SRT", "字幕草稿") + '</a>'
    s += ' · <a href="joins.csv" download>' + dual("Cut continuity", "衔接表") + '</a>'
    s += '</nav>'
    s += '</div></div></section>'
    s += timing
    if rec["warnings"]:
        s += '<section class="panel stack"><h2>' + dual("Open questions", "待核项") + '</h2>'
        s += "".join('<p class="hint">' + warning_label(w) + '</p>' for w in rec["warnings"]) + '</section>'
    s += '<div class="grid">'
    parts = []
    speakers = {t["id"]: t for t in rec["voice_track"]}
    for r in panels:
        b = lookup[r["beat"]]
        s += '<article class="panel stack"><div class="row"><h2>' + h(r["id"]) + '</h2>'
        s += pill(*SCOPES[r["framing"]]) + '</div>'
        s += f'<a href="{h(r["diagram"])}"><img loading="lazy" alt="{h(r["id"])}" src="{h(r["diagram"])}"></a>'
        s += '<div class="row"><span class="mono">[' + str(r["start"]) + ', ' + str(r["end"]) + ')</span>'
        s += f'<button data-goto="{r["start"]}">{dual("Seek", "定位")}</button></div>'
        s += '<p>' + h(r["action"]) + '</p><p class="meta">' + h(r["location"]) + " · " + h(r["move"]) + '</p>'
        if "visible" in r:
            label = h(" · ".join(r["visible"])) if r["visible"] else dual("No character", "无人出镜")
            s += '<p class="meta">' + dual("In view", "出镜") + ' · ' + label + '</p>'
        elif "cast" in b:
            s += '<p class="hint">' + dual("Confirm who appears in this panel", "待确认本格出镜人物") + '</p>'
        if b["sound"]:
            s += '<p><strong>' + dual("Sound across beat", "整段节拍共用声音") + " " + h(b["id"]) + '</strong> · '
            s += h(b["sound"]) + '</p>'
        for key in r["line_ids"]:
            line = speakers[key]
            marker = dual("Draft", "暂定") if line["timing"] == "draft" else dual("Measured", "已标实测")
            carry = line["start"] < r["start"]
            a, z = max(line["start"], r["start"]), min(line["end"], r["end"])
            s += f'<p><small class="mono">[{a}, {z}) · {marker}</small> '
            s += dual(f"{z-a} frames here", f"本镜 {z-a} 帧") + ' · '
            if "visible" in r and line["speaker"] and line["speaker"] not in r["visible"]:
                s += dual("Off screen", "画外") + ' · '
            s += (dual("Continued", "延续上镜") + " · " if carry else "") + h(spoken_text(line))
            if line["end"] > z:
                s += ' · ' + dual("Continues", "延至下镜")
            s += '</p>'
        if r["assets"]:
            s += '<p class="meta">' + h(" · ".join(r["assets"])) + '</p>'
        if r["entry"] or r["exit"]:
            s += '<details><summary>' + dual("Entry and exit", "入镜与出镜") + '</summary>'
            for state, label in (("entry", dual("In", "入镜")), ("exit", dual("Out", "出镜"))):
                if r[state]:
                    s += '<p>' + label + ' · ' + h(" / ".join(k+" "+v for k,v in r[state].items())) + '</p>'
            s += '</details>'
        if r["reference"]:
            ref = r["reference"]
            s += f'<details><summary>{h(ref["use"])}</summary><img src="{h(ref["thumbnail"])}" alt="Reference"></details>'
        else:
            s += '<p class="meta">' + dual("Diagram only, no reference still", "仅有示意图，未附参考帧") + '</p>'
        s += '</article>'
        parts.append({"id": r["id"], "start": r["start"], "end": r["end"], "diagram": r["diagram"],
                      "action": r["action"], "reference": r["reference"],
                      "voice": [{"start": speakers[k]["start"], "end": speakers[k]["end"],
                                 "text": spoken_text(speakers[k])} for k in r["line_ids"]]})
    s += '</div>'
    css = (".player{align-items:center}.player img{max-height:55vh;background:#14343a}"
           "article img{max-height:42vh;background:#173a40}.grid article{margin-bottom:0}"
           "@media(max-width:660px){.player img{height:min(34vh,302px)}.player .stack>*+*{margin-top:8px}}"
           "@media print{.player{display:none}article img{max-height:290px}}")
    pg(out, "Storyboard", "分镜", lang, s, css=css, script=ANIMATIC,
       payload={"n": n, "fps": float(fps), "rows": parts})


ANIMATIC = r"""
let handle=0,lastId="";
function view(frame){
 const f=Math.min(data.n-1,Math.max(0,frame)), item=data.rows.find(r=>r.start<=f&&f<r.end);
 $("head").value=f;$("num").textContent=String(f);
 $("stamp").textContent=(f/data.fps).toFixed(2)+" s";
 const turn=item.voice.find(v=>v.start<=f&&f<v.end);
 $("spoken").textContent=turn?turn.text:"";
 if(item.id!==lastId){
  lastId=item.id;
  const prefer=$("showRef")?.checked,ref=prefer&&item.reference;
  $("now").textContent=item.id;$("paper").src=ref?ref.thumbnail:item.diagram;
  $("caption").textContent=item.action;
  if($("refMode"))$("refMode").textContent=ref?tr("Reference only","仅作参考")+" · "+ref.use:
    prefer?tr("No still for this shot. Showing the diagram.","本镜未配参考帧，显示走位图。"):tr("Diagram","走位图");
 }
}
const repaint=()=>{lastId="";view(Number($("head").value))};
if($("showRef"))$("showRef").onchange=repaint;
document.addEventListener("localechange",repaint);
function pause(){cancelAnimationFrame(handle);handle=0}
$("play").onclick=()=>{
 pause();
 let base=Number($("head").value);if(base>=data.n-1)base=0;
 const start=performance.now();
 const step=now=>{
  const f=base+Math.floor(Math.max(0,now-start)*data.fps/1000);
  view(f);
  if(f<data.n-1)handle=requestAnimationFrame(step);else pause();
 };
 step(start)
};
$("stop").onclick=pause;$("head").oninput=()=>{pause();view(Number($("head").value))};
document.querySelectorAll("[data-goto]").forEach(btn=>btn.onclick=()=>{
 pause();view(Number(btn.dataset.goto));$("paper").scrollIntoView({block:"center"})
});
view(0);
"""
