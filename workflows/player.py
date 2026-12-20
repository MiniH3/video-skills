"""A portable review page. The browser only reads a file selected on this device."""
from pathlib import Path

from vkit.review import dual, heading, pg


def player(out, entries, language, filename="index.html"):
    library = len(entries) > 1
    content = heading(dual("Edit notes", "剪辑核对"), dual("Review the timing", "核对时间线"),
                      dual("Pick a cue and check it against your edit. The timing sheets work without a video.",
                           "选一个时间点，对照成片看。没有视频也可以先读时间表。"))
    if library:
        content += '<div class="group pick"><label class="grow">' + dual("Choose a task", "选任务")
        content += '<select id="task"></select></label>'
        content += '<a id="case" class="button" target="_blank" rel="noopener noreferrer">' + dual(
            "Read on GitHub ↗", "去 GitHub 看做法 ↗") + '</a>'
        content += '<button id="copy">' + dual("Save sheet · CSV", "保存时间表 · CSV") + '</button></div>'
    content += '<div class="panel view"><section class="stack"><div class="row"><strong id="total"></strong>'
    content += '<span class="pill" id="match" hidden></span></div>'
    content += '<div id="segments" class="group"></div><label for="frame">' + dual("Planned frame", "计划帧号") + '</label>'
    content += '<input id="frame" type="range" min="0" step="1" value="0">'
    content += '<output id="at" for="frame"></output><h2 id="action"></h2><p id="test"></p>'
    content += '<div class="group"><button id="back">' + dual("Previous cue", "上个标记") + '</button>'
    content += '<button id="forward">' + dual("Next cue", "下个标记") + '</button></div></section>'
    content += '<section class="stack"><video controls muted playsinline preload="metadata" id="media" hidden></video>'
    content += '<label>' + dual("Optional · compare a local edit", "选填 · 对照本机成片")
    content += '<input type="file" id="file" accept="video/*"></label><p class="meta" id="duration" role="status"></p>'
    content += '<button id="release" hidden>' + dual("Remove video", "移除视频") + '</button>'
    content += '<p class="meta">' + dual(
        "Browser seeking is approximate. Use ffprobe and the frame tool for precise checks. No upload.",
        "浏览器只做近似定位。精确核对请用 ffprobe 和抽帧工具。文件不会上传。") + '</p></section></div>'
    content += '<section class="row pick"><div><h2>' + dual("Notes for this edit", "这次审片的批注")
    content += '</h2><p class="meta">' + dual(
        "Save your notes before closing. Reloading clears them.",
        "关闭前先保存。重新加载会清空批注。") + '</p></div>'
    content += '<button id="save" class="primary">' + dual("Save notes · JSON", "保存批注 · JSON")
    content += '</button></section><div class="grid" id="cards"></div>'
    if library:
        content += '<p class="meta">' + dual(
            "Worksheets by MiniH3 video-skills contributors. Original text licensed under",
            "时间表由 MiniH3 video-skills 贡献者编写。原创文字采用")
        content += ' <a href="https://creativecommons.org/licenses/by/4.0/" rel="noopener noreferrer" target="_blank">CC BY 4.0 ↗</a>'
        content += ' · <a href="https://github.com/MiniH3/video-skills/blob/main/RIGHTS.md" rel="noopener noreferrer" target="_blank">'
        content += dual("Attribution ↗", "署名 ↗") + '</a></p>'
    pg(Path(out), "Review the timing", "核对时间线", language, content, css=STYLE, script=SCRIPT,
       payload=entries, filename=filename)


STYLE = """
.view{display:grid;grid-template-columns:minmax(0,1.45fr) minmax(0,1fr);align-items:start;gap:26px}
section,.view>*,.grid>*{min-width:0}
#frame{width:100%;min-width:0;min-height:32px}
#at{display:block;font-size:.92rem;font-weight:650}
.grid{margin-block:20px;grid-template-columns:repeat(auto-fit,minmax(min(100%,243px),1fr))}
.pick{margin-bottom:20px;align-items:end}
#segments{gap:3px}
#segments button{min-width:34px;white-space:nowrap;padding:5px 0}
#segments button[aria-pressed=true]{color:white;background:var(--sea)}
#media{max-height:322px}
#cards .panel{margin-bottom:0;display:flex;flex-direction:column}
#cards h3{line-height:1.33}
#cards label{margin-top:auto;padding-top:16px}
#cards .flag{font-size:.86rem}
@media(max-width:730px){.view{display:flex;flex-direction:column;gap:22px}
 .view section{width:100%}.pick .grow{flex-basis:100%}#media{max-height:245px}}
"""

