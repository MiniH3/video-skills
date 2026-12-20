"""An offline cut selector with separate counts for openings, controls and full edits."""
from __future__ import annotations
from .review import dual, h, heading, pg, pill
from .core import ratio, seconds


def hook_page(out, rec, language):
    control, versions = rec["control"], rec["versions"]
    total, full = rec["counts"], bool(control)
    fps = ratio(rec["fps"])
    n = rec["opening"][1]
    sec = seconds(n / fps)
    rows = []
    if control:
        extra = (dual("Included in the delivery", "计入完整片交付")
                 if control["delivered"] else dual("Reference only", "只作对照"))
        rows.append((control, dual("Original", "原版"), extra))
    for v in versions:
        rows.append((v, h(v["id"]), h(v["change"])))
    body = heading(dual("Opening study", "广告开头测试"), dual("Compare opening shots", "比较不同开头"),
                   h(rec["question"]))
    body += '<div class="totals">'
    for k, en, zh in (("new_openings","New openings","新开头"),
                      ("standalone_silent_openings","Silent clips","独立无声片段"),
                      ("full_videos","Full videos","完整视频"),
                      ("video_files","Video files to deliver","交付视频文件")):
        body += f'<div><b>{total[k]}</b>{dual(en,zh)}</div>'
    body += '</div><section class="panel theater"><div class="screen">'
    first = rows[0][0]
    body += (f'<video playsinline controls preload="none" id="screen" src="{h(first["view"])}" '
             f'poster="{h(first["poster"])}"></video><div class="row">'
             '<span id="selected" aria-live="polite"></span>'
             f'<span class="mono">{sec} s · {n} f</span></div><nav class="jump">'
             '<button id="restart" class="primary">' + dual("Replay", "重播") + '</button>')
    if full:
        body += '<button id="join">' + dual("Cut point", "接点") + '</button>'
        if rec["cta_start"] is not None:
            body += '<button id="cta">' + dual("Call to action", "行动提示") + '</button>'
    body += '</nav></div><div class="choices"><h2>' + dual("Select a version", "选择版本") + '</h2>'
    body += '<p class="meta">' + (dual("Switch at the current time or replay from the beginning.",
                                          "切换版本会留在当前时间，也可以从头重播。") if full else
                                   dual("Only silent opening clips are shown.", "这里只展示独立无声开头。")) + '</p>'
    data = []
    for i,(entry, name, detail) in enumerate(rows):
        body += (f'<button class="pick" data-index="{i}" aria-pressed="{"true" if i==0 else "false"}">'
                 f'<img src="{h(entry["poster"])}" alt="" loading="lazy">'
                 f'<span><strong>{name}</strong><small>{detail}</small></span>'
                 f'<span class="tick" aria-hidden="true">✓</span></button>')
        data.append({"poster":entry["poster"], "view":entry["view"]})
    body += '</div></section>'
    body += '<section class="panel stack"><h2>' + dual("What stays fixed", "每版都要保留") + '</h2>'
    body += '<p>' + h(" · ".join(rec["locks"])) + '</p>'
    if full:
        protected = rec["protected"][1]-n
        body += '<div class="group">' + pill(
            f"{protected} protected frames in every edit", f"每个新版本保留 {protected} 帧正文")
        body += (pill("Source sound checked", "原片声音已核") if rec.get("audio")
                 else pill("Silent source", "原片无声")) + '</div>'
        body += '<p class="meta">' + dual(
            "Only the lossless masters were verified. The web players use compressed copies. Check the cut, claims and captions yourself.",
            "逐帧校验针对无损母版。网页播放的是压缩副本，请另核接点、承诺与字幕。") + '</p>'
    else:
        body += '<p class="meta">' + dual("No full edits or source sound were exported.",
                                          "没有输出完整成片或原声音轨。") + '</p>'
    if rec["source_captions"]:
        body += ('<a href="source.srt" download>' +
                 dual("One shared caption file", "全组共用一份原字幕") + '</a>')
    body += ('</section><section class="panel stack"><div class="row"><h2>' +
             dual("Delivery list", "交付清单") + '</h2><nav><a href="delivery.csv" download>CSV</a>'
             '<a href="series.json">JSON</a></nav></div><p class="meta">' +
             dual("Only the listed video files count. Viewing copies and comparison pages are excluded.",
                  "只统计清单内的视频文件。播放副本和比较页不计入交付。") + '</p>')
    for entry, name, _ in rows:
        if entry is control and not entry["delivered"]:
            continue
        body += '<div class="delivery row"><strong>' + name + '</strong><nav>'
        if entry is control:
            body += '<a href="control/master.mkv" download="00-control.mkv">' + dual(
                "Original master", "原版母版") + '</a>'
        else:
            tag = h(entry["id"])
            if "opening" in entry:
                body += (f'<a href="{h(entry["opening"])}" download="{tag}-silent.mkv">' +
                         dual("Silent opener", "无声开头") + '</a>')
            if "edit" in entry:
                body += (f'<a href="{h(entry["edit"])}" download="{tag}-full.mkv">' +
                         dual("Full master", "完整母版") + '</a>')
            if "review" in entry:
                body += (f'<a href="{h(entry["review"])}">' +
                         dual("Compare with original", "与原版对照") + '</a>')
        body += '</nav></div>'
    body += ('</section><p class="hint">' + dual(
        "Creative review only. No placement or spend. No retention or conversion data.",
        "只供创意审片。没有发布、投放，也没有留存或转化数据。") + '</p>')
    pg(out, "Opening study", "广告开头对照", language, body, css=STYLE, script=SCRIPT,
       payload={"items":data, "join":sec,
                "cta":None if rec["cta_start"] is None else seconds(rec["cta_start"]/fps)})


