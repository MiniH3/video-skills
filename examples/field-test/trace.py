"""Follow one actual take through the breakdown and remake planners. Never generate or upload."""
import argparse
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
from vkit.core import Problem, ensure, file_id, package, read_doc, write_doc
from vkit.shots import breakdown
from vkit.remake import remake


def trace(root, language):
    def t(en, zh):
        return zh if language == "zh" else en

    clip = HERE / "lantern-retry.mp4"
    # Apply these human observations only to the exact reviewed, silent video.
    expected = read_doc(HERE / "sha256.json")[clip.name]
    ensure(file_id(clip) == "sha256:" + expected, "Wrong clip for these notes")
    draft, reviewed, plan, route = (root / name for name in
                                    ("01-draft", "02-checked", "03-plan", "04-action"))
    for folder in (draft, reviewed, plan, route):
        folder.mkdir()
    first = breakdown(clip, draft, rights="reference-only", language=language)
    ensure(len(first["shots"]) == 1 and first["shots"][0]["end"] == 124,
           "The detector disagrees with the review. Check frames before carrying notes forward.")
    edits = read_doc(draft / "edits.json")
    edits["confirm_cuts"] = True
    edits["notes"][0].update(
        observed=t("One orange lamp, BAY 12 label, slider at right. Panel and slider both grow in frame.",
                   "一盏橙色灯，型号 BAY 12，滑块在右侧。面板和滑块在画面里都变大。"),
        inferred=t("Likely a camera move. No evidence of a telescoping mechanism.",
                   "更像相机推近。看不出有伸缩机构。"),
        sound=t("Audio removed for publication. Original music cannot be checked in this copy.",
                "发布前去声，这份文件无法验证原片的音乐。"),
        framing=t("One shot. Move closer until about frame 72, then hold.", "连续一镜。约到第 72 帧推近完毕，随后停稳。"),
        role=t("Read the label at the end.", "在末尾看清标签。"))
    write_doc(root / "editor-notes.json", edits)
    sheet = breakdown(clip, reviewed, previous=first, edits=edits)
    remake(plan, table=sheet, language=language)
    brief = read_doc(plan / "brief.json")
    brief.update(title=t("Same rhythm, different prop", "同一节拍，换道具"),
                 new_goal=t("Film an original notebook cover", "拍自制笔记本封面"),
                 locks=[t("One continuous shot", "连续一镜"), t("No copied frames or soundtrack", "不用原参考的画面和声音")])
    brief["shots"][0].update(action="reshoot",
                             keep=[t("Approach, then pause", "缓慢靠近后停住")],
                             change=t("Keep the notebook closed. Move only the camera. Hold the label in view.",
                                      "笔记本保持合上。只移动相机，最后停住让封面标记完整入画。"))
    path = root / "new-action.json"
    write_doc(path, brief)
    remake(route, table=sheet, brief=path, language=language)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--language", choices=("en", "zh"), default="en")
    args = parser.parse_args()
    try:
        with package(args.out) as tmp:
            trace(tmp, args.language)
    except (Problem, OSError) as exc:
        parser.error(str(exc) if isinstance(exc, Problem) else "Check the checkout and use a new folder")
    print(args.out / "02-checked" / "shots.csv")
    print(args.out / "04-action" / "index.html")
    print("Plan only. No new footage. / 只生成节拍计划，未拍新片。")
