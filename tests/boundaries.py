"""Evaluate exact shot boundaries. A credited dissolve candidate is not a hard cut."""
from pathlib import Path
import argparse
import json
import sys
import time
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from vkit.cuts import detect
from vkit.media import inspect_media
from vkit.core import file_id, write_doc

METHODS = [("ffmpeg", None), ("content", None), ("adaptive", None),
           ("content", 1), ("adaptive", 1), ("review", None)]


def score(predicted, truth, tolerance=0):
    # Sorted one-to-one matching for disjoint centers and a constant ± tolerance.
    reference = list(truth["cuts"])
    transitions = list(truth.get("transitions", []))
    hits, fp, within, near = [], [], [], []
    for frame in predicted:
        candidates = [i for i in reference if abs(i - frame) <= tolerance]
        if candidates:
            match = candidates[0]
            hits.append([match, frame])
            reference.remove(match)
            continue
        window = next(([start, stop] for start, stop in transitions if start <= frame < stop), None)
        if window is not None:
            within.append(frame)
            transitions.remove(window)
        else:
            fp.append(frame)
    return dict(matched=hits, missed=reference, extra=fp,
                transition_found=within, transition_missed=transitions)


def aggregate(rows, key="exact"):
    tp, fp, fn = (sum(len(r[key][name]) for r in rows) for name in ("matched", "extra", "missed"))
    return {"match": tp, "extra": fp, "missed": fn,
            "precision": (round(tp / (tp + fp), 4) if tp + fp else None),
            "recall": (round(tp / (tp + fn), 4) if tp + fn else None),
            "transition_found": sum(len(r[key]["transition_found"]) for r in rows),
            "transition_missed": sum(len(r[key]["transition_missed"]) for r in rows)}


def evaluate(folder, split, methods=METHODS):
    truth = json.loads((folder / "truth.json").read_text())
    cases = [(name, row) for name, row in truth.items() if row["sample"] == split]
    records = []
    for name, row in cases:
        path = folder / (name + ".mkv")
        m = inspect_media(path)
        assert m["count"] == row["count"]
        for method, length in methods:
            start = time.monotonic()
            r = detect(path, m, method, minimum=length)
            predictions = r["cuts"]
            item = {"input": name, "asset": m["asset"],
                    "method": method + (f"-{length}" if length else ""),
                    "seconds": round(time.monotonic() - start, 4), "truth": row["cuts"],
                    "cuts": predictions, "exact": score(predictions, row),
                    "within_one": score(predictions, row, 1)}
            if method == "review":
                item["review_hints"] = r["transitions"]
                item["raw_proposals"] = r["candidates"]
            records.append(item)
        print(name, row["cuts"], "→", [r["cuts"] for r in records[-len(methods):]])
    methods = sorted({r["method"] for r in records})
    total = {k: aggregate([r for r in records if r["method"] == k]) for k in methods}
    relaxed = {k: aggregate([r for r in records if r["method"] == k], "within_one") for k in methods}
    print("Exact / extra / missed", {k: (v["match"], v["extra"], v["missed"]) for k, v in total.items()})
    return dict(split=split, truth_digest=file_id(folder / "truth.json"), results=records, exact=total,
                within_one=relaxed)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("split", choices=["diagnostic", "held-out", "creative"])
    parser.add_argument("output", type=Path)
    opts = parser.parse_args()
    write_doc(opts.output, evaluate(opts.folder, opts.split))
