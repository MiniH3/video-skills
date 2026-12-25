"""Self-contained local review sheets. Escaped annotations, local media, no analytics."""
from __future__ import annotations

from html import escape
import json
from pathlib import Path

from .core import ratio, seconds, write_text

STYLE = """
:root{
 color-scheme:light;--paper:#f6f5f0;--card:#fffefa;--ink:#102f34;--dim:#506769;
 --line:#d4dcd8;--sea:#0b6159;--pale:#dfece5;--orange:#c64c22;--amber:#ffefd8;
 --mono:ui-monospace,"SFMono-Regular",Consolas,monospace;
}
*{box-sizing:border-box}
html[lang="zh"] [data-l="en"],html[lang="en"] [data-l="zh"],[hidden]{display:none!important}
html{font:16px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC",sans-serif;
 color:var(--ink);background:var(--paper);scroll-padding:1.2rem}
body,h1,h2,h3,p,figure,ul,ol{margin:0}
body{overflow-wrap:anywhere}
main,.bar,footer{max-width:1140px;padding:0 clamp(16px,4vw,54px);margin:auto}
.bar{display:flex;align-items:center;justify-content:space-between;padding-block:22px;
 font-size:.86rem;font-weight:600}
.brand{display:flex;align-items:center;gap:.7rem;letter-spacing:-.018em}
.mark{height:25px;width:24px;position:relative;display:inline-block;
 border-radius:4px;background:var(--ink);overflow:hidden;transform:rotate(-7deg)}
.mark:after{content:"";position:absolute;border-style:solid;border-width:7px 0 7px 10px;
 border-color:transparent transparent transparent #fbaf66;left:8px;top:5px}
nav{display:flex;flex-wrap:wrap;align-items:center;gap:10px;font-size:.89rem}
.eyebrow,small,.meta{color:var(--dim);font-size:.86rem;font-weight:500}
.mono,time,code,output{font-family:var(--mono);font-variant-numeric:tabular-nums}
.code,code{background:#e8ede8;padding:.2em .42em;font-size:.88em;border-radius:4px}
h1,h2,h3{font-weight:680;line-height:1.24;letter-spacing:-.035em}
h1{font-size:clamp(1.95rem,5vw,3.35rem);margin:8px 0 14px}
h2{font-size:clamp(1.25rem,3vw,1.66rem)}
h3{font-size:1.06rem}
h1:lang(zh),h2:lang(zh),h3:lang(zh){letter-spacing:0}
.lead{max-width:68ch;color:var(--dim);font-size:1.02rem;line-height:1.7}
.head{border-top:1px solid var(--line);padding:30px 0 24px}
.shelf,.row,.controls,.group{display:flex;align-items:center;gap:12px;flex-wrap:wrap}
.row{justify-content:space-between}.controls{margin-top:16px}
.kicker{font:650 .78rem/1.35 var(--mono);letter-spacing:.09em;text-transform:uppercase;color:var(--sea)}
.grow{flex:1;min-width:min(240px,100%)}
.panel{border:1px solid var(--line);border-radius:15px;background:var(--card);padding:clamp(14px,2.8vw,26px);margin-bottom:18px}
.panel>:first-child{margin-top:0}.panel>:last-child{margin-bottom:0}
.stack>*+*{margin-top:14px}.airy>*+*{margin-top:23px}
.pill,.warn{display:inline-flex;align-items:center;gap:.4rem;border-radius:6px;line-height:1.4;
 font-size:.82rem;font-weight:600;padding:5px 9px;background:var(--pale);color:#195b4c}
.warn{color:#893912;background:var(--amber)}
a{color:var(--sea);text-underline-offset:3px;text-decoration-thickness:1px}
button,.button,input[type=file]::file-selector-button{
 font:600 .9rem/1.25 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;
 border:1px solid var(--line);border-radius:8px;cursor:pointer;background:white;color:var(--ink);
 display:inline-flex;align-items:center;justify-content:center;min-height:42px;padding:9px 14px;
 text-decoration:none;text-align:center;max-width:100%}
button:hover,a.button:hover{border-color:var(--sea);background:var(--pale)}
.primary,.primary:hover{background:var(--sea);color:#fff;border-color:var(--sea)}
.primary:hover{background:#094e47}
button:disabled{cursor:default;opacity:.5}
button:focus-visible,a:focus-visible,input:focus-visible,textarea:focus-visible,
select:focus-visible,summary:focus-visible{outline:3px solid #c57443;outline-offset:3px}
input,textarea,select{font:inherit;color:var(--ink);border:1px solid #bdc9c5;background:#fff;
 padding:9px 11px;width:100%;border-radius:7px;min-width:0}
input[type=file]{padding:5px}
input[type=checkbox]{width:19px;height:19px;accent-color:var(--sea);flex-shrink:0}
input[type=range]{accent-color:var(--sea);padding:0}
label{display:block;font-size:.9rem;font-weight:600}label :is(textarea,input:not([type=checkbox]),select){display:block;margin-top:6px;font-weight:400}
textarea{resize:vertical;min-height:75px}
summary{cursor:pointer;color:var(--sea);font-weight:600}
details[open]>summary{margin-bottom:14px}
ul,ol{padding-inline-start:1.24em}
.grid,.notes,.frames,.compare,.preview-grid{display:grid;gap:15px;grid-template-columns:repeat(2,minmax(0,1fr))}
.frames{grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.frames.pair{grid-template-columns:repeat(2,minmax(0,1fr))}
figure{min-width:0}
img,video{display:block;max-width:100%;height:auto;width:100%;border-radius:8px;
 background:#142f32;object-fit:contain}
video{max-height:72vh;background:#0f2328}
img.portrait{max-height:388px}img.wide{max-height:265px}
figcaption{font-size:.82rem;color:var(--dim);margin-top:6px;font-variant-numeric:tabular-nums}
.shot{border-top:3px solid var(--sea)}
.shot:target{border-color:var(--orange)}
.lane{display:flex;width:100%;overflow-x:auto;gap:4px;align-items:stretch;padding:2px}
.lane a{background:#d6e9e4;color:#154b42;border-radius:5px;min-width:46px;padding:9px 5px;
 text-decoration:none;text-align:center;font:600 .86rem/1.4 var(--mono)}
.lane a:nth-child(even){background:#bbdcd5}
.lane a:hover{background:var(--ink);color:white}
.lane a{padding:0 0 7px;min-width:90px;overflow:hidden}
.lane a .strip{width:100%;display:grid;grid-template-columns:repeat(var(--count),minmax(0,1fr));gap:2px;
 border-radius:5px 5px 0 0;overflow:hidden;margin:0 0 6px;background:#142f32}
.lane img{border-radius:0;max-height:clamp(65px,15vw,175px);height:100%;object-fit:contain}
.lane.tall img{height:clamp(148px,27vw,228px);max-height:none}
.lane a:hover{color:#fff}
.lane a.retired{background:var(--amber);color:#893912;text-decoration:line-through}
.hint{border-inline-start:3px solid #dc8542;padding:9px 13px;color:#654024;background:#fff6e6}
.error{color:#982f13;font-weight:600}
.table-scroll{overflow:auto}
table{border-collapse:collapse;text-align:left;width:100%;font-size:.94rem}
td,th{vertical-align:top;padding:12px 14px 12px 0;border-bottom:1px solid var(--line)}
th{font-size:.84rem;color:var(--dim);font-weight:600}
footer{padding-block:18px 48px;font-size:.82rem;color:var(--dim)}
@media(max-width:660px){
 .bar{padding-block:15px}.head{padding-top:21px}
 .notes,.grid,.preview-grid{grid-template-columns:1fr}
 .frames,.compare{gap:7px}figcaption{font-size:.76rem}
 .notes{gap:11px}textarea{min-height:64px}
 input,textarea,select{font-size:16px}.group{gap:8px}
 .row{gap:9px}.panel{border-radius:11px}.pill,.warn{font-size:.8rem}
 .head .lead{font-size:.96rem}button,.button{min-height:44px}
}
@media print{body,html{background:white}.nonprint,button,video{display:none}
 .panel{break-inside:avoid}.frames img{max-height:230px}}
"""


