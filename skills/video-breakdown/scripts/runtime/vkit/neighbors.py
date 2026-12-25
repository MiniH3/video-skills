"""Compare nearby source frames without changing the requested evidence or crossing a cut."""
from __future__ import annotations

from bisect import bisect_right

from .core import (contained,digest,ensure,fields,file_id,local_file,read_doc,seal,sentence,
                   verify,whole,write_doc,write_text)
from .media import extract_frames,frame_entry
from .review import dual,h,heading,pg
from .shots import check_table,table_csv


def intervals(sheet,media,positions,radius):
    check_table(sheet,media)
    ensure(sheet["confirmed_cuts"],"Review the cut list before searching within a shot")
    ensure(whole(radius,"neighbor radius",1)<=12,"Use a radius of 1–12 frames")
    ensure(isinstance(positions,list) and positions,"Choose at least one frame")
    keys=sorted(set(whole(i,"requested frame") for i in positions))
    ensure(keys[-1]<media["count"],"Frame outside the source")
    starts=[r["start"] for r in sheet["shots"]]
    result=[]
    for frame in keys:
        shot=sheet["shots"][bisect_right(starts,frame)-1]
        a,b=shot["start"],shot["end"]
        result.append({"shot":shot["id"],"number":shot["number"],"bounds":[a,b],"requested":frame,
                       "frames":list(range(max(a,frame-radius),min(b,frame+radius+1)))})
    return result


def _all(rows):
    return sorted({i for row in rows for i in row["frames"]})


def nearby(source,media,out,table,positions,radius,*,width=None,language="en"):
    rows=intervals(table,media,positions,radius)
    evidence=extract_frames(source,media,_all(rows),out/"frames",width=width)
    study=seal({"schema":"vs/neighbor-study-1","source":media["asset"],"sheet":table["digest"],
                "rights":table["rights"],"radius":radius,"rows":rows,"evidence":evidence["digest"]})
    form={"schema":"vs/neighbor-choices-1","basis":study["digest"],
          "choices":[{"requested":r["requested"],"selected":r["requested"],"reason":""} for r in rows]}
    write_doc(out/"study.json",study)
    write_doc(out/"choices.json",form)
    _page(out,study,evidence,form,language)
    return study


def confirm(source,media,out,table,study_path,choices,*,width=None):
    """Accept exact frame indices only. Never take filenames from a downloaded choice."""
    primary=local_file(study_path)
    root=primary.parent
    study=verify(read_doc(primary),"vs/neighbor-study-1")
    form=fields(read_doc(choices),("schema","basis","choices"),label="neighbor choices")
    ensure(form["schema"]=="vs/neighbor-choices-1" and form["basis"]==study["digest"],
           "The choices belong to another review")
    ensure(study["source"]==media["asset"] and study["sheet"]==table["digest"]
           and study["rights"]==table["rights"],"Recheck this source and the current sheet")
    requested=[r["requested"] for r in study["rows"]]
    rows=intervals(table,media,requested,study["radius"])
    ensure(rows==study["rows"],"The available neighboring frames changed")
    index=verify(read_doc(contained(root,"frames/frames.json")),"vs/frames-1")
    ensure(index["source"]==media["asset"] and index["digest"]==study["evidence"]
           and [r["frame"] for r in index["items"]]==_all(rows),"Study frames changed")
    for frame in index["items"]:
        expected=f"frame-{whole(frame['frame']):07d}.png"
        ensure(frame["path"]==expected and file_id(contained(root,"frames/"+expected))==frame["asset"],
               "The frames viewed in this study changed")
    picked=form["choices"]
    ensure(isinstance(picked,list) and len(picked)==len(rows),"One answer per requested position")
    result=[]
    for row,choice in zip(rows,picked):
        fields(choice,("requested","selected","reason"),label="frame choice")
        a,b=whole(choice["requested"]),whole(choice["selected"])
        ensure(a==row["requested"] and b in row["frames"],"Keep the chosen frame in this shot and range")
        result.append({"shot":row["shot"],"requested":a,"requested_time":frame_entry(media,a)["time"],
                       "selected":b,"selected_time":frame_entry(media,b)["time"],"offset":b-a,
                       "reason":sentence(choice["reason"],"selection reason",600,blank=a==b)})
    selected=[r["selected"] for r in result]
    evidence=extract_frames(source,media,requested+selected,out/"frames",width=width)
    receipt=seal({"schema":"vs/neighbor-receipt-1","study":study["digest"],"source":media["asset"],
                  "sheet":study["sheet"],"choices":digest(form),"mapping":result,"evidence":evidence["digest"],
                  "rights":study["rights"],"changed_cuts":False})
    write_doc(out/"selection.json",receipt)
    write_text(out/"selection.csv",table_csv(result,list(result[0])))
    return receipt


