"""Recount the 2026-12 snapshot without a network connection or credentials."""
import csv
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median

base = Path(__file__).resolve().parent


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if len(rows) != len({r["repository"].lower() for r in rows}):
        raise ValueError("Repeated repository in " + path.name)
    return rows


projects = read(base.parent / "catalog/projects.csv")
promo = read(base / "data/product-video.csv")
weeks = ["week_2026_" + s for s in ("11_15", "11_22", "11_29", "12_06")]
complete = []
for row in projects:
    counts = [row[key] for key in weeks]
    if row["created"] < "2026-11-15":
        if not all(c.isdecimal() for c in counts):
            raise ValueError(row["repository"])
        row["stars"] = sum(map(int, counts))
        complete.append(row)
    elif any(counts):
        raise ValueError("A partial window should be blank")

print("Projects", len(projects), "deliverables", len({r["deliverable_zh"] for r in projects}))
print("Promo", len(promo), sorted(Counter(r["primary_use"] for r in promo).items()))
for scope, rows in (("all", complete),
                    ("skills", [r for r in complete if r["format"] == "skill"]),
                    ("new shots", [r for r in complete if r["path"] == "new-shots"])):
    groups = defaultdict(list)
    for row in rows:
        groups[row["deliverable_zh"]].append(row["stars"])
    print(scope, len(rows))
    for key, numbers in sorted(groups.items(), key=lambda x: -median(x[1])):
        if len(numbers) >= 5:
            print(key, len(numbers), median(numbers))

# All formats, including projects that assemble existing material.
sales = [r for r in complete if r["deliverable_zh"] == "商品图或商品页做销售视频"]
print("Product photos or listings, all formats / 商品图或商品页，所有形式", len(sales))
for row in sorted(sales, key=lambda r: (-r["stars"], r["repository"].casefold())):
    print(row["repository"], " + ".join(row[k] for k in weeks), "=", row["stars"])
