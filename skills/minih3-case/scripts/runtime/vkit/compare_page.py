"""Human review for local evidence, with explicit quality and use decisions."""
from .review import dual, frame_figure, h, heading, pg, pill
from .core import ratio, seconds

LABELS = {
    "quantity": ("One product, correct number of parts", "商品数量和部件数量正确"),
    "outline": ("Outline and proportions still match", "轮廓和比例一致"),
    "color": ("Colors agree under comparable lighting", "同类光线下颜色一致"),
    "lettering": ("Lettering and markings remain legible", "刻字和标识清楚，没有变形"),
    "crop": ("The frame keeps all protected details", "需保留的细节均在画面以内"),
    "entry": ("Incoming movement matches", "进入镜头的动作接得上"),
    "exit": ("Outgoing action matches the next shot", "结束动作与下一镜相连"),
    "continuity": ("Props, eyelines and direction are consistent", "道具、视线和方向连贯"),
    "dialogue": ("Dialogue and lip sync checked or absent", "已核对白和口型，或原片无对白"),
    "subtitles": ("Caption text and timing checked or absent", "已核字幕文字与时间，或原片无字幕"),
    "promise": ("The opening makes no unsupported claim", "新开头没有新增无依据的承诺"),
    "body": ("The same demonstration follows both openings", "两版保留同一段演示"),
    "audio": ("Sound and timing match", "声音和时间对齐"),
    "cta": ("The final call to action is identical", "结尾行动提示一致"),
    "rhythm": ("The intended beats land at the right time", "节拍落点符合预期"),
    "identity": ("Subject and setting match the new brief", "主体和场景符合新任务"),
    "transitions": ("The handoffs between shots work", "各处转场自然"),
    "sound": ("Sound checked or intentionally absent", "声音已核，或明确为无声片"),
    "appearance": ("Visual details checked", "画面细节已核"),
    "timing": ("Timing checked", "时序已核"),
}
TITLES = {"product": ("Product check", "商品一镜复核"), "retake": ("Check the retake", "补拍衔接复核"),
          "hook": ("Two openings, one body", "两个开头，同一段正文"),
          "remake": ("Review the remake", "复刻镜头复核"), "generic": ("Compare versions", "版本对照")}


def select(key, value, options):
    # One shared value per language. Native menus cannot hide individual text spans.
    attrs = f'id="{key}"'
    body = "".join(f'<option value="{k}"{" selected" if k==value else ""} '
                   f'data-en="{h(en)}" data-zh="{h(zh)}">{h(en)}</option>' for k, en, zh in options)
    return f'<select {attrs}>{body}</select>'


