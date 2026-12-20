"""Check the six published picture streams, frame counts and stated arithmetic.

Uses ffprobe and the Python standard library. No account, requests or writes.
Receipt amounts are transcriptions. A file inspection cannot verify a payment.
"""
import csv
import hashlib
import json
import subprocess
from decimal import Decimal
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent
FILES = {
    "lantern-first.mp4": (480, 864),
    "lantern-retry.mp4": (480, 864),
    "hook-480.mp4": (480, 480),
    "hook-768.mp4": (768, 768),
    "hook-square.mp4": (480, 480),
    "hook-portrait.mp4": (768, 1344),
}


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def inspect(name):
    data = subprocess.check_output([
        "ffprobe", "-v", "error", "-protocol_whitelist", "file", "-count_frames",
        "-show_entries", "stream=codec_type,codec_name,width,height,nb_read_frames,"
        "avg_frame_rate,duration_ts,time_base", "-of", "json", str(HERE / name)
    ], stdin=subprocess.DEVNULL, timeout=30)
    streams = json.loads(data)["streams"]
    require(len(streams) == 1 and streams[0]["codec_type"] == "video", name)
    return streams[0]


def main():
    sums = json.loads((HERE / "sha256.json").read_text(encoding="utf8"))
    require(set(sums) == set(FILES) | {"lantern.png", "hook.jpg", "takes.csv"}, "manifest")
    for name, expected in sums.items():
        p = HERE / name
        require(p.is_file() and not p.is_symlink() and p.stat().st_size < 5_000_000, name)
        require(hashlib.sha256(p.read_bytes()).hexdigest() == expected, name)
    with (HERE / "takes.csv").open(encoding="utf8", newline="") as ledger:
        rows = list(csv.DictReader(ledger))
    require(len(rows) == len(FILES) and {r["file"] for r in rows} == set(FILES), "six takes")
    generation = Decimal(0)
    for row in rows:
        name = row["file"]
        s = inspect(name)
        dims = s["width"], s["height"]
        require(dims == FILES[name] == (int(row["width"]), int(row["height"])), name)
        duration = int(s["duration_ts"]) * Fraction(s["time_base"])
        fps = Fraction(s["avg_frame_rate"])
        frames = int(s["nb_read_frames"])
        require(fps == 24 and frames == 124 and duration == frames / fps, name)
        require((frames, fps) == (int(row["frames"]), int(row["fps"])), name)
        require(abs(duration - Fraction(row["duration_seconds"])) < Fraction(1, 1_000_000), name)
        extra = frames - fps * int(row["request_seconds"])
        require(extra == 4 and row["audio_removed"] == "yes", name)
        generation += Decimal(row["charged_usd"])
        print(f"{name:20} {dims[0]}x{dims[1]}  {frames} frames  {duration} s  +{extra} frames  silent")
    tools = sum(map(Decimal, ("0.02", "0.15", "0.08", "0.02")))
    require(generation == Decimal("0.390"), "generation total")
    print(f"Recorded USD  generation {generation}  separate tools {tools}  total {generation + tools}")


if __name__ == "__main__":
    main()
