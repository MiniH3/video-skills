"""A self-contained rehearsal timer. Only line IDs, timing method and durations leave the page."""
from .core import seconds
from .review import dual, h, heading, pg


def write_page(out, title, lines, rate, report, lang, limit):
    body = heading(dual("Read-through", "逐句试读"), h(title), dual(
        "Time one complete line, even across cuts. Read with the intended pauses. No microphone is used.",
        "按表演节奏读完整句，保留停顿。跨镜的台词只计一次，不调用麦克风。"))
    body += '<section class="panel stack"><nav><a href="index.html">' + dual("Back to scene", "返回场次") + '</a> · '
    body += '<a href="read-report.json">' + dual("Saved check", "已有核对结果") + '</a> · '
    body += '<a href="read-through.template.json" download>' + dual("Blank template", "空白模板") + '</a></nav>'
    body += '<p class="meta">' + dual(
        "Start a new take or enter whole milliseconds. The download contains only your new timings and an ID for this revision. Save before leaving.",
        "开始一轮新试读，也可手填整数毫秒。下载只包含本次填写的时长、计时方式和版本及句子编号。离开前请先保存。") + '</p></section>'
    body += '<section id="summary" class="panel row nonprint"><div class="stack"><strong role="status" id="count"></strong>'
    body += '<p id="note" class="meta" aria-live="polite"></p></div><button class="primary" id="saveRead" disabled>'
    body += dual("Save timing file", "保存试读记录") + '</button></section>'
    payload = {"basis": report["basis"], "limit": limit, "rate": [str(rate.numerator),str(rate.denominator)],
               "lines": []}
    for i, (line, result) in enumerate(zip(lines, report["lines"])):
        count = result["budget_frames"]
        body += f'<article class="panel stack take" id="take{i}"><div class="row"><strong>'
        body += h(line["speaker"]) if line["speaker"] else dual("Unassigned", "未指定说话人")
        body += '</strong><span class="mono">' + h(line["id"]) + '</span></div>'
        body += '<p class="scriptline">' + h(line["text"]) + '</p>'
        body += '<div class="row meta"><span class="mono">' + h(seconds(count / rate, 3)) + ' s · '
        body += dual(f"{count} frames", f"{count} 帧") + '</span>'
        body += f'<span class="mono">[{line["start"]}, {line["end"]})</span></div>'
        if result["evidence"]:
            n = result["read_frames"]
            a = result["over_frames"]
            marker = dual(f"{a} over", f"超出 {a} 帧") if a else dual("Within slot", "时段内")
            body += '<p class="' + ("hint" if a else "meta") + '">' + dual(
                f"Saved check · {n} frames", f"已有记录 · {n} 帧") + ' · ' + marker + '</p>'
        body += f'<div class="timer nonprint"><button id="toggle{i}" aria-pressed="false"></button><label>'
        body += dual("Milliseconds", "毫秒") + f'<input id="ms{i}" type="text" inputmode="numeric" autocomplete="off" '
        body += f'aria-describedby="status{i}"></label></div>'
        body += f'<output id="status{i}" class="meta" aria-live="polite"></output></article>'
        payload["lines"].append({"id": line["id"], "budget": str(count)})
    body += '<section class="panel stack"><h2>' + dual("Review the result", "复核结果") + '</h2><p>'
    body += dual(
        "Rerun the same command with --read-through read-through.json and a new output folder. If a line runs long, change the writing or timing and rehearse again.",
        "原命令加上 --read-through read-through.json 并指定新输出目录。若有超时，调整台词或时段后重新试读。")
    body += '</p><p class="meta">' + dual(
        "A read is rounded up to the next whole frame where required. The timer cannot verify words, acting or sync.",
        "不足整帧的时长向上取整。计时无法验证台词内容、表演或口型同步。") + '</p></section>'
    pg(out, "Read-through", "逐句试读", lang, body, css=STYLE, script=SCRIPT, payload=payload,
       filename="read-through.html")


STYLE = """
main{max-width:780px}
#summary{position:sticky;top:6px;z-index:4;box-shadow:0 3px 15px #163c3b0c}
#summary .stack>*+*{margin-top:5px}
#summary .stack{flex:1 1 160px}
#summary .meta:empty{display:none}
.take[aria-current=true]{border-color:var(--sea);box-shadow:inset 4px 0 var(--sea)}
.scriptline{font-size:clamp(1.18rem,3vw,1.65rem);line-height:1.45;white-space:pre-line}
.timer{display:grid;grid-template-columns:1fr 1fr;align-items:end;gap:15px}
.timer button{min-height:47px}
.timer button[aria-pressed=true]{background:#9c471b;color:#fff}
.timer input[aria-invalid=true]{border-color:#b04322}
.timer input{width:100%;font:1rem/1.6 var(--mono)}
.take output{display:block}
.take{scroll-margin-top:132px}
@media(max-width:410px){
 #summary{padding:12px;gap:8px}#summary .stack{flex-basis:104px}#summary button{padding:8px 10px}
 #summary strong{font-size:.86rem}#summary .meta{font-size:.77rem}.timer{gap:9px}}
@media(max-height:520px){#summary{position:static}}
"""