SCRIPT = r"""
const slider=$("frame"),video=$("media"),state=new Map(),known=["pending","keep","revise"];
let active=0,url="",status="empty",cursor=-1;
const node=(name,text)=>{const e=document.createElement(name);e.textContent=text;return e};
const current=()=>data[active],rows=()=>current().rows,rate=()=>current().rate;
const count=()=>rows()[rows().length-1].end_exclusive;
const action=r=>tr(r.action_en,r.action_zh),check=r=>tr(r.check_en,r.check_zh);
function notes(){
  if(!state.has(active))state.set(active,rows().map(r=>({id:r.id,start:r.start,
    end_exclusive:r.end_exclusive,decision:"pending",note:""})));
  return state.get(active);
}
function details(){
  $("duration").textContent=({
    empty:tr("You can also review the plan on its own.","可以只核对计划。"),
    loading:tr("Opening the selected file…","正在打开所选文件…"),
    bad:tr("The browser cannot read this file. Try another local video.","浏览器无法读取此文件，请换一条本地视频。"),
    ready:tr("File ","文件 ")+video.duration.toFixed(3)+" s · "+tr("Plan ","计划 ")+(count()/rate()).toFixed(3)+" s"
  })[status];
}
function paint(){
  const frame=Number(slider.value);
  const i=rows().findIndex(r=>r.start<=frame&&frame<r.end_exclusive),r=rows()[i];
  $("at").textContent=r.id+" · F"+frame+" · "+(frame/rate()).toFixed(3)+" s · "+
    r.source+(r.source_in===""?"":" F"+(r.source_in+frame-r.start));
  slider.setAttribute("aria-valuetext",$("at").textContent);
  if(i!==cursor){
    cursor=i;$("action").textContent=action(r);$("test").textContent=check(r);
    for(const b of $("segments").children)b.setAttribute("aria-pressed",String(Number(b.dataset.idx)===i));
  }
  $("back").disabled=frame===0;$("forward").disabled=i===rows().length-1;
}
function jump(f){
  slider.value=String(f);
  if(status==="ready"){
    video.pause();
    video.currentTime=Math.min((Number(slider.value)+0.5)/rate(),video.duration);
  }
  paint();
}
function match(){
  const m=current().media,e=$("match");
  e.hidden=!m;
  if(!m)return;
  const n=m.offset_frames;
  e.className=n===0?"pill":"warn";
  e.textContent=tr("CLI check · ","命令行核对 · ")+(n===null?tr("Different clock","时基不同"):
    n===0?tr("Same length","等长"):tr("Difference ","相差 ")+(n>0?"+":"")+n+tr(" frames"," 帧"));
}
function draw(){
  if($("task")){
    $("task").replaceChildren(...data.map((entry,i)=>{
      const option=node("option",entry.id+" · "+tr(entry.en,entry.zh));option.value=i;return option;
    }));
    $("task").value=String(active);
    $("case").href="https://github.com/MiniH3/video-skills/blob/main/workflows/"+
      current().link+tr("","#中文");
  }
  $("total").textContent=current().fps.replace(/\/1$/,"")+" fps · "+count()+" f · "+(count()/rate()).toFixed(3)+" s";
  cursor=-1;slider.max=String(count()-1);match();
  $("segments").replaceChildren();$("cards").replaceChildren();
  rows().forEach((r,i)=>{
    const width=r.end_exclusive-r.start;
    const btn=node("button",r.id);
    btn.dataset.idx=i;btn.style.flex=String(width);btn.onclick=()=>jump(r.start);
    btn.setAttribute("aria-label",r.id+" "+action(r));$("segments").append(btn);
    const card=node("section","");card.className="panel stack";
    const head=node("div","");head.className="row";
    const at=node("button","F"+r.start+" – F"+(r.end_exclusive-1));
    at.dataset.pos=r.start;at.onclick=()=>{jump(r.start);slider.focus()};
    head.append(node("strong",r.id),at);
    const note=notes()[i],label=node("label",tr("Decision","判断"));
    const select=node("select","");select.className="flag";
    [tr("To check","待核"),tr("Keep","留用"),tr("Revise","重做")].forEach((text,k)=>{
      const o=node("option",text);o.value=known[k];select.append(o);
    });
    select.value=note.decision;select.onchange=()=>note.decision=select.value;label.append(select);
    const field=node("textarea","");field.maxLength=1200;field.rows=2;field.value=note.note;
    field.setAttribute("aria-label",r.id+" "+tr("Review notes","审片批注"));
    field.placeholder=tr("What needs to change?","具体需要改哪里？");
    field.oninput=()=>note.note=field.value;
    card.append(head,node("h3",action(r)),node("p",check(r)),
      node("small",r.source+(r.source_in===""?"":" ["+r.source_in+", "+(r.source_in+width)+")")),
      label,field);
    $("cards").append(card);
  });
  paint();details();
}
function clearFile(reset=true){
  status="empty";video.pause();video.removeAttribute("src");video.load();
  if(url)URL.revokeObjectURL(url);url="";
  if(reset)$("file").value="";video.hidden=true;$("release").hidden=true;details();
}
slider.oninput=()=>jump(slider.value);
$("back").onclick=()=>{const r=rows().filter(k=>k.start<Number(slider.value)).pop();if(r)jump(r.start)};
$("forward").onclick=()=>{const r=rows().find(k=>k.start>Number(slider.value));if(r)jump(r.start)};
$("file").onchange=()=>{
  const file=$("file").files[0];if(!file)return;
  clearFile(false);status="loading";url=URL.createObjectURL(file);
  video.src=url;video.hidden=false;$("release").hidden=false;details();
};
$("release").onclick=()=>clearFile();
video.onloadedmetadata=()=>{
  if(!url||video.currentSrc!==url)return;
  status=Number.isFinite(video.duration)&&video.duration>0&&video.videoWidth>0?"ready":"bad";
  details();if(status==="ready")jump(slider.value);
};
video.onerror=()=>{if(url){status="bad";details()}};
video.ontimeupdate=()=>{
  if(status!=="ready"||video.paused||video.seeking)return;
  slider.value=String(Math.min(count()-1,Math.floor(video.currentTime*rate())));paint();
};
$("save").onclick=()=>saveJSON("edit-"+current().id+".json",
   {task:current().id,fps:current().fps,language:locale(),notes:notes()});
if($("task")){
  $("task").onchange=()=>{
    active=Number($("task").value);clearFile();slider.value="0";draw();
  };
  $("copy").onclick=()=>{
    const csv=new Blob([current().sheet],{type:"text/csv;charset=utf-8"});
    const link=document.createElement("a"),address=URL.createObjectURL(csv);
    link.href=address;link.download=current().id+".csv";document.body.append(link);
    link.click();link.remove();setTimeout(()=>URL.revokeObjectURL(address),1500);
  };
}
document.addEventListener("localechange",draw);draw();
"""