def _page(out,study,index,form,language):
    body=heading(dual("Evidence frames","证据帧"),dual("Compare nearby frames","同镜邻帧对照"),
                 dual("Keep the requested frame. Choose a clearer view of the same detail if useful.",
                      "保留原本指定的帧。细节看不清时，可以另选同一镜里的辅助画面。"))
    body+='<nav class="indexes"><a href="study.json">JSON</a><a href="frames/frames.json">'+dual(
        "Frame index","帧索引")+'</a></nav>'
    body+='<p class="hint">'+dual(
        "An adjacent frame may show a different action. Use it as additional context only.",
        "同一镜内动作也会改变。辅助画面只作补充，请保留对原帧的判断。")+'</p>'
    pictures={r["frame"]:r for r in index["items"]}
    for i,row in enumerate(study["rows"]):
        a,b=row["bounds"]
        frame=row["requested"]
        picture=pictures[frame]
        body+=(f'<section class="panel stack selection" data-i="{i}"><div class="row"><h2>' +
               dual("Shot","镜头")+f' {row["number"]:02d}</h2><span class="mono">[{a}, {b})</span></div>'
               '<div class="twins">')
        for k,caption in (("start",dual("Requested","指定帧")),("chosen",dual("Selected","辅助帧"))):
            body+=(f'<figure class="{k}"><a href="frames/{picture["path"]}">'
                   f'<img loading="lazy" src="frames/{picture["path"]}" alt="F{frame}"></a>'
                   f'<figcaption>{caption} · <b>F{frame}</b><small class="mono">{h(picture["seconds"])} s'
                   '</small></figcaption></figure>')
        body+='</div><div class="filmrow">'
        for n in row["frames"]:
            body+=(f'<button class="opt" aria-pressed="{"true" if n==frame else "false"}" data-frame="{n}" '
                   f'data-clock="{h(pictures[n]["seconds"])}"><img src="frames/{pictures[n]["path"]}" '
                   f'loading="lazy" alt="">F{n}</button>')
        body+=('</div><label>'+dual("Reason for a different frame","换帧理由")+
               '<textarea rows="2" maxlength="600"></textarea></label><p class="meta outcome" aria-live="polite"></p></section>')
    body+=('<section class="panel stack"><p>'+dual(
           "The source, shot boundaries and requested frames stay unchanged. Download choices and verify them with the original clip.",
           "保留原视频、剪点和指定帧。下载后用原片和镜表核对选择。")+
           '</p><p class="error" id="errors" role="status"></p><button class="primary" id="download">'+
           dual("Download choices","下载选择")+'</button></section>')
    pg(out,"Nearby frames","同镜邻帧",language,body,css=STYLE,script=SCRIPT,payload=form)


STYLE="""
.indexes{margin-bottom:10px}.indexes+.hint{margin-bottom:18px}
.twins{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(7px,2vw,22px)}
.twins img{width:100%;max-height:min(53vh,520px);object-fit:contain;background:#152b2d}
.twins figcaption{display:flex;align-items:center;flex-wrap:wrap;gap:5px;line-height:1.36}
.twins small{margin-left:auto}
.filmrow{display:flex;align-items:center;gap:7px;overflow-x:auto;padding:5px;scroll-padding-inline:10px}
.opt{flex:0 0 74px;display:flex;flex-direction:column;padding:5px;font:500 .78rem/1.4 var(--mono);gap:4px}
.opt img{width:100%;height:76px;object-fit:contain;background:#152b2d;border-radius:4px}
.opt[aria-pressed=true]{background:#e4f3ed;box-shadow:0 0 0 2px var(--sea)}
.selection textarea{margin-top:7px}.outcome{margin:0}
@media(max-width:460px){.opt{flex-basis:62px}.opt img{height:62px}.twins small{width:100%}}
"""


SCRIPT="""
const groups=[...document.querySelectorAll(".selection")];
function validate(){
 let open=0;
 groups.forEach((group,i)=>{
   const row=data.choices[i], delta=row.selected-row.requested;
   row.reason=group.querySelector("textarea").value.trim();
   const missing=!!delta&&!row.reason;
   if(missing)open++;
   group.querySelector(".outcome").textContent=missing?tr("Explain the change.","请说明换帧理由。"):
     (delta?(delta>0?"+":"")+delta+tr(" frames"," 帧"):tr("Keeping the requested frame.","保留指定帧。"));
 });
 $("download").disabled=!!open;
 $("errors").textContent=open?tr("Missing reasons","待补理由")+" · "+open:"";
}
groups.forEach((group,i)=>{
 const row=data.choices[i],chosen=group.querySelector(".chosen"),options=[...group.querySelectorAll(".opt")];
 function center(el){
   const rail=el.parentElement;
   rail.scrollLeft+=el.getBoundingClientRect().left-rail.getBoundingClientRect().left+(el.clientWidth-rail.clientWidth)/2;
 }
 center(group.querySelector("[aria-pressed=true]"));
 options.forEach(el=>el.onclick=()=>{
   row.selected=Number(el.dataset.frame);
   const path=el.querySelector("img").getAttribute("src");
   chosen.querySelector("a").setAttribute("href",path);
   const img=chosen.querySelector("img");
   img.alt="F"+row.selected;img.setAttribute("src",path);
   chosen.querySelector("b").textContent=img.alt;
   chosen.querySelector("small").textContent=el.dataset.clock+" s";
   options.forEach(o=>o.setAttribute("aria-pressed",String(o===el)));
   center(el);
   validate();
 });
});
document.addEventListener("input",validate);document.addEventListener("localechange",validate);
$("download").onclick=()=>{validate();if(!$("download").disabled)saveJSON("choices-"+data.basis.slice(7,15)+".json",data)};
validate();
"""
