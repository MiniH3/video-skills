"""A printable pickup sheet for an absent insert or opening. No job, price or result is assumed."""
from .core import contained, ensure, local_file, ratio, read_doc, seconds
from .media import extract_frames, inspect_media
from .review import dual, frame_figure, h, heading, pg, pill
from .shots import CAN_EDIT, samples


def references_page(out, references, refs):
    """Show a local image only when its hash, purpose and editing rights are known."""
    if not refs:
        return ""
    p = local_file(references)
    original = read_doc(p)
    ensure(len(original["items"]) == len(refs), "Recheck the references")
    s = '<section class="panel stack"><h2>' + dual("Reference limits", "参考范围") + '</h2>'
    for i, (row, ref) in enumerate(zip(original["items"], refs),1):
        s += '<article class="notes"><div>'
        if ref["kind"] == "image" and ref["rights"] in CAN_EDIT:
            path = contained(p.parent, row["file"])
            img = inspect_media(path)
            ensure(img["asset"] == ref["asset"], "Selected image changed")
            folder = f"reference-{i:03d}"
            extract_frames(path, img, [0], out / folder, width=420)
            src = folder + "/frame-0000000.png"
            s += f'<figure><a href="{src}"><img class="portrait" src="{src}" alt="{h(ref["id"])}"></a>'
            s += '<figcaption>' + dual("Selected still", "选中的参考帧") + " · " + h(ref["id"]) + '</figcaption></figure>'
        else:
            s += '<p class="meta">' + dual("Details only", "只列信息") + '</p>'
        kinds = {"image": ("Still", "静帧"), "video": ("Video", "视频"), "audio": ("Audio", "音频")}
        s += '</div><div class="stack"><strong>' + h(ref["id"]) + '</strong> · ' + dual(*kinds[ref["kind"]])
        if ref["rights"] not in CAN_EDIT:
            s += '<p class="hint">' + dual("Hold for rights review", "使用权待确认") + '</p>'
        s += '<p>' + dual("Use", "只参考") + ' · ' + h(" · ".join(ref["use"])) + '</p>'
        s += '<p>' + dual("Exclude", "不沿用") + ' · ' + h(" · ".join(ref["exclude"])) + '</p>'
        if "start" in ref:
            s += f'<p class="mono">[{ref["start"]}, {ref["end"]})</p>'
        s += '<details class="meta"><summary>' + dual("Asset ID", "素材摘要") + '</summary>'
        s += '<p class="mono">' + h(ref["asset"]) + '</p></details></div></article>'
    return s + '</section>'


def pickup_page(out, plan, note, media, references, lang):
    hook = plan["purpose"] == "hook"
    title = dual("Opening brief", "开场拍摄单") if hook else dual("Pickup brief", "补拍单")
    s = heading(dual("Missing take", "待补素材"), title, h(plan["change"]))
    s += '<section class="panel stack"><div class="row"><strong class="mono">'
    a, b = plan["start"], plan["end"]
    s += f'[{a}, {b}) · ' + dual(f"{b-a} frames", f"{b-a} 帧") + ' · ' + h(seconds(ratio(plan["duration"]))) + ' s'
    s += '</strong>' + pill("Awaiting a take", "待交镜头", True) + '</div>'
    s += f'<p class="mono">{media["width"]} × {media["height"]} · '
    s += (h(ratio(media["fps"])) + ' fps') if media["fps"] else dual("Variable timing", "可变帧率")
    s += '</p><p><strong>' + dual("Preserve", "需要保留") + '</strong> · ' + h(" · ".join(plan["locks"])) + '</p>'
    for item in note["notes"].values():
        s += '<p>' + dual(item["en"], item["zh"]) + '</p>'
    s += '<nav><a href="plan.json">' + dual("Plan", "方案") + '</a> · <a href="needed.json">'
    s += dual("Missing take", "缺口记录") + '</a> · <a href="context/frames.json">' + dual(
          "Original frame index", "原片帧索引") + '</a></nav></section>'
    s += '<section class="panel stack"><h2>' + dual("Check both sides of each cut", "核对切点两侧") + '</h2>'
    s += '<div class="grid sides">'
    for frame in (a, b):
        if not 0 < frame < media["count"]:
            continue
        s += '<div class="frames pair">'
        for u in (frame-1, frame):
            tag = dual("Inside change", "待替换") if a <= u < b else dual("Keep", "保留")
            s += frame_figure(u, media, "context", tag)
        s += '</div>'
    s += '</div><p class="meta">' + dual(
        "These are original frames. Check direction, object positions and light at the joins.",
        "这里展示原片。核对动作方向、道具位置和光线在交接处是否连贯。") + '</p>'
    s += '<details><summary>' + dual("Inside the current shot", "查看待换段内部") + '</summary><div class="frames">'
    s += "".join(frame_figure(i, media, "context") for i in samples(a,b)) + '</div></details></section>'
    s += references_page(out, references, plan["references"])
    s += '<section class="panel stack"><h2>' + dual("Next step", "下一步") + '</h2>'
    s += '<p>' + dual("Once a local take is available, verify permission and match the picture clock, then compare it against this original. Keep the original soundtrack.",
        "拿到候选后确认素材权利，核对帧率和帧数，再对比新旧两版。保留原声。") + '</p>'
    s += '<p class="hint">' + dual("No take produced, request submitted or live price obtained. Any paid work needs a separate quote and approval.",
        "尚未出片、提交任务或取得真实报价。付费制作另行询价与确认。") + '</p></section>'
    pg(out, "Opening brief" if hook else "Pickup brief", "开场拍摄单" if hook else "补拍单",
       lang, s, css=".notes>*,.sides>*{min-width:0}.mono{overflow-wrap:anywhere}.sides{gap:25px}")
