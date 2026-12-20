"""Draw a source-pixel protection box without uploading a photograph or editing it in place."""
from __future__ import annotations

from .core import seal, write_doc
from .media import extract_frames
from .review import dual, h, heading, pg


def mark_bounds(path, image, out, basis, plan, language, pad):
    frames = extract_frames(path, image, [0], out / "still", width=1080)
    w, ht = basis["size"]
    initial = {"schema": "vs/framing-1", "basis": basis, "width": plan["width"],
               "height": plan["height"], "frames": plan["count"], "fps": plan["fps"],
               "zoom": "1", "protect": [0, 0, w, ht]}
    record = seal({"schema": "vs/framing-start-1", "initial": initial, "preview": frames["digest"],
                   "guard_px": pad, "status": "choose-framing", "submitted": False})
    write_doc(out / "framing-start.json", record)
    w2, h2 = plan["width"], plan["height"]
    limit = min(10000, 1000*w//w2)
    intro = dual("Drag around everything that must stay on screen. Adjust the push, then save the framing.",
                 "拖出需要完整保留的区域，试一下推近幅度，再保存取景。")
    body = heading(dual("Product shot", "商品展示"), dual("Keep these details", "框住要保留的细节"), intro)
    body += f"""<div class="desk"><section class="panel art">
<div class="row"><strong class="mono">{w} × {ht}</strong>
<button id="reset">{dual('Full image', '保留整图')}</button></div>
<div id="still" style="--ratio:{w} / {ht};--size:calc(58vh * {w} / {ht})">
<img src="still/frame-0000000.png" alt="{h('商品图' if language == 'zh' else 'Product image')}" draggable="false">
<div id="mat"></div><div id="box"></div></div>
<div class="key"><span><i></i>{dual('Keep', '保留区')}</span>
<span><i class="edge"></i>{dual('Tightest crop', '最紧画幅')}</span></div>
<p class="meta">{dual('Drag a new box or type its four edges. Coordinates refer to the displayed original.',
                      '可重新拖框或输入四边位置。坐标按原图显示方向计算。')}</p></section>
<section class="panel stack form"><p class="eyebrow">{dual('Inspect by eye', '需要目测')}</p>
<h2>{h(' · '.join(basis['locks']))}</h2><div class="edges">"""
    for i, (en, zh) in enumerate((("Left", "左"), ("Top", "上"), ("Right", "右"), ("Bottom", "下"))):
        body += (f'<label>{dual(en, zh)}<input type="number" inputmode="numeric" id="v{i}" '
                 f'min="0" step="1" max="{basis["size"][i % 2]}" value="{initial["protect"][i]}"></label>')
    body += f"""</div><div id="adjust"><div class="row">
<label for="zoom" id="zoomLabel">{dual('Push in', '推近')}</label>
<span class="group"><input id="amount" aria-labelledby="zoomLabel" class="mono" type="number"
 inputmode="decimal" min="1" max="{limit/1000:.3f}" value="1.000" step="0.001" required
 {" disabled" if limit == 1000 else ""}> ×</span></div>
<input id="zoom" type="range" min="1000" max="{limit}" value="1000" step="1"{" disabled" if limit == 1000 else ""}>
<div class="row controls"><button id="hold">{dual('Hold', '静止')}</button>
<button id="fit">{dual('Fit protected area', '按保留区取景')}</button></div>
<div id="feedback" role="status"></div></div>
<p class="meta">{dual('Output', '输出')} · <span class="mono">{w2} × {h2} · {plan['count']} f · {h(plan['fps'])} fps</span></p>
<p class="meta">{dual('A crop cannot reveal a new angle. Verify the label and the edge of the handle in the final video.',
                       '裁切无法展示新角度。出片后还应复查文字和提手是否完整。')}</p>
<button class="primary" id="download">{dual('Save framing', '保存取景')}</button>
<p class="meta">{dual('With the same source, rights and locks, add', '保留同一张图、权限说明和保留项，运行时加上')}
<code>--framing framing.json</code></p></section></div>"""
    pg(out, "Choose a product frame", "商品取景", language, body, css=STYLE, script=SCRIPT, payload=record)
    return record


STYLE = """
.desk{display:grid;grid-template-columns:minmax(0,1.14fr) minmax(0,1fr);gap:18px;align-items:start}
.art,.form{min-width:0}.art{display:grid;gap:16px}.form h2{font-size:1.25rem;line-height:1.48}
#still{position:relative;aspect-ratio:var(--ratio);width:min(100%,var(--size));justify-self:center;
 touch-action:none;cursor:crosshair;overflow:hidden;border-radius:5px;user-select:none;-webkit-user-select:none}
#still>*{pointer-events:none;position:absolute}#still img{inset:0;width:100%;height:100%;max-height:none;
 border-radius:0;object-fit:fill;-webkit-user-drag:none}
#mat{outline:2px dashed #ffedbd;outline-offset:-2px;box-shadow:0 0 0 100vmax #06171c99}
#box{border:2px solid #096e61;box-shadow:0 0 0 1px #fff, inset 0 0 0 1px #fff}
#box.bad{border-color:#ae2914}
.key,.key span{display:flex;align-items:center;gap:8px}.key{justify-content:center;gap:20px;flex-wrap:wrap}
.key i{width:18px;height:13px;border:2px solid #096e61;display:inline-block}
.key .edge{background:#354a4f;border:2px dashed #ffedbd;outline:1px solid #354a4f}
.edges{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px}
.edges input{padding:8px 6px;font-variant-numeric:tabular-nums}
#amount{width:114px;font-size:1.1rem;font-weight:700;color:var(--sea);text-align:right}
#adjust .controls{margin:7px 0 12px}
.form code{display:inline-block}
#feedback{background:var(--pale);border-radius:9px;padding:14px;line-height:1.48}
#feedback.bad{background:var(--amber);color:#843310}
#zoom{display:block;min-height:30px;cursor:pointer;margin-top:6px}
#download{width:100%}
@media(max-width:780px){.desk{grid-template-columns:1fr;gap:0}.art{gap:11px}#still{max-width:100%}}
@media(max-width:400px){.edges{grid-template-columns:1fr 1fr}}
"""

SCRIPT = """
const settings=data.initial, [w,h]=settings.basis.size, inputs=[0,1,2,3].map(i=>$("v"+i));
const mobile=matchMedia("(max-width:780px)");
function arrange(){
 const anchor=document.querySelector(mobile.matches?".key":".edges");
 anchor.after($("adjust"));
}
mobile.addEventListener("change",arrange);arrange();
const limit=Number($("zoom").max);
const values=()=>inputs.map(el=>el.valueAsNumber);
const valid=v=>v.every((x,i)=>Number.isSafeInteger(x)&&x>=0&&x<=(i%2?h:w))&&v[0]<v[2]&&v[1]<v[3];
function fits(v,k) {
 if(!valid(v)||k<1000||k>limit) return false;
 if(k===1000) return true;
 return [Math.min(v[0],w-v[2]),Math.min(v[1],h-v[3])].every((margin,i)=>
   2*k*(margin-data.guard_px)>=(i?h:w)*(k-1000));
}
function tightest(v){
 let lo=1000,hi=limit;
 while(lo<hi){
   const m=Math.ceil((lo+hi)/2);
   if(fits(v,m))lo=m;else hi=m-1;
 }
 return lo;
}
function place(el,[x,y,r,b]){
 Object.assign(el.style,{left:(100*x/w)+"%",top:(100*y/h)+"%",width:(100*(r-x)/w)+"%",height:(100*(b-y)/h)+"%"});
}
function update(typing=false){
 const v=values(), k=Number($("zoom").value),ready=valid(v),cap=tightest(v);
 if(!typing)$("amount").value=(k/1000).toFixed(3);
 const numeric=$("amount").validity.valid,ok=numeric&&fits(v,k);
 const m=(1-1000/k)/2;
 place($("mat"),[w*m,h*m,w*(1-m),h*(1-m)]);
 $("box").hidden=!ready;
 if(ready)place($("box"),v);
 $("box").classList.toggle("bad",!ok);
 $("zoom").setAttribute("aria-valuetext",(k/1000).toFixed(3)+"×");
 $("feedback").classList.toggle("bad",!ok);
 $("feedback").textContent=!numeric?
    tr("Use 1 to "+(limit/1000).toFixed(3)+" in steps of 0.001.",
       "请输入 1 至 "+(limit/1000).toFixed(3)+" 的数，至多三位小数。"):
   !ready?
    tr("Enter a rectangle within the image. Left must precede right, and top must precede bottom.",
       "请在图内取框，左边小于右边，上边小于下边。"):
   limit===1000?
    tr("The output already uses the full source resolution. Choose a smaller output to push in.",
       "输出已用满原图分辨率。如需推近，请另选较小的输出尺寸。"):
   (!ok?tr("Too close. Reduce the push or hold the original. ","太近了。请缩小推近幅度或保持静止。 "):
    tr("The marked area stays in view. ","保留区完整。 "))+
    tr("Maximum here ","当前上限 ")+(cap/1000).toFixed(3)+"×";
 $("download").disabled=!ok;
 $("fit").disabled=!ready||limit===1000;
}
function setBox(v){inputs.forEach((el,i)=>{el.value=v[i]});update()}
for(const el of inputs)el.addEventListener("input",()=>update(true));
$("zoom").addEventListener("input",()=>update());
$("amount").addEventListener("input",()=>{
 if($("amount").validity.valid)$("zoom").value=Math.round($("amount").valueAsNumber*1000);
 update(true);
});
document.addEventListener("localechange",()=>update(true));
$("hold").onclick=()=>{$("zoom").value=1000;update()};
$("fit").onclick=()=>{$("zoom").value=tightest(values());update()};
$("reset").onclick=()=>{$("zoom").value=1000;setBox([0,0,w,h])};
$("download").onclick=()=>{
 const v=values(),k=Number($("zoom").value);
 if($("amount").validity.valid&&fits(v,k))saveJSON("framing.json",{...settings,zoom:(k/1000).toFixed(3),protect:v});
};
const board=$("still"),bound=(x,m)=>Math.min(m,Math.max(0,x));
let anchor=null;
function point(e){
 const rect=board.getBoundingClientRect();
 return [bound((e.clientX-rect.left)*w/rect.width,w),bound((e.clientY-rect.top)*h/rect.height,h)];
}
function drag(e){
 if(!anchor||e.pointerId!==anchor.id)return;
 const [x,y]=point(e),[a,b]=anchor.xy;
 const box=[Math.floor(Math.min(x,a)),Math.floor(Math.min(y,b)),
            Math.ceil(Math.max(x,a)),Math.ceil(Math.max(y,b))];
 if(Math.abs(x-a)>1&&Math.abs(y-b)>1)setBox(box);
}
board.addEventListener("pointerdown",e=>{
 if(e.button!==0||anchor||!e.isPrimary)return;
 anchor={id:e.pointerId,xy:point(e),old:values()};
 board.setPointerCapture(e.pointerId);
});
board.addEventListener("pointermove",drag);
board.addEventListener("pointerup",e=>{
 if(anchor&&e.pointerId===anchor.id){drag(e);anchor=null}
});
board.addEventListener("pointercancel",e=>{
 if(anchor&&e.pointerId===anchor.id){setBox(anchor.old);anchor=null}
});
board.addEventListener("lostpointercapture",()=>{anchor=null});
update();
"""
