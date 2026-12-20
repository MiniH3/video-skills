"""Search the 130-project reading list using only this checkout. No network access."""
from collections import Counter, defaultdict
from pathlib import Path
import argparse
import csv
import json
import re
import sys


HERE = Path(__file__).resolve().parent
METHODS = {
    "guide": ("Project guide", "项目说明"),
    "source": ("Source review", "源码阅读"),
    "sample": ("Example review", "查看样例"),
    "interface": ("Interface guide", "接口说明"),
    "terms": ("Check the terms", "核对条款"),
    "local": ("Local tool check", "本机局部实测"),
}


def read(path):
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def require(ok, what):
    if not ok:
        raise ValueError("Check " + what)


def task_id(text):
    match = re.fullmatch(r"(?:task-)?([0-9]{1,2})", text)
    if not match or not 1 <= int(match[1]) <= 24:
        raise argparse.ArgumentTypeError("Choose 01–24 / 请选择 01 至 24")
    return f"task-{int(match[1]):02}"


def load():
    rows = read(HERE / "selection.csv")
    evidence = read(HERE / "sources.csv")
    cases = read(HERE.parent / "catalog/workflows.csv")
    index = {r["repository"].casefold() for r in read(HERE.parent / "catalog/projects.csv")}
    names = {r["repository"] for r in rows}
    tasks = {c["id"] for c in cases}
    require(len(names) == len(rows) == 130 and len(evidence) == 322, "scope")
    require(len(tasks) == len(cases) == 24 and len(index) == 287, "index")
    lookup = defaultdict(list)
    for e in evidence:
        repo = e["repository"]
        pin = e["revision"]
        prefix = f"https://github.com/{repo}/blob/{pin}/"
        require(repo in names and re.fullmatch(r"[0-9a-f]{40}", pin), "project")
        require(re.fullmatch(r"[a-zA-Z0-9_.-]+/[a-zA-Z0-9_.-]+", repo), "name")
        require(e["source"].startswith(prefix) and re.search(r"#L\d+(?:-L\d+)?$", e["source"]), "pointer")
        require(re.fullmatch(r"[0-9a-f]{64}", e["sha256"]), "source digest")
        lookup[repo].append(e)
    require(len({e["source"] for e in evidence}) == len(evidence), "duplicate pointers")
    first = Counter()
    for item in rows:
        repo = item["repository"]
        pins = lookup[repo]
        require(item["source"] in {s["source"] for s in pins}, repo)
        require({s["revision"] for s in pins} == {item["reviewed_commit"]}, repo)
        require(re.fullmatch(r"[a-f0-9]{40}", item["observed_2026_12_19"]), "observation")
        require(item["method"] in METHODS and all(item["use_and_check_" + x] for x in ("en", "zh")), repo)
        choices = item["shortlist"].split()
        require(set(choices) <= set(item["tasks"].split()) <= tasks, "task membership")
        require(item["index_2026_12_15"] == ("yes" if repo.casefold() in index else "no"), "overlap")
        first.update(choices)
    require(set(first) == tasks and min(first.values()) >= 2, "shortlists")
    return rows, lookup, cases


def counts(rows, lookup):
    print("Projects / 项目", len(rows))
    print("Pointers / 原文定位", sum(len(v) for v in lookup.values()))
    print("In the 287 / 原索引交集", sum(r["index_2026_12_15"] == "yes" for r in rows))
    print("New head on Dec 19 / 后续提交不同",
          sum(r["reviewed_commit"] != r["observed_2026_12_19"] for r in rows))
    print("Task links / 任务关联", sum(len(r["tasks"].split()) for r in rows))
    print("Review basis / 依据", dict(sorted(Counter(r["method"] for r in rows).items())))


def browser_line(rows, cases):
    """Rebuild the one self-contained data line in catalog/explore.html."""
    payload = {
        "tasks": {c["id"][-2:]: [c["result_en"], c["result_zh"]] for c in cases},
        "methods": METHODS,
        "notes": [[r["repository"], r["method"], r["use_and_check_en"], r["use_and_check_zh"],
                   r["source"], r["observed_2026_12_19"] != r["reviewed_commit"],
                   [x[-2:] for x in r["tasks"].split()], [x[-2:] for x in r["shortlist"].split()]]
                  for r in rows],
    }
    text = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    return "const taskReading=" + text.replace("<", r"\u003c") + ";"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--task", type=task_id, help="Task number 01–24")
    ap.add_argument("--all", action="store_true", help="For a task, include the longer list")
    ap.add_argument("--search", help="Literal text in project name or editorial notes")
    ap.add_argument("--method", choices=sorted(METHODS))
    ap.add_argument("--sources", action="store_true", help="Show every source link for a match")
    ap.add_argument("--zh", action="store_true")
    ap.add_argument("--check", action="store_true", help="Verify local references and print totals")
    ap.add_argument("--browser-data", action="store_true", help="Print the browser data line to standard output")
    args = ap.parse_args(argv)
    rows, lookup, cases = load()
    if args.browser_data:
        print(browser_line(rows, cases))
        return 0
    if args.check:
        page = (HERE.parent / "catalog/explore.html").read_text(encoding="utf-8")
        existing = [line for line in page.splitlines() if line.startswith("const taskReading=")]
        require(existing == [browser_line(rows, cases)], "embedded project notes")
        counts(rows, lookup)
        return 0
    suffix = "zh" if args.zh else "en"
    if not (args.task or args.method or args.search):
        for item in cases:
            print(item["id"][-2:], item["result_" + suffix])
        print("python3 -ISB research/choose.py --task 08" + (" --zh" if args.zh else ""))
        return 0
    hits = 0
    for row in rows:
        if args.task and args.task not in row["tasks" if args.all else "shortlist"].split():
            continue
        if args.method and row["method"] != args.method:
            continue
        repo = row["repository"]
        haystack = " ".join([repo, row["use_and_check_en"], row["use_and_check_zh"]])
        if args.search and args.search.casefold() not in haystack.casefold():
            continue
        changed = row["reviewed_commit"] != row["observed_2026_12_19"]
        note = (" · 后续有变更" if args.zh else " · later revision") if changed else ""
        print(repo, "·", METHODS[row["method"]][int(args.zh)] + note)
        print("  " + row["use_and_check_" + suffix])
        for link in lookup[repo] if args.sources else [row]:
            print("  " + link["source"])
        hits += 1
    if not hits:
        print("没有匹配。可加 --all 或换关键词。" if args.zh else "No match. Try --all or another term.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
