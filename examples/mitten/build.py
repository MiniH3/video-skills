"""Build the paper scene from the editable timing sheet. No uploads or generation."""
import argparse
import csv
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
from vkit.adapt import adaptation
from vkit.board import coverage_form, storyboard
from vkit.core import Problem, ensure, package, read_doc, write_doc, write_text


def build(out, language, source):
    def t(en, zh):
        return zh if language == "zh" else en

    nell, ivo = t("Nell", "小宁"), t("Ivo", "阿禾")
    line = t("Found it?", "找到了吗？")
    with source.open(encoding="utf-8-sig", newline="") as fp:
        rows = list(csv.DictReader(fp))
    ensure([r["shot_id"] for r in rows] == list("ABCD"), "Keep four shots A–D")
    story = t("The dryer stops. Nell lifts a single red mitten from the laundry basket.\n\n"
              "Ivo calls from behind the curtain, “Found it?”\n\n"
              "Nell turns the mitten inside out. A paper star falls onto the counter.",
              "烘干机停了。小宁从衣篮里拎出一只红手套。\n\n"
              "帘子后面，阿禾问，「找到了吗？」\n\n"
              "小宁把手套翻过来。一颗纸星星掉在柜台上。")
    text = out / "scene.txt"
    write_text(text, story + "\n")
    index = out / "01-source"
    index.mkdir()
    adaptation(text, index, rights="licensed-for-edit", language=language)
    spec = read_doc(index / "brief.json")
    spec.update(title=t("The missing star", "星星到哪儿去了"),
                goal=t("Keep Ivo off screen. Reveal the star only in D.", "阿禾只出声。D 镜才揭晓。"),
                audience=t("Short drama viewers", "短剧观众"), total_frames=288,
                locked_text=[line], beats=[])
    state = {}
    start = 0
    reasons = [t("Start on a sound ending", "先听机器停下"), t("Let the question come from off screen", "把问题留给画外"),
               t("Keep the hand in view", "跟住手的动作"), t("Give the reveal four seconds", "给谜底留四秒")]
    props = [t("Dryer", "烘干机"), t("Red mitten", "红手套"), t("Red mitten", "红手套"), t("Paper star", "纸星星")]
    for i, row in enumerate(rows):
        stop = int(row["end_exclusive"])
        ensure(int(row["start_frame"]) == start < stop and int(row["fps"]) == 24,
               "A gap, overlap or frame rate change needs review / 检查空档、重叠和帧率")
        expected = ("Nell" if i in (1, 2) else "", "Ivo" if i == 1 else "", "offscreen" if i == 1 else "")
        ensure((row["visible"], row["speaker"], row["voice_position"]) == expected,
               "Keep Nell visible and Ivo off screen in B / B 镜只看见小宁，阿禾画外说话")
        ensure(row["source_ids"] == ("S1", "S1+S2", "S3", "S3")[i], "Check the source mapping")
        sources = ["T" + k[1:].zfill(3) for k in row["source_ids"].split("+")]
        new_state = {t("Star", "星星"): t("Visible", "可见") if i == 3 else t("Hidden", "不可见")}
        roles = [nell] if row["visible"] else []
        beat = dict(id=row["shot_id"], reason=reasons[i], frames=stop-start, location=t("Laundry", "洗衣房"),
                    assets=[props[i], *roles], on_screen=row["action_" + language],
                    cast=dict(visible=roles, offscreen=[ivo] if i == 1 else []),
                    entry=state, exit=new_state, sound=t("Motor winds down", "电机停转") if i == 0 else "")
        beat["from"] = sources
        if i == 1:
            beat["turns"] = [dict(speaker=ivo, text=line, start=12, end=48, timing="draft")]
        spec["beats"].append(beat)
        start, state = stop, new_state
    ensure(start == 288 and int(rows[-1]["start_frame"]) == 192, "Keep the reveal at frame 192 and end at 288")
    write_doc(out / "rewrite.json", spec)
    stage = out / "02-script"
    stage.mkdir()
    scene = adaptation(text, stage, rights="licensed-for-edit", brief=out / "rewrite.json", language=language)
    layout = coverage_form(scene["digest"], scene["beats"])
    for shot, framing, subject, a, b in zip(layout["shots"], ("wide", "medium", "close", "detail"),
                                          ("place", "person", "object", "object"),
                                          ([45, 55], [38, 52], [50, 49], [48, 36]),
                                          ([45, 55], [38, 42], [54, 49], [48, 72])):
        shot.update(framing=framing, shape=subject, focus=a, to=b)
    write_doc(out / "directed.json", layout)
    final = out / "03-board"
    final.mkdir()
    storyboard(stage / "beats.json", final, coverage=out / "directed.json", language=language)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--language", choices=("en", "zh"), default="en")
    parser.add_argument("--sheet", type=Path, default=HERE / "shots.csv")
    args = parser.parse_args()
    try:
        with package(args.out) as tmp:
            build(tmp, args.language, args.sheet)
    except (Problem, ValueError, KeyError, OSError) as exc:
        parser.error(str(exc) if isinstance(exc, Problem) else "Check the CSV and choose a new output folder")
    print(args.out / "03-board" / "index.html")
    print("Paper rehearsal. Time the spoken line separately. / 纸面预演，台词时长还要实读。")