SCRIPT = r"""
(()=>{
 const [num,den]=data.rate.map(BigInt),base=den*1000n;
 const list=data.lines.map((entry,i)=>({...entry,budget:BigInt(entry.budget),card:$("take"+i),
   button:$("toggle"+i),box:$("ms"+i),status:$("status"+i),method:"manual"}));
 let active=null,t0=0,task=0,warning=null;
 function results(){
   return list.map(item=>{
     const t=item.box.value.trim();
     if(!t)return null;
     if(!/^[1-9][0-9]{0,5}$/.test(t)||Number(t)>data.limit)return false;
     const ms=Number(t);
     return {id:item.id,method:item.method,milliseconds:ms};
   });
 }
 function draw(){
   const entries=results();
   let filled=0,over=0,bad=false;
   list.forEach((r,i)=>{
     const entry=entries[i], live=r===active;
     r.card.setAttribute("aria-current",String(live));
     r.button.setAttribute("aria-pressed",String(live));
     r.box.disabled=live;
     r.button.disabled=!!active&&!live;
     if(!live)r.button.textContent=entry?tr("Time again","重新计时"):tr("Start","开始计时");
     r.box.setAttribute("aria-invalid",String(entry===false));
     r.status.className="meta";
     if(live){
       r.status.textContent=tr("Read the whole line, then stop.","读完整句后按停止。");
     }else if(entry===false){
       bad=true;r.status.className="error";
       r.status.textContent=tr("Use 1–300000 whole ms.","请输入 1 至 300000 之间的整数毫秒。");
     }else if(entry===null){
       r.status.textContent=tr("No new timing","本轮尚未计时");
     }else{
       filled++;
       const need=(BigInt(entry.milliseconds)*num+base-1n)/base;
       const gap=r.budget-need;
       if(gap<0n){over++;r.status.className="error"}
       r.status.textContent=tr(String(need)+" frames · ",String(need)+" 帧 · ")+
         (gap<0n?tr(String(-gap)+" over","超出 "+String(-gap)+" 帧"):
          tr(String(gap)+" left","剩余 "+String(gap)+" 帧"));
     }
   });
   $("count").textContent=filled+"/"+list.length+tr(" timed"," 句已计时")+
      (over?tr(" · "+over+" over"," · "+over+" 句超时"):"");
   $("note").textContent=warning?tr(...warning):"";
   $("saveRead").disabled=bad||!!active||!filled;
 }
 function cancel(reason){
   if(!active)return;
   clearInterval(task);active=null;warning=reason;draw();
 }
 function tick(){
   if(!active)return;
   const elapsed=performance.now()-t0;
   if(elapsed>data.limit)return cancel(["Time limit reached. Try again.","已超过五分钟，请重新计时。"]);
   active.button.textContent=tr("Stop ","停止 ")+(elapsed/1000).toFixed(1)+" s";
 }
 for(const r of list){
   r.box.addEventListener("input",()=>{warning=null;r.method="manual";draw()});
   r.button.addEventListener("click",()=>{
     warning=null;
     if(!active){
       active=r;t0=performance.now();task=setInterval(tick,80);draw();tick();
     }else if(r===active){
       const ms=Math.ceil(performance.now()-t0);
       if(ms<1||ms>data.limit)return cancel(["Restart this read.","请重新计时。"]);
       r.box.value=String(ms);r.method="stopwatch";
       clearInterval(task);active=null;draw();
     }
   });
 }
 document.addEventListener("visibilitychange",()=>{
   if(document.hidden)cancel(["Timer canceled while hidden.","离开页面，计时已取消。"]);
 });
 document.addEventListener("keydown",e=>{
   if(e.key==="Escape")cancel(["Timing canceled.","已取消本次计时。"]);
 });
 document.addEventListener("localechange",()=>{draw();tick()});
 $("saveRead").addEventListener("click",()=>{
   draw();if($("saveRead").disabled)return;
   saveJSON("read-through.json",{schema:"vs/read-through-1",basis:data.basis,lines:results().filter(Boolean)});
   warning=["New timings exported. Recheck after changes.","已导出本轮记录。修改后请重新复核。"];draw();
 });
 draw();
})();
"""
