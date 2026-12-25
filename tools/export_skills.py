"""Export one or more standalone local skills. No downloads, credentials or installation."""
import argparse
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from vkit.cli import SKILLS
from vkit.core import Problem, ensure, package

# Keep each local skill usable when copied on its own. No paid client or downloader.
COMMON = "__init__ cli core cuts doctor exchange media review shots".split()
EDIT = "compare_page edit plan".split()
STORY = "adapt plan read_ui rehearsal roles".split()
SWAP = EDIT + ["pickup", "scenes"]
MODULES = {
    "video-breakdown": ["handoff", "neighbors"],
    "video-remake": EDIT + "landmarks mark_ui new_cut remake rhythm_io".split(),
    "video-adaptation": STORY,
    "video-storyboard": STORY + ["board", "board_import", "one_panel"],
    "product-shot": EDIT + ["framing", "product"],
    "shot-retake": SWAP,
    "ad-hook-swap": SWAP + ["hook_page", "hooks"],
}
BASICS = ("SKILL.md", "agents/openai.yaml", "references/guide.zh.md", "scripts/run.py")
HOME = "https://github.com/MiniH3/video-skills"


def copy(source, target):
    ensure(source.is_file() and source.resolve() == source and not source.is_symlink(),
           "Use an intact checkout without linked files")
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("xb") as out:
        out.write(source.read_bytes())


def export(target, names):
    ensure(len(set(names)) == len(names) and names and set(names) <= set(SKILLS),
           "Choose distinct local skills")
    with package(target) as tmp:
        for name in names:
            folder = tmp / name
            src = ROOT / "skills" / name
            for file in BASICS:
                copy(src / file, folder / file)
            if name not in ("product-shot", "shot-retake"):
                copy(src / "references/format.md", folder / "references/format.md")
            runtime = folder / "scripts/runtime/vkit"
            for mod in COMMON + MODULES[name]:
                copy(HERE / "vkit" / (mod + ".py"), runtime / (mod + ".py"))
            copy(ROOT / "LICENSE", folder / "LICENSE")
            (folder / "NOTICE.txt").write_text(
                "MiniH3 video-skills contributors. " + HOME + "\n"
                "Original code and configuration under MIT, see LICENSE.\n"
                "Original instructions under CC BY 4.0. https://creativecommons.org/licenses/by/4.0/\n"
                "External materials and brands are excluded. " + HOME + "/blob/main/RIGHTS.md\n",
                encoding="utf8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True, type=Path, help="A new directory")
    choice = parser.add_mutually_exclusive_group(required=True)
    choice.add_argument("--all", action="store_true", help="All seven local production skills")
    choice.add_argument("--skill", choices=sorted(SKILLS), action="append", help="Repeat to select more")
    args = parser.parse_args()
    names = sorted(SKILLS) if args.all else args.skill
    try:
        export(args.out, names)
    except (Problem, OSError) as e:
        parser.error(str(e) if isinstance(e, Problem) else "Check the checkout and choose a new destination")
    print("Exported", ", ".join(names))
    print("Inspect the directories before installing. / 请检查目录后再自行安装。")


if __name__ == "__main__":
    main()
