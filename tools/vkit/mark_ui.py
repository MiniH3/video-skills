"""Optional local motion labelling. Generate small exact display-frame stills, never upload a clip."""
from __future__ import annotations

from .core import ensure
from .media import extract_frames
from .review import dual as t, h, heading, pg


def make(out, src, rows, inputs, labels, language):
    ensure(inputs, "Assign a local replacement file before marking motion")
    paths = {}
    records = []
    for row in rows:
        if row["action"] != "replace":
            continue
        path, data = inputs[row["id"]]
        key = row["candidate"]
        if key not in paths:
            folder = f"motion-{len(paths)+1:03d}"
            extract_frames(path,data,range(data["count"]),out/folder,width=360)
            paths[key] = folder
        records.append({"shot":row["id"],"asset":key,"a":row["start"],"b":row["end"],"low":row["in"],
                        "count":data["count"],"folder":paths[key],"points":[]})
    if labels is not None:
        # Verified in landmarks.check before building this page.
        for item, take in zip(records,labels["takes"]):
            item["points"] = take["points"]
    payload = {"basis":src["digest"],"takes":records}
    body = heading(t("Remake · Frame labels","复刻 · 动作标记"),t("Find the contact frame","找准接触帧"),
                   t("Pick a frame in the full take. Set when that event should appear on the final timeline.",
                     "在未剪候选里找动作发生的那一帧，然后填写它在成片中的目标帧号。"))
    body += '<section class="panel action-frame"><div class="stack">'
    options = ''.join(f'<option value="{i}">{h(r["shot"])} · [{r["a"]}, {r["b"]})</option>'
                      for i,r in enumerate(records))
    body += f"""<label>{t("Shot on the new timeline","成片镜头")}<select id="slot">{options}</select></label>
<div id="peek"><img id="exact" alt=""><output id="badge" aria-live="polite"></output></div>
<div class="nav">
<button id="prev" aria-label="{h('−1')}">−1</button>
<input id="frame" type="range" min="0" value="0" aria-label="{h('Frame / 帧号')}">
<button id="next" aria-label="+1">+1</button></div>
<div id="mapped" class="meta"></div></div>
<div class="stack"><h2>{t("Add an event","标记一个动作")}</h2>
<p class="meta">{t("Number frames from zero. Check one frame before and after first contact.",
                     "帧号从 0 开始。确定首次接触时，前后各多看一帧。")}</p>
<label>{t("What happens in the chosen frame?","选中这一帧，发生了什么？")}
<input id="label" type="text" maxlength="150" autocomplete="off"></label>
<div class="twocol"><label>{t("Full take","未剪候选帧号")}
<input id="at" type="text" inputmode="numeric" autocomplete="off"></label>
<label>{t("Planned frame","成片目标帧号")}
<input id="target" type="text" inputmode="numeric" autocomplete="off"></label></div>
<label>{t("Allowed deviation in frames","允许偏差帧数")}
<input type="text" autocomplete="off" inputmode="numeric" value="0" id="margin"></label>
<div role="status" id="state" class="meta"></div><div class="group">
<button type="button" id="add" class="primary" disabled>{t("Add mark","加入标记")}</button>
<button type="button" id="cancel" hidden>{t("Cancel edit","取消修改")}</button></div>
<p class="meta">{t("No automatic motion recognition. The tool only checks the numbers you supply.",
                 "只核对所填帧号，不会自动识别角色动作。")}</p></div></section>
<section class="panel stack"><div class="row"><h2>{t("All marked takes","动作表")}</h2>
<output id="count"></output></div><div id="events"></div>
<p id="empty">{t("Mark a frame above to start.","在上方选帧添加标记。")}</p>
<div class="group"><button class="primary" id="save" disabled>{t("Save marks","保存动作表")}</button>
<a href="index.html">{t("Back to plan","回到方案")}</a></div>
<p class="meta">{t("Save before leaving. Use the download with --landmarks to verify the plan or a revised trim on the same takes.",
              "离开前请保存。用下载的文件配合 --landmarks 核对当前方案或相同素材调整后的入点。")}</p></section>"""
    pg(out,"Mark an action","标记动作",language,body,payload=payload,css=STYLE,script=JS,filename="motion.html")


