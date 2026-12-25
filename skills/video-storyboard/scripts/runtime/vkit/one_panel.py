"""Choose one reviewed panel thumbnail for a local plan. No collage or original upload."""
from .core import (bytes_id, contained, digest, ensure, fields, fraction_string, ident, local_file,
                   ratio, read_doc, seal, sentence, verify, whole, write_doc)
from .media import inspect_media
from .review import dual, h, heading, pg
from .shots import asset_id, CAN_EDIT


def select_panel(source, choice, out, language):
    """Recheck the chosen item's identity, index and local picture before writing a reference."""
    path = local_file(source)
    board = verify(read_doc(path), "vs/board-1")
    form = fields(read_doc(choice), ("schema", "board", "panel", "thumbnail", "single_image", "exclude"),
                  label="panel choice")
    ensure(form["schema"] == "vs/panel-choice-1" and form["board"] == board["digest"],
           "The selection belongs to another board revision")
    ensure(form["single_image"] is True,
           "Check that this is one still, not a multi-panel sheet, before choosing it")
    selected = ident(form["panel"], "panel ID")
    exclude = sentence(form["exclude"], "what to leave out", 500)
    hits = [(i, p) for i, p in enumerate(board["panels"], 1) if p["id"] == selected]
    ensure(len(hits) == 1, "Choose exactly one existing panel ID")
    seq, item = hits[0]
    ensure(whole(item["number"], "panel sequence") == seq and item.get("reference"),
           "Choose a panel with an attached reference still")
    ref = item["reference"]
    expected = f"ref-{seq:03d}"
    frame_file = "frame-0000000.png"
    ensure(ref["rights"] in CAN_EDIT and ref["thumbnail"] == expected + "/" + frame_file,
           "Check the reference rights and thumbnail location")
    permit = sentence(ref["use"], "intended reference use", 300)
    ensure(permit != exclude, "Intended use and exclusions conflict")
    manifest = verify(read_doc(contained(path.parent, expected + "/frames.json")), "vs/frames-1")
    ensure(manifest["digest"] == ref.get("index_digest")
           and manifest["source"] == asset_id(ref["asset"]) and len(manifest["items"]) == 1,
           "Rebuild the storyboard with an intact single-reference frame index")
    frame = manifest["items"][0]
    expected_id = asset_id(form["thumbnail"])
    ensure(frame["path"] == frame_file and whole(frame["frame"]) == 0
           and frame["asset"] == ref["thumbnail_asset"] == expected_id,
           "This preview no longer matches the picture selected")
    image = contained(path.parent, ref["thumbnail"])
    ensure(image.stat().st_size <= 16 * 1024**2, "Use a smaller preview")
    raw = image.read_bytes()
    ensure(bytes_id(raw) == expected_id and raw.startswith(b"\x89PNG\r\n\x1a\n"),
           "Thumbnail changed after review")
    # No filename comes from the downloaded selection.
    with (out / "panel.png").open("xb") as f:
        f.write(raw)
    media = inspect_media(out / "panel.png")
    ensure(media["asset"] == expected_id and media["kind"] == "image" and media["count"] == 1,
           "The selected preview must be one still")
    ensure(whole(item["start"]) + whole(item["frames"], "frames", 1) == whole(item["end"])
           <= whole(board["total_frames"]), "Invalid panel range")
    fps = ratio(board["fps"])
    refs = {"schema": "vs/references-1", "items": [{"id": selected, "file": "panel.png",
            "expected_asset": expected_id, "rights": ref["rights"], "use": [permit], "exclude": [exclude]}]}
    write_doc(out / "references.json", refs)
    receipt = seal({"schema": "vs/selected-panel-1", "board": board["digest"], "choice": digest(form),
                    "panel": selected, "range": [item["start"], item["end"]], "fps": fraction_string(fps),
                    "frames": item["frames"], "source_still": ref["asset"], "thumbnail": expected_id,
                    "picture": [media["width"], media["height"]], "local_manifest": digest(refs),
                    "selection": "single-reviewed-thumbnail", "uploaded": False, "job_submitted": False})
    write_doc(out / "panel.json", receipt)
    body = heading(dual("One reference", "单格参考"), h(selected),
        dual("One local preview PNG. Check scale and detail before any further use.",
             "只导出这一格实际看过的 PNG 预览。继续使用前请核对尺寸和细节。"))
    body += '<section class="panel grid"><a href="panel.png"><img class="portrait" src="panel.png" alt="' + h(selected)
    body += '"></a><div class="stack"><strong class="mono">' + h(str(media["width"]) + " × " + str(media["height"]))
    body += '</strong><p>' + dual("Use", "只参考") + ' · ' + h(permit) + '</p><p>' + dual("Leave out", "不沿用")
    body += ' · ' + h(exclude) + '</p><p class="meta">' + dual(
        "Keep panel.png beside references.json for plan-shot. This working copy carries no submission approval.",
        "将 panel.png 和 references.json 放在一起供 plan-shot 使用。选中单格不代表允许提交任务。")
    body += '</p><nav><a href="references.json">' + dual("References", "参考清单") + '</a> · <a href="panel.json">'
    body += dual("Selection record", "选择记录") + '</a></nav></div></section>'
    pg(out, "Single reference", "单格参考", language, body)
    return receipt