def h(x):
    return escape(str(x), quote=True)


def dual(en, zh):
    return f'<span data-l="en">{h(en)}</span><span data-l="zh">{h(zh)}</span>'


def json_script(obj):
    return (json.dumps(obj, ensure_ascii=True, separators=(",", ":"), allow_nan=False)
            .replace("&", r"\u0026").replace("<", r"\u003c").replace(">", r"\u003e"))


def heading(kicker, title, lead):
    return (f'<header class="head"><div class="kicker">{kicker}</div>'
            f'<h1>{title}</h1><div class="lead">{lead}</div></header>')


def pill(en, zh, warn=False):
    return '<span class="' + ("warn" if warn else "pill") + '">' + dual(en, zh) + "</span>"


def pg(out, en, zh, language, body, *, css="", script="", payload=None, filename="index.html"):
    title = zh if language == "zh" else en
    lang_name = "English" if language == "zh" else "中文"
    # Only static markup is built by callers. User data enters via h(), dual() or json_script().
    html = f"""<!doctype html>
<html lang="{h(language)}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src 'self' data: blob: file:; style-src 'unsafe-inline'; script-src 'unsafe-inline'; media-src 'self' file: blob:; base-uri 'none'; form-action 'none'; connect-src 'none'; object-src 'none'">
<title>{h(title)} · Video Skills</title><style>{STYLE}{css}</style></head>
<body><div class="bar"><div class="brand"><i class="mark" aria-hidden="true"></i>Video Skills
<span class="meta">/ {dual('Local review','本地审阅')}</span></div>
<button type="button" id="lang">{lang_name}</button></div>
<main>{body}</main>
<footer>{dual('Local files only. No media is sent. Preserve original inputs and review the limits of each test.',
              '仅处理本地文件，不发送媒体。保留原件，逐项核对验证范围。')}</footer>
<script>
"use strict";
const $=id=>document.getElementById(id),locale=()=>document.documentElement.lang,
 tr=(en,zh)=>locale()==="zh"?zh:en, data={json_script(payload)};
const saveJSON=(name,obj)=>{{
 const url=URL.createObjectURL(new Blob([JSON.stringify(obj,null,2)+"\\n"],{{type:"application/json"}}));
 const link=document.createElement("a");link.href=url;link.download=name;
 document.body.append(link);link.click();link.remove();setTimeout(()=>URL.revokeObjectURL(url),1500);
}};
$("lang").addEventListener("click",()=>{{
 document.documentElement.lang=tr("zh","en");$("lang").textContent=tr("中文","English");
 document.title=tr({json_script(en)},{json_script(zh)})+" · Video Skills";
 document.dispatchEvent(new Event("localechange"));
}});
{script}
</script></body></html>"""
    write_text(Path(out) / filename, html)


