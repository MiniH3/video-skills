"""Opt-in, local VIDEO.md export. The private planning files stay outside exchange/."""
from __future__ import annotations

from pathlib import Path
import json
import re
import unicodedata

from .core import bytes_id, digest, ensure, fields, ratio, seal, sentence, write_doc, write_text
from .exchange import FENCE, _front, _number, _tokens
from .shots import check_table
from .review import dual, h, heading, pg, pill

KEYS = ("story", "seen", "camera")
LIMIT = 240
SCHEMA = "vs/timeline-selection-1"


def selection_form(sheet):
    check_table(sheet)
    ensure(sheet["confirmed_cuts"], "Review and confirm this shot sheet before making a handoff")
    ensure(sheet["rights"] != "unknown", "Review rights to analyze this timeline first")
    return {"schema": SCHEMA, "basis": sheet["digest"], "include_fingerprint": False, "reviewed": False,
            "shots": [{"id": shot["id"], **dict.fromkeys(KEYS, "")} for shot in sheet["shots"]]}


def _caption(text):
    sentence(text, "Timeline value", LIMIT, blank=True)
    ensure(text == text.strip() and not re.search(r"[|<>\\\x60\u2028\u2029]", text)
           and not any(unicodedata.category(c) in ("Cf", "Cc", "Cs") for c in text),
           "Use one line with no outer spaces, controls, angle brackets, backticks or vertical bars")
    ensure(not re.search(r"(?i)(?:[a-z][a-z0-9+.-]*://|www\.|mailto:|(?:^|\s)(?:[~/]|\.\.?/)|"
                         r"[^\s@]+@[^\s@]+|[a-z0-9_-]{38,})", text),
           "Remove links, paths, long identifiers and contact information from this field")
    return text


def checked_rows(sheet, choice):
    template = selection_form(sheet)
    fields(choice, template.keys(), label="timeline selection")
    ensure(choice["schema"] == SCHEMA and choice["basis"] == template["basis"],
           "These choices belong to another revision. Review the current sheet again")
    ensure(type(choice["include_fingerprint"]) is bool and choice["reviewed"] is True,
           "Choose whether to include the source fingerprint and review the exact contents")
    rows = choice["shots"]
    ensure(isinstance(rows, list) and len(rows) == len(template["shots"]), "Keep all shots, including timing-only rows")
    for row, model in zip(rows, template["shots"]):
        fields(row, model.keys(), label="timeline row")
        ensure(row["id"] == model["id"], "Use each current shot ID once, in timeline order")
        for key in KEYS:
            _caption(row[key])
    return rows


def documents(sheet, choice):
    """Generate every file from the restricted fields. Never copy source notes."""
    rows = checked_rows(sheet, choice)
    zh = sheet["language"] == "zh"
    src = sheet["source"]
    n = len(rows)
    lines = []
    per_shot, sizes = {}, []
    for row, shot in zip(rows, sheet["shots"]):
        a = _number(ratio(shot["time_in"], positive=False))
        b = _number(ratio(shot["time_out"]))
        ensure(a != b, "Shot boundaries collapse at the precision of this export")
        head = f"#{shot['number']:02d} {a}-{b}"
        line = head + "".join(f" | {key} {row[key]}" for key in KEYS if row[key])
        lines.append(line)
        number = shot["number"]
        label = f"镜头 {number}" if zh else f"Shot {number}"
        shot_text = f"# {label}\n\n{FENCE}text\n{line}\n{FENCE}\n"
        sizes.append(_tokens(shot_text))
        info = ["videomd: 1", "part: shot", f"shot: {number}", f"time: [{a}, {b}]", f"tokens: {sizes[-1]}"]
        per_shot[f"video/shots/{number:02d}.md"] = _front(info) + shot_text
    duration = _number(ratio(src["duration"]))
    title = f"{duration} 秒，{n} 镜" if zh else f"{duration} seconds · {n} shots"
    note = ("仅含镜头时间与选定字段。原片另存，使用前另核权利与对应关系。" if zh else
            "Shot timing and selected fields only. Check rights and match the source separately.")
    summary = title + ("。" if zh else ". ") + note
    sub = "按时间顺序" if zh else "Chronological timeline"
    body = f"# {sub}\n\n{FENCE}videomd-timeline\n" + "\n".join(lines) + f"\n{FENCE}\n"
    cost = _tokens(body)
    track = _front(["videomd: 1", "part: timeline", f"shots: {n}", f"tokens: {cost}"]) + body
    ensure(len(track.encode()) <= 4_000_000, "Split this project before preparing a limited timeline")
    head = ["videomd: 1", "name: edit-timeline", "description: " + json.dumps(summary, ensure_ascii=False),
            "source:", "  file: source-video", "  duration: " + duration]
    if choice["include_fingerprint"]:
        head.append('  sha256: "' + src["asset"].split(":")[1] + '"')
    if src["cadence"] == "cfr":
        head.append("  fps: " + _number(ratio(src["fps"])))
    head.extend([f"shots: {n}", "lang: " + sheet["language"]])
    shot_label = "逐镜时间与选定字段" if zh else "Time and selected fields per shot"
    overview = (f"# {title}\n\n{note}\n\n{FENCE}videomd-map\n"
                f"video/timeline.md | {cost} | {sub}\n"
                f"video/shots/*.md | {max(sizes)} | {shot_label}\n{FENCE}\n")
    return {"VIDEO.md": _front(head) + overview, "video/timeline.md": track, **per_shot}