STYLE = """
.totals{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-bottom:18px}
.totals>div{background:#e5ece5;padding:14px 19px;border-radius:11px;
 display:flex;align-items:center;gap:12px;font-size:.88rem}
.totals b{font:600 1.6rem/1.2 var(--mono);color:#194a46}
.theater{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(16px,4vw,50px)}
.screen,.choices{min-width:0}.screen{align-self:start;position:sticky;top:14px}
#screen{height:min(58vh,560px);max-height:none;object-fit:contain;background:#12262a}
.screen>.row{margin-top:8px;min-height:28px}.jump{margin-top:13px}
.choices h2{margin-top:0}.choices p{margin:6px 0 18px}
.pick{width:100%;display:grid;grid-template-columns:58px minmax(0,1fr) 22px;text-align:left;
 padding:9px;gap:14px;margin-top:9px;border-radius:12px}
.pick img{width:100%;height:82px;object-fit:cover;border-radius:6px}
.pick[aria-pressed=true]{border-color:var(--sea);background:#e9f3ed;box-shadow:0 0 0 1px var(--sea)}
.tick{border:1px solid #97aba7;text-align:center;font-size:14px;border-radius:50%;
 width:22px;height:22px;line-height:20px;color:transparent}
.pick[aria-pressed=true] .tick{background:var(--sea);border-color:var(--sea);color:white}
.pick small{display:block;margin-top:7px;font-weight:400;line-height:1.45}
.pick strong,#selected{font-weight:680;font-size:1rem}
.delivery{border-top:1px solid var(--line);padding-top:14px}.delivery nav{gap:16px}
@media(max-width:790px){
 .totals{grid-template-columns:repeat(2,1fr);gap:7px}.totals>div{padding:9px;gap:9px;font-size:.8rem}
 .theater{grid-template-columns:minmax(0,1fr)}.screen{position:static}
 #screen{height:min(50vh,490px)}.jump button{padding:8px 9px;font-size:.85rem}
 .pick{grid-template-columns:42px minmax(0,1fr) 22px;gap:12px}.pick img{height:64px}
 .delivery nav{gap:10px 16px}
}
"""

SCRIPT = """
const video=$("screen"),buttons=[...document.querySelectorAll(".pick")];
let selected=0, seq=0, carry=0;
const name=()=>{$("selected").textContent=buttons[selected].querySelector("strong").innerText};
name();
document.addEventListener("localechange",name);
function seek(t) {
 const ticket=++seq;
 carry=t;
 function go(){
   if(ticket!==seq)return;
   video.currentTime=Math.max(0,Math.min(t,video.duration || 0));
 }
 if(video.readyState>=1)go();
 else{video.addEventListener("loadedmetadata",go,{once:true});video.load()}
}
buttons.forEach((button,i)=>button.onclick=()=>{
 if(i===selected)return;
 const wasPlaying=!video.paused&&!video.ended;
 const t=video.ended?0:video.readyState>=1?video.currentTime:carry;
 video.pause();
 selected=i;
 buttons.forEach((b,j)=>b.setAttribute("aria-pressed",String(i===j)));
 name();
 video.poster=data.items[i].poster;
 video.src=data.items[i].view;
 seek(t);
 if(wasPlaying)video.play().catch(()=>{});
 if(matchMedia("(max-width:790px)").matches){
   const r=video.getBoundingClientRect();
   if(r.top<0||r.bottom>innerHeight)video.scrollIntoView({block:"center"});
 }
});
$("restart").onclick=()=>{seek(0);video.play().catch(()=>{})};
if($("join"))$("join").onclick=()=>{video.pause();seek(Number(data.join))};
if($("cta"))$("cta").onclick=()=>{video.pause();seek(Number(data.cta))};
"""
