"""Compare user-labelled motion beats across trims without recognizing people or actions."""
from __future__ import annotations

from .core import digest, ensure, fields, seal, sentence, whole
from .review import dual, h, pill


def template(basis, rows):
    entries = [{"shot": row["id"], "asset": row["candidate"],
                "points": [{"label": "", "expected": None, "take_frame": None, "tolerance": 0}]}
               for row in rows if row["action"] == "replace"]
    return {"schema": "vs/landmarks-1", "basis": basis, "takes": entries}


def fit(row, count, marks):
    """Intersect each event's tolerance with the trims which keep the event inside the shot."""
    n = row["end"]-row["start"]
    first,last = 0,count-n
    for point in marks:
        pos = point["take_frame"]
        ideal = pos + row["start"] - point["expected"]
        first = max(first, ideal-point["tolerance"], pos-n+1)
        last = min(last, ideal+point["tolerance"], pos)
    possible = bool(marks) and first<=last
    return {"shot":row["id"], "current_in":row["in"], "take_count":count,
            "marked":bool(marks), "feasible_inclusive":[first,last] if possible else None,
            "suggested_in":min(last,max(first,row["in"])) if possible else None}


def check(basis, rows, inputs, doc, context):
    fields(doc, ("schema", "basis", "takes"), label="landmarks")
    ensure(doc["schema"] == "vs/landmarks-1" and doc["basis"] == basis,
           "Motion marks require the same reviewed timeline")
    edited = [row for row in rows if row["action"] == "replace"]
    takes = doc["takes"]
    ensure(isinstance(takes, list) and edited and len(takes) == len(edited),
           "Keep every replacement in order, even when its point list is empty")
    notes, unmarked, options = [], [], []
    for take, row in zip(takes, edited):
        fields(take, ("shot", "asset", "points"), label="marked take")
        ensure(take["shot"] == row["id"] and take["asset"] == row["candidate"],
               "These marks belong to a different take or shot")
        available = inputs[row["id"]][1]["count"]
        a,b = row["start"],row["end"]
        low,high = row["in"],row["in"] + b-a
        labels = set()
        marks = take["points"]
        ensure(isinstance(marks, list), "Provide a list of motion marks")
        if not marks:
            unmarked.append(take["shot"])
        for mark in marks:
            fields(mark, ("label", "expected", "take_frame", "tolerance"), label="motion mark")
            label = sentence(mark["label"], "observable event", 150)
            ensure(label not in labels, "Use distinct event labels within each shot")
            labels.add(label)
            frame = whole(mark["expected"], "absolute timeline frame")
            pos = whole(mark["take_frame"], "full take frame")
            tolerance = whole(mark["tolerance"], "frame tolerance")
            ensure(a <= frame < b and pos < available, "A motion mark is outside the shot or take")
            ensure(tolerance < b-a, "Keep the frame tolerance smaller than the shot")
            projected = a + pos - low
            delta = projected - frame
            inside = low <= pos < high
            passed = inside and abs(delta) <= tolerance
            status = "match" if passed else ("shifted" if inside else "trimmed-out")
            notes.append({"shot": row["id"], "label": label, "asset": row["candidate"],
                          "expected": frame, "take_frame": pos, "projected": projected,
                          "delta": delta, "tolerance": tolerance, "status": status})
        options.append(fit(row,available,marks))
    ensure(notes, "Provide a checked motion mark or omit --landmarks")
    off = sum(mark["status"] != "match" for mark in notes)
    return seal({"schema": "vs/mark-check-1", "basis": basis, "context": context,
                 "input": digest(doc), "kind": "supplied-frame-labels", "points": notes,
                 "unchecked_replacements": unmarked, "trims":options, "mismatches": off, "ok": off == 0,
                 "visual_review": "pending"})


def panel(marks=None):
    title = dual("Action timing", "动作节拍")
    body = f'<section class="panel stack"><h2>{title}</h2>'
    if marks is not None:
        body += '<div class="group">'
        body += (pill("Check the trim", "检查入点", True) if not marks["ok"]
                 else pill("Supplied marks fit", "已标注位置吻合"))
        if marks["unchecked_replacements"]:
            body += pill("Some takes have no marks", "部分候选没有标记", True)
        body += '<a href="timing.json" download>timing.json</a></div>'
        body += '<p>' + dual("These times come from supplied labels. Check the performance by eye.",
                             "这里核对的是所填帧号。动作是否成立仍需看画面。") + '</p>'
        for p in marks["points"]:
            diff = p["delta"]
            status = (dual("Outside the trim", "落在裁去的部分") if p["status"]=="trimmed-out" else
                      dual(f"{abs(diff)} early", f"提前 {abs(diff)} 帧") if diff < 0 else
                      dual(f"{diff} late", f"晚 {diff} 帧") if diff > 0 else dual("On time","对齐"))
            body += f'<div class="row"><div><code>{h(p["shot"])}</code> {h(p["label"])}</div>'
            body += f'<div>F{p["expected"]} → F{p["projected"]} · {status} · ±{p["tolerance"]}</div></div>'
        for row in marks["trims"]:
            if not row["marked"] or row["suggested_in"] == row["current_in"]:
                continue
            before,after = row["current_in"],row["suggested_in"]
            advice = (dual("Moving the trim alone cannot satisfy all marked events.",
                           "仅调整入点无法同时对齐所有动作。") if after is None else
                      dual(f"Try changing in from {before} to {after}. Review both ends before cutting.",
                           f"可尝试将 in 从 {before} 调至 {after}。剪辑前复核首尾两端。"))
            body += f'<p class="hint"><code>{h(row["shot"])}</code> {advice}</p>'
    else:
        body += '<p>' + dual("No action timings have been checked.", "尚未核对动作发生的帧号。") + '</p>'
    body += '<p class="meta">' + dual("Enter expected as a zero-based frame on the full timeline and take_frame as a zero-based frame in the uncut candidate. Use an empty list for an unmarked take.",
              "expected 填整条时间线的帧号，take_frame 填未剪候选中的帧号。都从 0 开始，未标记的候选用空列表。") + '</p>'
    body += '<a href="landmarks.template.json" download>' + dual("Get a blank mark sheet","下载空白动作表") + '</a>'
    return body + '</section>'