def verify_folder(folder, files):
    """Verify the selected bytes against a fresh rendering. No external resources are read."""
    root = Path(folder)
    ensure(not root.is_symlink() and root.is_dir(), "Choose an ordinary exchange directory")
    shot_names = {Path(p).name for p in files if p.startswith("video/shots/")}
    for directory, wanted in ((root, {"VIDEO.md", "video"}), (root / "video", {"timeline.md", "shots"}),
                              (root / "video/shots", shot_names)):
        ensure(not directory.is_symlink() and directory.is_dir(), "Use a local directory without links")
        entries = list(directory.iterdir())
        ensure(not any(p.is_symlink() for p in entries) and {p.name for p in entries} == wanted,
               "Keep only the expected files and directories in the exchange directory")
    for name, expected in files.items():
        path = root / name
        raw = expected.encode("utf-8")
        ensure(path.is_file() and path.stat().st_size == len(raw) and path.read_bytes() == raw,
               "The copy differs from the reviewed content. Inspect it before reuse")


def prepare(out, sheet, selection=None, *, language=None, verify_copy=None):
    form = selection_form(sheet)
    lang = language or sheet["language"]
    if selection is None:
        ensure(verify_copy is None, "Supply the same selection to verify a copy")
        write_doc(out / "selection.json", form)
        selection_page(out, sheet, form, lang)
        return form
    files = documents(sheet, selection)
    if verify_copy is None:
        folder = out / "exchange"
        (folder / "video/shots").mkdir(parents=True)
        for name, text in files.items():
            write_text(folder / name, text)
    else:
        folder = verify_copy
    verify_folder(folder, files)
    record = seal({"schema": "vs/timeline-receipt-1", "basis": sheet["digest"],
                   "selection": digest(selection), "include_fingerprint": selection["include_fingerprint"],
                   "mode": "prepared" if verify_copy is None else "verified-copy",
                   "shots": len(form["shots"]), "format": "VIDEO.md v1", "media": False,
                   "fields": {k: sum(bool(r[k]) for r in selection["shots"]) for k in KEYS},
                   "files": {k: bytes_id(t.encode("utf-8")) for k, t in files.items()}})
    write_doc(out / "receipt.json", record)
    receipt_page(out, record, files, lang)
    return record


def receipt_page(out, record, files, language):
    checked = record["mode"] == "verified-copy"
    title = ("Copy verified", "副本相符") if checked else ("Inspect the exchange files", "核对交接文件")
    body = heading("VIDEO.md · 02", dual(*title),
                   dual("Exact local comparison only. No files have been sent. Check any text, rights and source match separately.",
                        "只比对了本地文件，没有发送。请逐项核对文字、素材对应关系与使用许可。"))
    body += '<p class="group panel">' + pill(f"{record['shots']} shots", f"{record['shots']} 镜")
    body += (pill("Includes source fingerprint", "含原片指纹", True) if record["include_fingerprint"]
             else pill("Source fingerprint omitted", "未含原片指纹"))
    body += pill("No media", "没有媒体文件") + "</p>"
    if not checked:
        body += '<p class="panel">' + dual(
            "Only the exchange/ directory holds the files below. Each shot has a new note. Keep the selection, receipt and review pages separate.",
            "下列文件在 exchange/ 内，每镜重新生成一页。选择表、回执和审阅页另留本地。") + "</p>"
    for name, text in files.items():
        opened = "" if name.startswith("video/shots/") else " open"
        body += (f'<details class="panel stack"{opened}><summary>{h(name)}</summary><pre class="mono">{h(text)}</pre>'
                 f'<p class="meta mono">{h(record["files"][name])}</p></details>')
    pg(out, *title, language, body, css="pre{white-space:pre-wrap;overflow-wrap:anywhere;font-size:.88rem}summary{font-weight:650;cursor:pointer}")