def frame_figure(index, media, folder="frames", label=""):
    is_vertical = media["height"] > media["width"]
    filename = f"{folder}/frame-{index:07d}.png"
    hint = f"F{index:04d}"
    return (f'<figure><a href="{h(filename)}"><img class="{"portrait" if is_vertical else "wide"}" '
            f'src="{h(filename)}" alt="{hint}" loading="lazy"></a>'
            f'<figcaption>{label} <span class="mono">{hint}</span></figcaption></figure>')


def breakdown_page(out, table, media, proposals):
    from .shots import edit_template, NOTES
    cn = table["language"]
    rows = table["shots"]
    items = edit_template(table)
    count = media["count"]
    fps = (seconds(ratio(media["fps"]), 3) + " fps") if media["fps"] else "VFR"
    source = f'{media["width"]} × {media["height"]} · {fps} · {count} f'
    title = ("Review the cuts", "逐镜复核")
    intro = dual("Check each cut, separate what you saw from what you inferred, then export your changes.",
                 "核对剪点，分开记录事实与推测，再导出修改。")
    body = [heading(f'{dual("Shot sheet", "拉片镜表")} / R{table["revision"]:02d}', dual(*title), intro)]
    if table["description"]:
        body.append('<p class="lead" style="margin-bottom:16px">' + h(table["description"]) + "</p>")
    status = (pill("Cuts confirmed", "剪点已核") if table["confirmed_cuts"] else
              pill("Cut suggestions only", "剪点待核", True))
    body.append(f'<section class="panel stack"><div class="row"><strong class="mono">{source}</strong>{status}</div>')
    if proposals.get("import"):
        trace = proposals["import"]
        body.append('<p class="meta">' + dual(
            "Timing from VIDEO.md. No source annotations were copied.",
            "已读取 VIDEO.md 的时间。未导入上游标注。") + '</p>')
        if trace["fingerprint"] == "unverified":
            body.append('<p class="hint">' + dual("No primary file fingerprint. Confirm the clip by eye.",
                                                  "缺少原片指纹，请人工确认对应的是同一条片。") + '</p>')
        n = trace["adjusted"]
        if n:
            body.append('<p class="meta">' + dual(
                f"{n} end times snapped to a frame. Check the largest adjustment in proposals.json.",
                f"有 {n} 处结束时间对齐到画面帧。最大偏移见 proposals.json。") + '</p>')
    which = "tall" if media["width"] < media["height"] else "wide"
    body.append(f'<nav class="lane {which}" aria-label="Shots">')
    for r in rows:
        seq = r["frames"] if len(rows) == 1 else [r["frames"][len(r["frames"]) // 2]]
        imgs = "".join(f'<img src="frames/frame-{f:07d}.png" alt="" loading="lazy">' for f in seq)
        duration = seconds(ratio(r["time_out"]) - ratio(r["time_in"], positive=False), 2)
        body.append(f'<a id="bar-{r["number"]}" style="flex:1 0 90px" '
                    f'href="#shot-{r["number"]}"><span class="strip" style="--count:{len(seq)}">{imgs}</span>'
                    f'{r["number"]:02d} · {duration}s</a>')
    body.append('</nav><div class="meta">' +
                dual("Frame numbers start at zero. The end belongs to the next shot.",
                     "帧号从 0 起算，右端帧归下一镜。") + '</div>')
    body.append('<nav><a href="shots.csv" download>' + dual("Spreadsheet", "表格") + '</a> · '
                '<a href="shots.json">JSON</a> · <a href="videomd/VIDEO.md">VIDEO.md</a>')
    if (out / "cuts.otio").exists():
        body.append(' · <a href="cuts.otio">OTIO</a>')
    body.append('</nav></section>')
    if table["changes"]["retired"]:
        num = len(table["changes"]["retired"])
        body.append('<section class="panel stack"><h2>' + dual("Revised boundaries", "剪点变更") +
                    '</h2><p>' + dual(f"{num} previous intervals retired. Recheck notes and plans linked to them.",
                                      f"有 {num} 个原区间失效。请重看关联记录与计划。") + '</p>')
        current = {r["id"]:r["number"] for r in rows}
        if table["changes"]["retired_with_notes"]:
            body.append('<p class="hint">' + dual(
                "Notes on the retired intervals stay with the old sheet. Check these overlapping shots before rewriting.",
                "旧区间的标注留在旧版。请重看下列画面，再决定新镜需要写什么。") + '</p>')
        for key in table["changes"]["retired_with_notes"]:
            links = [f'<a href="#shot-{current[k]}">{dual("Shot","镜头")} {current[k]:02d}</a>'
                     for k in table["changes"]["overlaps"][key]]
            body.append('<nav><span class="mono">' + h(key) + '</span> → ' + " · ".join(links) + '</nav>')
        body.append('</section>')
    flagged = [c for c in proposals["candidates"] if c.get("review")]
    gradual = proposals.get("transitions", [])
    if proposals.get("cross_check"):
        detail = proposals["cross_check"]
        counts = " · ".join(f"{h(k)} {len(v)}" for k, v in detail["cuts"].items())
        body.append('<section class="panel stack"><h2>' + dual("Compare cut lists", "对照剪点") +
                    '</h2><p class="mono">' + counts + '</p><p>' +
                    dual("The draft uses review. Adaptive and Content provide a second look. They share a library. "
                         "Check the frames before you add or remove any cut.",
                         "草稿沿用基础复查结果。另两组剪点来自同一套 PySceneDetect 库，供补充判断。请核对帧图再增删剪点。") +
                    f'</p><small>PySceneDetect {h(detail["version"])} · ' +
                    dual(f'Minimum {detail["min_frames"]} frames', f'最短 {detail["min_frames"]} 帧') +
                    '</small></section>')
    if flagged or gradual:
        labels = {"possible_flash": dual("Possible flash", "疑似闪光"),
                  "brief_return": dual("Brief insert or flash", "短插镜或闪光"),
                  "detectors_disagree": dual("Different cut lists", "检测结果有分歧"),
                  "sustained_motion_or_fast_edit": dual("Fast motion or rapid cuts", "快速运动或密集剪辑")}
        body.append('<details class="panel"><summary>' + dual("Review ambiguous changes", "检查易混淆的变化") +
                    f' · {len(flagged)+len(gradual)}</summary><div class="grid">')
        for t in gradual:
            body.append('<div class="hint">' + dual("Possible gradual transition", "疑似渐变过渡") +
                        f' · [{t["start"]}, {t["end"]})</div>')
        for c in flagged:
            f = c["frame"]
            tag = dual("In draft", "已列入") if c["in_draft"] else dual("Outside draft", "暂未列入")
            sources = (" · " + dual("Suggested by ", "建议切入的检测方式为 ") +
                       h(" + ".join(c["suggested_by"]))) if c.get("suggested_by") else ""
            body.append('<div class="stack"><p>' + ' · '.join(labels[key] for key in c["review"]) +
                        f' · <span id="in-cut-{f}">' + tag + '</span>' + sources +
                        '</p><div class="frames pair">' + frame_figure(f-1, media) +
                        frame_figure(f, media) + f'</div><button data-toggle="{f}">' +
                        dual("Toggle cut", "切换剪点") + f' F{f}</button></div>')
        body.append('</div></details>')
    body.append('<details class="panel nonprint"><summary>' +
                dual("View your local original", "加载本地原片") + '</summary><div class="stack"><p class="meta">' +
                dual("Select the same source file for approximate seeking. Frame PNGs are the exact evidence.",
                     "选择同一份原片进行近似定位，精确画面以导出的帧图为准。") +
                '</p><input id="pick" type="file" accept="video/*,.mkv" aria-label="Local video">'
                '<p role="status" id="sourceMsg"></p><video controls playsinline id="monitor" hidden></video>'
                '<div id="locator" hidden><label>' + dual("Frame", "定位帧") +
                f' <output id="frameNum">0</output><input type="range" min="0" max="{count-1}" value="0" id="seek"></label>'
                '<div class="controls"><button data-step="-1">−1</button><button data-step="1">+1</button>'
                '<button id="toggleHere">' + dual("Toggle cut here", "在这里切换剪点") +
                '</button></div></div></div></details>')
    body.append('<section class="panel stack nonprint" id="changes"><h2>' +
                dual("Edit this sheet", "修改镜表") + '</h2><label>' +
                dual("Cut frames, separated by commas", "用逗号分隔剪点帧号") +
                f'<input id="cuts" autocomplete="off" value="{", ".join(map(str, items["cuts"]))}"></label>'
                '<p id="diagnostic" role="status" class="meta"></p>'
                '<div class="group"><button id="reset">' + dual("Restore cuts", "恢复原剪点") +
                '</button><label class="group"><input type="checkbox" id="confirmed">' +
                dual("I have reviewed these cuts", "我已核对这些剪点") + '</label></div>'
                '<div class="row"><button class="primary" id="export">' +
                dual("Download edits", "下载修改记录") + '</button>'
                '<a href="#shot-1">' + dual("Annotate shots", "逐镜标注") +
                '</a></div><p class="meta">' +
                dual("Use the downloaded JSON with the previous shot sheet. Changed ranges get fresh IDs and blank notes.",
                     "将下载的 JSON 与上版镜表一并交回。范围改变的镜头会获得新编号，原标注留在旧版。") +
                '</p></section>')
    labels = [("What you see", "画面事实"), ("What you infer", "推测与依据"), ("Sound", "声音"),
              ("Framing and movement", "景别与运动"), ("Why this shot matters", "这一镜的作用")]
    for r in rows:
        n = r["number"]
        a, b = r["start"], r["end"]
        t0, t1 = seconds(ratio(r["time_in"], positive=False)), seconds(ratio(r["time_out"]))
        body.append(f'<section class="panel stack shot" id="shot-{n}"><div class="row"><div>'
                    f'<h2>{dual("Shot","镜头")} {n:02d}</h2><small class="mono">{t0} – {t1} s · [{a}, {b})</small>'
                    f'</div><div class="group"><button data-jump="{a}" hidden>{dual("Seek","定位")}</button>'
                    f'<span id="state-{n}" class="warn" hidden>{dual("Range changed","范围已改")}</span></div></div>')
        body.append('<div class="frames">')
        for i in r["frames"]:
            body.append(frame_figure(i, media))
        body.append('</div><div class="notes">')
        for k, label in zip(NOTES, labels):
            body.append('<label>' + dual(*label) +
                        f'<textarea rows="2" maxlength="1200" data-note="{k}" data-index="{n-1}">{h(r[k])}</textarea></label>')
        body.append('</div><div class="row"><small class="mono">' + h(r["id"]) +
                    '</small><a href="#changes">' + dual("Review edits ↑", "返回修改记录 ↑") +
                    '</a></div></section>')
    pg(out, *title, cn, "".join(body), script=CUT_SCRIPT, payload={
        "edits": items, "count": count, "hash": media["asset"], "bytes": media["bytes"],
        "times": media["pts"] if media["cadence"] == "vfr" else None,
        "base": media["time_base"], "fps": media.get("fps")})

CUT_SCRIPT = r"""
const ranges=[0,...data.edits.cuts,data.count], fields=Array.from(document.querySelectorAll("[data-note]"));
const parseCuts=()=>{
 const text=$("cuts").value.trim().replace(/，/g,",");
 if(!text) return [];
 const parts=text.split(",").map(s=>s.trim());
 if(parts.some(x=>!/^[1-9][0-9]*$/.test(x))) return null;
 const values=parts.map(Number);
 return values.every((v,i)=>v<data.count && (!i||values[i-1]<v))?values:null;
};
const update=()=>{
 const values=parseCuts(), warning=$("diagnostic");
 document.querySelectorAll("[data-toggle]").forEach(b=>{
  const f=Number(b.dataset.toggle), on=values?.includes(f);
  b.disabled=!values;
  b.setAttribute("aria-pressed",String(Boolean(on)));
  $("in-cut-"+f).textContent=!values?tr("Check list","待核对"):
   on?tr("In draft","已列入"):tr("Outside draft","暂未列入");
  b.textContent=(on?tr("Remove cut","移除剪点"):tr("Add cut","加入剪点"))+" F"+f;
 });
 $("export").disabled=!values;
 warning.className=values?"meta":"error";
 if(!values){
  warning.textContent=tr("Use ascending whole numbers inside the clip. No duplicates or empty items.",
   "请按递增顺序填片内整数帧号，不能重复或留空。");
  return;
 }
 const current=[0,...values,data.count], next=new Map(current.map((x,i)=>[x,current[i+1]]));
 let stale=0;
 for(let i=0;i<ranges.length-1;i++){
  const removed=next.get(ranges[i])!==ranges[i+1];
  $("state-"+(i+1)).hidden=!removed;
  $("bar-"+(i+1)).classList.toggle("retired",removed);
  if(removed)stale++;
 }
 fields.forEach(t=>t.disabled=!$("state-"+(Number(t.dataset.index)+1)).hidden);
 warning.textContent=tr((values.length+1)+" shots · "+stale+" original ranges will retire on rebuild.",
  "新表共 "+(values.length+1)+" 镜，重建后 "+stale+" 个原区间将失效。");
};
const changed=()=>{$("confirmed").checked=false;update()};
$("cuts").addEventListener("input",changed);
document.addEventListener("localechange",update);
$("reset").addEventListener("click",()=>{$("cuts").value=data.edits.cuts.join(", ");changed()});
function toggleCut(frame){
 const a=parseCuts();
 if(!a||frame<=0||frame>=data.count){$("cuts").focus();return}
 $("cuts").value=(a.includes(frame)?a.filter(t=>t!==frame):[...a,frame].sort((l,r)=>l-r)).join(", ");
 changed();$("diagnostic").scrollIntoView({block:"nearest"});
}
document.querySelectorAll("[data-toggle]").forEach(b=>b.onclick=()=>toggleCut(Number(b.dataset.toggle)));
$("export").addEventListener("click",()=>{
 const cuts=parseCuts(); if(!cuts)return;
 const obj=JSON.parse(JSON.stringify(data.edits));obj.cuts=cuts;
 obj.confirm_cuts=$("confirmed").checked;
 fields.forEach(t=>obj.notes[Number(t.dataset.index)][t.dataset.note]=t.value.trim());
 saveJSON("edits-"+obj.basis.slice(7,15)+".json",obj);
});
const video=$("monitor"), seek=$("seek");
const number=s=>{const a=s.split("/").map(Number);return a[0]/a[1]};
const go=f=>{
 const k=Math.max(0,Math.min(data.count-1,f));seek.value=String(k);
 $("frameNum").textContent=String(k);video.pause();
 video.currentTime=data.times?data.times[k]*number(data.base):k/number(data.fps);
};
seek.oninput=()=>go(Number(seek.value));
video.ontimeupdate=()=>{
 if(video.paused)return;
 let k=data.times?data.times.findLastIndex(v=>v*number(data.base)<=video.currentTime):
    Math.floor(video.currentTime*number(data.fps));
 k=Math.max(0,Math.min(data.count-1,k));
 seek.value=String(k);$("frameNum").textContent=String(k);
};
$("toggleHere").onclick=()=>toggleCut(Number(seek.value));
document.querySelectorAll("[data-step]").forEach(b=>b.onclick=()=>go(Number(seek.value)+Number(b.dataset.step)));
const jump=Array.from(document.querySelectorAll("[data-jump]"));
jump.forEach(b=>b.onclick=()=>{video.closest("details").open=true;video.scrollIntoView({block:"center"});go(Number(b.dataset.jump))});
const enable=ok=>{jump.forEach(b=>b.hidden=!ok);$("locator").hidden=video.hidden=!ok};
let currentURL=null,attempt=0;
video.onerror=()=>{
 if(!currentURL)return;
 enable(false);
 $("sourceMsg").textContent=tr("The browser cannot play this file. Use the frame strip below.",
 "此浏览器无法播放这个文件，请查看下方抽帧。")
};
video.onloadedmetadata=()=>{enable(true);go(0)};
$("pick").onchange=async()=>{
 const token=++attempt;
 enable(false);video.pause();
 if(currentURL)URL.revokeObjectURL(currentURL);currentURL=null;
 video.removeAttribute("src");video.load();
 const file=$("pick").files[0]; if(!file)return;
 const warn=text=>{$("sourceMsg").textContent=text};
 const mismatch=()=>warn(tr("This is a different file. Choose the reviewed original.",
 "文件不同，请选择当时拉片所用的原片。"));
 if(file.size!==data.bytes){mismatch();return}
 if(!window.crypto?.subtle||file.size>268435456){
  warn(tr("Local fingerprinting is unavailable for this browser or size. Review the stills.",
          "当前浏览器或文件大小不便在本页核对指纹，请直接看抽帧。"));return
 }
 try{
  const digest=await crypto.subtle.digest("SHA-256",await file.arrayBuffer());
  const hex=Array.from(new Uint8Array(digest),v=>v.toString(16).padStart(2,"0")).join("");
  if(token!==attempt)return;
  if("sha256:"+hex!==data.hash){mismatch();return}
  warn(tr("Original file verified. Seeking accuracy depends on the browser.",
          "原片指纹一致。播放定位精度受浏览器影响。"));
  currentURL=URL.createObjectURL(file);video.src=currentURL;
 }catch(e){warn(tr("Could not verify the chosen file.","未能核验所选文件。"))}
};
update();
"""