STYLE = """
.action-frame{display:grid;grid-template-columns:1.05fr 1fr;gap:clamp(18px,3vw,36px)}
.action-frame>div{min-width:0}
#peek{position:relative;display:grid;place-items:center;background:#102f34;border-radius:10px;overflow:hidden;min-height:180px}
#peek img{max-height:46vh;width:auto;border-radius:0;max-width:100%;object-fit:contain}
#badge{position:absolute;top:12px;left:12px;padding:4px 8px;color:#fff;background:#072625da;border-radius:5px}
.nav{display:grid;align-items:center;gap:13px;grid-template-columns:auto 1fr auto}
.nav input{height:35px}
.twocol{display:grid;grid-template-columns:1fr 1fr;gap:13px}
#state{min-height:1.4em}
#events h3{margin-bottom:14px}
#events .row{border-bottom:1px solid var(--line);padding:10px 0}
#events .hint{margin:8px 0 18px}
#events .row>div{min-width:0}
#events .row p{font-size:.9rem;font-variant-numeric:tabular-nums}
#events article+article{margin-top:24px}
@media(max-width:700px){
 .action-frame{grid-template-columns:1fr}
 #peek img{max-height:37vh}
 .nav{gap:8px}
}
"""

JS = r"""
const num=s=>/^(0|[1-9][0-9]{0,8})$/.test(s)?Number(s):null;
const row=()=>data.takes[Number($("slot").value)];
let edit=-1, current=0, validImage=false;
const make=(tag,text,cls="")=>{const el=document.createElement(tag);el.textContent=text;el.className=cls;return el};
function project(item,pos){
 const mapped=pos+item.a-item.low;
 return mapped>=item.a&&mapped<item.b?mapped:null;
}
function show(){
 const r=row(), f=project(r,current);
 $("badge").textContent="F"+current;
 $("mapped").textContent=tr("Current trim","当前入选区间")+" ["+r.low+", "+(r.low+r.b-r.a)+") · "+
  (f===null?tr("Outside the edit","不在剪辑内"):tr("Output","成片")+" F"+f);
 $("prev").disabled=current===0;
 $("next").disabled=current+1===r.count;
}
function seek(n){
 const r=row();
 current=Math.min(r.count-1,Math.max(0,n));
 const src=r.folder+"/frame-"+String(current).padStart(7,"0")+".png";
 if($("exact").getAttribute("src")!==src){
   validImage=false;
   $("exact").style.visibility="hidden";
   $("exact").src=src;
   $("exact").alt="F"+current;
 }
 $("frame").max=r.count-1;
 $("frame").value=$("at").value=current;
 show();validate();
}
$("exact").onload=()=>{
 validImage=$("exact").complete&&$("exact").naturalWidth>0;
 $("exact").style.visibility=validImage?"visible":"hidden";
 validate();
};
$("exact").onerror=()=>{validImage=false;validate()};
function validate(){
 const r=row(), name=$("label").value.trim(), frame=num($("at").value),
       target=num($("target").value), margin=num($("margin").value);
 let error="";
 if(frame===null||frame!==current)error=tr("Select a valid frame from the full take.","请选择未剪候选内的有效帧。");
 else if(!validImage)error=tr("Check the local frame file.","请检查本地帧图。");
 else if(!name||/[\u0000-\u001f\u007f]/.test(name))error=tr("Name the visible event.","请描述可见的动作。");
 else if(r.points.some((p,i)=>i!==edit&&p.label.trim()===name))error=tr("Use a different label.","这个标记已存在。");
 else if(target===null||target<r.a||target>=r.b)error=tr("Use an output frame in ","目标帧号须在区间 ")+
      "["+r.a+", "+r.b+")";
 else if(margin===null||margin>=r.b-r.a)error=tr("Use a whole tolerance smaller than the shot.","偏差须为小于镜头长度的非负整数。");
 $("add").disabled=!!error;
 if(error){$("state").textContent=error;return null}
 const projected=project(r,frame),d=frame+r.a-r.low-target;
 $("state").textContent=projected===null?tr("This frame is outside the current trim.","当前入点下，这帧已被裁去。"):
   d===0?tr("On time","对齐"):d>0?tr(d+" late","晚 "+d+" 帧"):tr((-d)+" early","提前 "+(-d)+" 帧");
 return {label:name,expected:target,take_frame:frame,tolerance:margin};
}
function reset(){
 edit=-1;
 $("label").value=$("target").value="";$("margin").value="0";
 $("cancel").hidden=true;$("slot").disabled=false;
 validate();
}
function fit(take){
 if(!take.points.length)return null;
 const n=take.b-take.a;
 let lo=0,hi=take.count-n;
 for(const mark of take.points){
  const f=mark.take_frame,i=f+take.a-mark.expected,s=mark.tolerance;
  lo=Math.max(lo,f-n+1,i-s);hi=Math.min(hi,f,i+s);
 }
 return lo>hi?null:Math.min(hi,Math.max(take.low,lo));
}
function draw(){
 const root=$("events");root.replaceChildren();
 let total=0;
 for(const [ix,take] of data.takes.entries()){
  const wrap=document.createElement("article");
  if(!take.points.length)continue;
  root.append(wrap);wrap.append(make("h3",take.shot+" · ["+take.a+", "+take.b+")"));
  for(const [i,mark] of take.points.entries()){
   total++;
   const r=make("div","","row"),desc=make("div",""),ops=make("div","","group");
   const output=project(take,mark.take_frame);
   const status=output===null?tr("Trimmed out","已裁去"):tr("Currently F","当前 F")+output;
   desc.append(make("b",mark.label),make("p",tr("Take F","候选 F")+mark.take_frame+" · "+
       tr("Target F","目标 F")+mark.expected+" ±"+mark.tolerance+" · "+status));
   const fix=make("button",tr("Edit","修改")),remove=make("button",tr("Remove","删除"));
   fix.disabled=remove.disabled=edit!==-1;
   fix.onclick=()=>{
    $("slot").value=ix;edit=i;
    $("label").value=mark.label;$("target").value=mark.expected;$("margin").value=mark.tolerance;
    $("cancel").hidden=false;$("slot").disabled=true;
    seek(mark.take_frame);draw();$("frame").focus();
   };
   remove.onclick=()=>{take.points.splice(i,1);draw();validate()};
   ops.append(fix,remove);r.append(desc,ops);wrap.append(r);
  }
  const cue=fit(take);
  const msg=cue===null?tr("Moving the trim alone cannot match all marks.","只挪入点无法同时对齐所有标记。"):
    cue===take.low?tr("The current trim fits these marks.","当前入点符合这些标记。"):
      tr("Try in = "+cue+". Review both ends before changing the cut.","可尝试 in = "+cue+"，调整前请复核两端。");
  wrap.append(make("p",msg,cue===take.low?"meta":"hint"));
 }
 $("add").textContent=edit===-1?tr("Add mark","加入标记"):tr("Update mark","更新标记");
 $("count").textContent=String(total);
 $("empty").hidden=total>0;
 $("save").disabled=!total||edit!==-1;
}
$("prev").onclick=()=>seek(current-1);$("next").onclick=()=>seek(current+1);
$("frame").oninput=()=>seek(Number($("frame").value));
$("at").oninput=()=>{
 const n=num($("at").value);
 if(n!==null&&n<row().count)seek(n);else validate();
};
$("slot").onchange=()=>{reset();seek(row().low);draw()};
for(const id of ["label","target","margin"])$(id).oninput=validate;
$("add").onclick=()=>{
 const p=validate();if(!p)return;
 if(edit===-1)row().points.push(p);else row().points[edit]=p;
 reset();draw();
};
$("cancel").onclick=()=>{reset();draw()};
$("save").onclick=()=>{
 if($("save").disabled)return;
 const takes=data.takes.map(t=>({shot:t.shot,asset:t.asset,points:t.points}));
 saveJSON("landmarks.json",{schema:"vs/landmarks-1",basis:data.basis,takes});
};
document.addEventListener("localechange",()=>{draw();show();validate()});
reset();seek(row().low);draw();
"""