def comparison_page(out, rec, choice, players, language):
    a, b = rec["original"], rec["candidate"]
    title = TITLES[rec["purpose"]]
    intro = dual("Check the originals and the evidence frames. Record quality and use separately.",
                 "对照原件和证据帧，分开记录是否合格、是否采用。")
    body = [heading(dual("A / B review", "A / B 对照"), dual(*title), intro)]
    proof = rec.get("proof")
    assembly = rec.get("assembly")
    if players:
        aspect = "tall" if b["height"] > b["width"] else "wide"
        body.append(f'<section class="panel stack"><div class="compare players {aspect}">')
        if len(players) == 1 and a["kind"] == "image":
            body.append(frame_figure(0, a, "original", dual("A · Reference", "A · 原图")))
        for i, player in enumerate(players):
            label = dual("A · Original", "A · 原版") if not i and len(players) > 1 else dual("B · Candidate", "B · 候选版")
            folder = "original" if i == 0 and len(players) > 1 else "candidate"
            indices = rec[folder + "_frames"]
            if rec.get("scope"):
                a0, b0 = rec["scope"]
                position = min(indices, key=lambda x: abs(2*x - (a0+b0-1)))
            else:
                position = indices[len(indices) // 2]
            poster = f"{folder}/frame-{position:07d}.png"
            body.append(f'<figure><video id="video{i}" controls playsinline preload="none" '
                        f'poster="{h(poster)}" src="{h(player["file"])}"></video>'
                        f'<figcaption>{label} · <span class="mono" id="pos{i}">'
                        f'{dual("Poster", "封面")} F{position}</span></figcaption></figure>')
        body.append('</div>')
        if len(players) == 2:
            body.append('<div class="controls nonprint"><button id="both" class="primary">' +
                        dual("Replay both", "两版一起重放") + '</button><button id="pause">' +
                        dual("Pause and align", "暂停对齐") + '</button>'
                        '<button id="prev-frame">' + dual("Previous frame", "前一帧") + '</button>'
                        '<button id="next-frame">' + dual("Next frame", "后一帧") + '</button>')
            if proof:
                x, y = proof["scope"]
                for pos, label in ((x, dual("First join", "进入接点")), (y, dual("Second join", "离开接点"))):
                    if 0 < pos < a["count"]:
                        body.append(f'<button data-join="{seconds(pos / ratio(a["fps"]))}">{label}</button>')
            body.append('</div><p class="meta" id="playback">' +
                        dual("Compressed previews. Only A plays sound during paired replay. Frame numbers are approximate. Use the stills for exact checks.",
                             "两版同播时只播放 A 的声音。压缩预览的帧号为估算值，逐帧核对请看下方证据图。") + '</p>')
        body.append('</section>')
    if assembly:
        rows = assembly["timeline"]
        new = sum(r["action"]=="replace" for r in rows)
        kept = sum(r["expected_frames"] for r in rows if r["action"]=="keep")
        body.append('<section class="panel stack"><div class="row"><h2>' +
                    dual("Shot assignments", "逐镜核对") + '</h2>' +
                    pill(f"{new} replacements", f"替换 {new} 镜") + '</div>')
        body.append('<p>' + dual(f"The master matches all {len(rows)} assignments, including {kept} retained frames.",
                                 f"母版与 {len(rows)} 镜的安排逐帧一致，其中保留原片 {kept} 帧。") + '</p>')
        audio = assembly["source_audio"]
        body.append('<p>' + (dual("No audio in either version", "两版均无声") if audio is None else
                       dual(f'PCM matches over {audio["samples_per_channel"]:,} samples per channel.',
                            f'每声道 {audio["samples_per_channel"]:,} 个采样的解码 PCM 一致。')) + '</p>')
        body.append('<p class="meta">' +
                    dual("Choose a span to replay from just before it. Check movement across both cuts.",
                         "选择任一镜，从进入前开始对照播放。请复查出入镜动作。") + '</p><nav>')
        for i,r in enumerate(rows,1):
            start,end = r["range"]
            label = dual("Keep", "保留") if r["action"]=="keep" else dual("Replace", "替换")
            body.append(f'<button data-join="{seconds(start / ratio(a["fps"]))}">'
                        f'{i:02d} · {label} <span class="mono">[{start}, {end})</span></button>')
        body.append('</nav><a href="conform.json">' + dual("Frame and sound record", "逐镜和声音记录") +
                    '</a></section>')
    if proof:
        n = proof["protected_total"]
        same = proof["protected_equal"]
        tag = pill("Scope verified", "范围已核") if proof["technical"] == "pass" else pill(
            "Technical rejection", "技术核验未通过", True)
        body.append('<section class="panel stack"><div class="row"><h2>' +
                    dual("Edit boundary", "修改范围") + '</h2>' + tag + '</div>')
        body.append('<div class="group"><strong class="mono">[' + h(proof["scope"][0]) + ', ' +
                    h(proof["scope"][1]) + ')</strong>' +
                    dual(f"{same}/{n} protected frames match", f"区间外 {same}/{n} 帧相同") + '</div>')
        if proof["source_audio"] is None and proof["result_audio"] is None:
            sound = dual("No audio track in either file", "两个文件都没有音轨")
        elif proof["same_audio"]:
            k = proof["source_audio"]["samples_per_channel"]
            sound = dual(f"PCM matches for all {k:,} presented samples per channel.",
                         f"播放范围内每声道 {k:,} 个采样的解码 PCM 一致。")
            tail = proof["source_audio"].get("excluded_tail_per_channel", 0)
            if tail:
                sound += " " + dual(f"The last AAC packet decoded {tail} extra samples per channel "
                                    "past the end of the source audio track. These were excluded.",
                                    f"原片 AAC 末包每声道多解出 {tail} 个采样，已按原音轨终点排除。")
        else:
            sound = dual("Audio differs", "声音不同")
        body.append('<p>' + sound + '</p>')
        if proof["issues"]:
            body.append('<p class="hint">' + h(", ".join(proof["issues"])) + '</p>')
        body.append('<p class="meta">' + dual("These checks apply to decoded master frames. Review visual continuity and timing yourself.",
                                               "核验对象是解码后的母版。动作连贯性和听感仍需人工看听。") + '</p></section>')
    if rec["notes"]:
        body.append('<section class="panel stack"><h2>' + dual("Review notes", "核对要点") + '</h2>')
        for v in rec["notes"].values():
            if isinstance(v, str):
                body.append('<p>' + h(v) + '</p>')
            elif isinstance(v, dict) and set(v) == {"en", "zh"}:
                body.append('<p>' + dual(v["en"], v["zh"]) + '</p>')
        body.append("</section>")
    body.append('<section class="panel stack"><h2>' + dual("Evidence frames", "逐帧对照") + '</h2>')
    left, right = rec["original_frames"], rec["candidate_frames"]
    if assembly:
        body.append('<p class="meta">' + dual("Stills show selected frames from up to eight replacements and their neighbors.",
                      "以下抽看最多八处替换及其相邻画面。") + '</p>')
        for j, k in zip(left,right):
            body.append(f'<h3>F{j}</h3><div class="compare">' +
                        frame_figure(j,a,"original","A") + frame_figure(k,b,"candidate","B") + '</div>')
    elif rec["scope"]:
        start, end = rec["scope"]
        for j, k in zip(left, right):
            if j == start - 1:
                text = dual("Before the change", "改动前一帧")
            elif j == end:
                text = dual("First protected frame after the edit", "改动后的第一帧")
            elif j >= end:
                text = dual("Protected ending", "保留的结尾")
            elif j == start:
                text = dual("First target frame", "目标首帧")
            elif j == end - 1:
                text = dual("Last target frame", "目标末帧")
            else:
                text = dual("Inside the edit", "改动区间内")
            body.append('<h3>' + text + '</h3><div class="compare">' +
                        frame_figure(j, a, "original", "A") + frame_figure(k, b, "candidate", "B") + '</div>')
    else:
        for label, media, frames, folder in (("A", a, left, "original"), ("B", b, right, "candidate")):
            cls = "frames" if len(frames) > 1 else "single"
            body.append(f'<div class="{cls}">' +
                        "".join(frame_figure(i, media, folder, label) for i in frames) + '</div>')
    body.append('</section><section class="panel stack"><h2>' + dual("Your decision", "人工复核") + '</h2>')
    for key in rec["checklist"]:
        body.append('<label class="test">' + dual(*LABELS[key]) + select("check-" + key, choice["checklist"].get(key, "pending"),
                    [("pending", "Pending", "待核"), ("pass", "Pass", "通过"), ("fail", "Fail", "不通过")]) + '</label>')
    body.append('<div class="grid"><label>' + dual("Quality", "质量") + select("quality", choice["quality"],
                [("pending", "Pending", "待核"), ("usable", "Usable", "合格"), ("reject", "Reject", "不合格")]) +
                '</label><label>' + dual("Use", "采用情况") + select("use", choice["use"],
                [("undecided", "Undecided", "待定"), ("selected", "Selected", "采用"),
                 ("discarded", "Discarded", "弃用")]) + '</label></div>')
    body.append('<label>' + dual("Reason or repair request", "原因或返工要求") +
                f'<textarea id="why" rows="3" maxlength="3000">{h(choice["reason"])}</textarea></label>'
                '<p class="meta error" role="status" id="issue"></p><nav><button class="primary" id="save">' +
                dual("Download decision", "下载复核决定") + '</button><a href="comparison.json">' +
                dual("Technical record", "技术记录") + '</a></nav></section>')
    css = (".players.tall img,.players.tall video{height:min(61vh,74vw,560px);max-height:none}"
           ".players.wide video,.players.wide img{aspect-ratio:16/9;height:auto;max-height:none}"
           "@media(max-width:620px){.players.wide{grid-template-columns:1fr}}"
           ".test{display:grid;grid-template-columns:1fr minmax(96px,24%);align-items:center;gap:10px}"
           ".test select{margin:0}")
    pg(out, *title, language, "".join(body), css=css, script=REVIEW_SCRIPT, payload={
        "initial": choice, "technical": rec["technical"], "keys": rec["checklist"], "assembly":bool(assembly),
        "clocks":[{"rate":float(ratio(m["fps"])),"count":m["count"]}
                  for m in ([a,b] if len(players)==2 else [b] if players else [])]})


REVIEW_SCRIPT = r"""
data.clocks.forEach(({rate,count},i)=>{
 const v=$("video"+i), display=$("pos"+i);
 const position=t=>{
   if(Number.isFinite(t))display.textContent="≈ F"+Math.min(count-1,Math.max(0,Math.floor(t*rate+.00001)));
 };
 if("requestVideoFrameCallback" in v){
   const tick=(clock,frame)=>{position(frame.mediaTime);v.requestVideoFrameCallback(tick)};
   v.requestVideoFrameCallback(tick)
 } else v.addEventListener("timeupdate",()=>position(v.currentTime));
 v.addEventListener("seeked",()=>position(v.currentTime));
});
function syncLabels(){
 document.querySelectorAll("option[data-en]").forEach(o=>o.textContent=tr(o.dataset.en,o.dataset.zh));
}
syncLabels();document.addEventListener("localechange",syncLabels);
function readForm(){
 const x={...data.initial,quality:$("quality").value,use:$("use").value,reason:$("why").value.trim(),checklist:{}};
 for(const k of data.keys)x.checklist[k]=$("check-"+k).value;
 return x
}
function validate(){
 const x=readForm();let msg="";
 if(x.quality==="usable"&&data.technical==="reject")
  msg=tr("Technical checks failed. A repair is needed.","技术核验未通过，需先返工。");
 else if(x.quality==="usable"&&Object.values(x.checklist).some(v=>v!=="pass"))
  msg=tr("Check every item before marking the shot usable.","请先核完每一项，才可判定合格。");
 else if(x.use==="selected"&&x.quality!=="usable")
  msg=tr("Only a usable shot can be selected.","只有合格的镜头才能采用。");
 else if(!x.reason&&(x.quality!=="pending"||x.use!=="undecided"))
  msg=tr("Give a reason for the decision.","请填写复核理由。");
 $("issue").textContent=msg;$("save").disabled=!!msg;return !msg;
}
document.addEventListener("input",validate);document.addEventListener("change",validate);
document.addEventListener("localechange",validate);validate();
$("save").onclick=()=>{if(validate())saveJSON("decision-"+data.initial.comparison.slice(7,15)+".json",readForm())};
if($("both")){
 const a=$("video0"),b=$("video1");
 const stop=()=>{a.pause();b.pause()};
 const play=async(t)=>{
  stop();a.currentTime=t;b.currentTime=t;b.muted=true;
  try{await Promise.all([a.play(),b.play()])}catch(e){
    stop();$("playback").textContent=tr("Use the individual video controls.","请用各自的播放器操作。")
  }
 };
 function align(step){
   stop();
   const {rate,count}=data.clocks[0];
   const frame=Math.max(0,Math.min(count-1,Math.floor(a.currentTime*rate+.00001)+step));
   // Seek inside the presentation interval instead of to a rounded boundary.
   for(const v of [a,b])v.currentTime=(frame+.25)/rate;
 }
 $("both").onclick=()=>play(0);
 $("pause").onclick=()=>align(0);
 $("prev-frame").onclick=()=>align(-1);
 $("next-frame").onclick=()=>align(1);
 document.querySelectorAll("[data-join]").forEach(el=>el.onclick=()=>{
   if(data.assembly)document.querySelector(".players").scrollIntoView({block:"center"});
   play(Math.max(0,Number(el.dataset.join)-.55))
 });
}
"""