def selection_page(out, sheet, form, language):
    body = heading("VIDEO.md · 01", dual("Choose what travels", "选择要交给对方的内容"),
                   dual("Start with cut times. Add only checked observations, story beats and camera moves. Empty fields stay out.",
                        "默认只带镜头时间。逐条补入已核对的画面、叙事作用和运镜，留空的字段不会带走。"))
    body += '<section class="panel row">' + pill("Local working page", "本地工作页", True)
    body += '<p class="grow">' + dual("The reference notes on this page stay local. Never forward this page or the selection file.",
                            "本页会展示原笔记，供本地对照。请勿转发本页或选择文件。") + "</p></section>"
    titles = {"story": ("Story beat", "叙事作用"), "seen": ("Visible event", "画面事实"),
              "camera": ("Observed camera motion", "可核对的运镜")}
    for index, row in enumerate(sheet["shots"]):
        body += (f'<article class="panel stack"><div class="row"><h2 class="mono">#{index+1:02d}</h2>'
                 f'<span class="mono">[{row["start"]}, {row["end"]})</span></div>')
        body += '<div class="twos"><div class="stack"><h3>' + dual("Local notes", "本地原笔记") + "</h3>"
        for key, label in (("role", ("Role", "作用")), ("observed", ("Observed", "可见")), ("framing", ("Framing", "构图"))):
            body += '<div><span class="meta">' + dual(*label) + '</span><p>' + h(row[key] or "—") + "</p></div>"
        body += '</div><div class="stack"><h3>' + dual("For the timeline", "写入时间表") + "</h3>"
        for key, label in titles.items():
            body += (f'<label for="s-{index}-{key}">{dual(*label)}'
                     f'<input id="s-{index}-{key}" type="text" maxlength="{LIMIT}" autocomplete="off" spellcheck="false"></label>')
        body += "</div></div></article>"
    body += '<section class="panel stack"><h2>' + dual("Before saving", "保存前复核") + "</h2>"
    body += '<p>' + dual("Times are in seconds. The export includes duration, language and the constant frame rate if known. Leave out private details and guesses.",
                          "输出含秒数时间线、时长、语言和已知的恒定帧率。去掉私人信息和猜测。") + "</p>"
    body += '<label class="group"><input id="finger" type="checkbox">' + dual(
        "Include the source SHA-256 for matching. This can identify the exact file.",
        "带上原片 SHA-256 方便重连。这个指纹可以识别同一文件。") + "</label>"
    body += '<p id="status" class="meta" aria-live="polite"></p>'
    body += '<label class="group"><input id="review" type="checkbox">' + dual(
        "I checked the selected text and fingerprint setting.", "已核对所选文字及指纹选项。") + "</label>"
    body += '<button id="save" class="primary" disabled>' + dual("Save selection", "保存选择文件") + "</button>"
    body += '<p class="meta">' + dual("Use the saved JSON with handoff --selection to prepare a fresh exchange folder. Nothing is uploaded.",
                                      "把下载的 JSON 交给 handoff --selection 生成新目录。不会上传文件。") + "</p></section>"
    pg(out, "Choose timeline notes", "选取交接字段", language, body,
       css=".twos{display:grid;grid-template-columns:1fr 1.2fr;gap:24px}.twos>div{min-width:0}.twos>div+div{border-left:1px solid var(--line);padding-left:22px}.twos label{display:block}.twos input{margin-top:5px}.twos [aria-invalid=true]{border:2px solid #a03412}label.group{display:flex;flex-wrap:nowrap} @media(max-width:720px){.twos{grid-template-columns:1fr}.twos>div+div{border:0;padding:0}}",
       payload=form, script=SCRIPT)


SCRIPT = r"""
const keys=["story","seen","camera"], controls=data.shots.flatMap((r,i)=>keys.map(k=>[$("s-"+i+"-"+k),r,k]));
function update(reset) {
 if(reset)$("review").checked=false;
 let n=0,valid=true;
 for(const [box,row,k] of controls) {
  const v=box.value.trim();
  const bad=/[\p{Cc}\p{Cf}\p{Cs}|<>\\\x60\u2028\u2029]|[a-z][a-z0-9+.-]*:\/\/|www\.|mailto:|(?:^|\s)(?:[~\/]|\.\.?\/)|[^\s@]+@[^\s@]+|[a-z0-9_-]{38,}/iu.test(v);
  box.setAttribute("aria-invalid",String(bad));
  row[k]=v;
  if(v)n++;
  valid=valid&&!bad;
 }
 data.include_fingerprint=$("finger").checked;
 data.reviewed=$("review").checked;
 $("save").disabled=!valid||!data.reviewed;
 $("status").textContent=valid?tr(n+" filled fields across "+data.shots.length+" shots.",data.shots.length+" 镜，填写 "+n+" 个字段。"):
  tr("Check the marked fields. Remove links, private identifiers, paths or formatting symbols.",
     "检查标出的字段，删除链接、私人标识、路径或格式符。");
}
for(const [box] of controls)box.addEventListener("input",()=>update(true));
$("finger").addEventListener("change",()=>update(true));
$("review").addEventListener("change",()=>update(false));
document.addEventListener("localechange",()=>update(false));
$("save").addEventListener("click",()=>{
 update(false);
 if(!$("save").disabled)saveJSON("selection-"+data.basis.slice(7,17)+".json",data);
});
update(true);
"""