def chooser(out, board, lang):
    items = []
    body = heading(dual("Storyboard", "分镜"), dual("Choose a single still", "选择一格参考帧"),
                   dual("Compare the attached stills. Only one preview can be carried into a local plan.",
                        "逐格检查已有参考帧。一次只能选一张预览图，供本地方案使用。"))
    body += '<section class="panel stack"><nav><a href="index.html">' + dual("Back to board", "返回分镜") + '</a>'
    body += ' · <a href="panel-list.csv" download>' + dual("Reference list", "清单") + '</a></nav>'
    body += '<p class="meta">' + dual("Only a choice file downloads here. Keep this board unchanged until you verify the choice.",
         "此处只下载选择记录。核验前请保留原分镜目录。") + '</p></section><div class="grid choices">'
    for row in board["panels"]:
        ref = row["reference"]
        label = h(row["id"])
        if ref:
            number = len(items)
            items.append({"panel": row["id"], "thumbnail": ref["thumbnail_asset"]})
            body += f'<article class="panel stack available"><label class="selectable" for="choice{number}">'
            body += f'<img src="{h(ref["thumbnail"])}" alt="{label}">'
            body += '<span class="group">' + f'<input id="choice{number}" name="choice" type="radio" value="{number}" disabled>'
            body += f'<span class="mono">{label}</span><span>{h(ref["use"])}</span></span></label>'
            body += f'<a href="{h(ref["thumbnail"])}" target="_blank" rel="noopener">' + dual("Inspect PNG", "查看 PNG")
            body += '</a></article>'
        else:
            body += '<article class="panel stack missing"><strong class="mono">' + label + '</strong><p>'
            body += dual("No still attached", "未附参考帧") + '</p><p class="meta">' + h(row["action"]) + '</p></article>'
    body += '</div><section class="panel stack"><h2 id="selection" aria-live="polite"></h2>'
    body += '<label>' + dual("What should stay out?", "哪些内容不沿用") + '<textarea maxlength="500" id="exclude"></textarea></label>'
    body += '<label class="group"><input id="single" type="checkbox" disabled><span>' + dual(
        "I checked that this is a single reference image for this panel, not a grid.",
        "已核对这一张是本格独立参考帧，画面里没有其他分镜格。") + '</span></label>'
    body += '<button class="primary" type="button" id="choose" disabled>' + dual("Save choice", "保存选择") + '</button>'
    body += '<p class="meta" role="status" id="state"></p><p class="meta">' + dual(
        "Run the storyboard skill on board.json with --selection panel-choice.json and a new output directory. This copies only the reviewed preview, which may be smaller than the source.",
        "用分镜技能读取 board.json，增加 --selection panel-choice.json 并指定新目录。只复制核对过的预览帧，尺寸可能小于原图。") + '</p></section>'
    pg(out, "Choose one still", "选择单格", lang, body, css=STYLE, script=SCRIPT,
       payload={"board": board["digest"], "items": items}, filename="choose.html")


STYLE = """
.selectable {display:block;cursor:pointer}
.selectable img{height:clamp(188px,38vh,432px);object-fit:contain}
.selectable input[type=radio]{display:block;width:20px;height:20px;accent-color:var(--sea);flex-shrink:0;margin:0}
.selectable .group{margin-top:12px;display:grid;grid-template-columns:auto auto 1fr;align-items:center}
.choices article{margin:0}
.choices{margin-bottom:17px}
.available:has(input:checked){box-shadow:0 0 0 3px var(--sea)}
.missing{align-self:center}
#single{margin:0}
label.group{display:grid;grid-template-columns:auto 1fr;align-items:center}
"""


SCRIPT = r"""
(()=>{
 let index=-1,saved=false;
 const buttons=Array.from(document.querySelectorAll('input[name="choice"]'));
 const exclusion=$("exclude"),confirm=$("single");
 function update(){
   const item=data.items[index];
   $("selection").textContent=item?tr("Selected · ","已选 · ")+item.panel:tr("Select a panel first","请先选一格");
   const valid=!!item&&!!exclusion.value.trim()&&confirm.checked&&!buttons[index].disabled;
   $("choose").disabled=!valid;
   $("state").textContent=saved?tr("Choice exported. Check it against the board.","选择记录已导出，请对照原分镜核验。"):
     valid?tr("One selected preview. No upload.","选中一张预览，不上传。"):
     tr("Select a still, list exclusions and confirm the image.","请选择一格，填写不沿用的内容并确认画面。");
 }
 buttons.forEach((el,i)=>{
   const img=el.closest("label").querySelector("img");
   const activate=()=>{el.disabled=!(img.complete&&img.naturalWidth);update()};
   el.checked=false;
   img.addEventListener("load",activate);img.addEventListener("error",activate);activate();
   el.addEventListener("change",()=>{
     if(!el.checked||el.disabled)return;
     index=i;confirm.disabled=false;confirm.checked=false;exclusion.value="";saved=false;update();
   });
 });
 for(const el of [exclusion,confirm])el.addEventListener("input",()=>{saved=false;update()});
 $("choose").addEventListener("click",()=>{
   update();if($("choose").disabled)return;
   const item=data.items[index];
   saveJSON("panel-choice.json",{schema:"vs/panel-choice-1",board:data.board,...item,
            single_image:true,exclude:exclusion.value.trim()});
   saved=true;update();
 });
 document.addEventListener("localechange",update);update();
})();
"""
