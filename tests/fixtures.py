"""Small deterministic original cut and continuity fixtures. Python 3.10+ with FFmpeg."""
from pathlib import Path
import argparse
import json
import math
import subprocess

# Each block is (picture, number of frames). Names describe a change, not a model label.
# A flash stays in the current shot. A purposeful 1-frame insert has two edit points.
DIAGNOSTICS = {
    "hard": dict(blocks=[("night", 24), ("day", 24), ("red", 24)], cuts=[24, 48]),
    "still": dict(blocks=[("poster", 72)], cuts=[]),
    "flash": dict(blocks=[("night", 32), ("white", 1), ("night", 39)], cuts=[]),
    "brief": dict(blocks=[("night", 32), ("day", 4), ("night", 36)], cuts=[32, 36]),
    "motion": dict(blocks=[("pan", 72)], cuts=[]),
    "hue": dict(blocks=[("teal", 36), ("brick", 36)], cuts=[36]),
    "dissolve": dict(blocks=[("night", 30), ("fade", 12), ("day", 30)], cuts=[],
                     transitions=[[30, 42]]),
}
HELD_OUT = {
    "rapid": dict(blocks=[("night", 26), ("day", 7), ("blue", 19),
                          ("poster", 13), ("night", 29)], cuts=[26, 33, 52, 65]),
    "pulse": dict(blocks=[("red", 23), ("white", 2), ("red", 25),
                         ("night", 27)], cuts=[50]),
    "insert": dict(blocks=[("day", 39), ("blue", 1), ("day", 32)], cuts=[39, 40]),
    "one-frame-edge": dict(blocks=[("poster", 1), ("night", 70), ("poster", 1)], cuts=[1, 71]),
    "same-set": dict(blocks=[("night", 28), ("night-close", 29), ("night", 26)], cuts=[28, 57]),
    "pan-reveal": dict(blocks=[("pan", 31), ("red", 21), ("still-blue", 40)], cuts=[31, 52]),
    "live": dict(blocks=[("teal", 40), ("night", 51), ("brick", 37)], cuts=[40, 91],
                 rate="30000/1001", size=(108, 192)),
    "transition": dict(blocks=[("night", 23), ("fade", 19), ("day", 30), ("red", 26)],
                       cuts=[72], transitions=[[23, 42]]),
}
PALETTES = {
    "night": ((15, 36, 52), (19, 82, 94), (253, 177, 55)),
    "night-close": ((15, 36, 52), (19, 82, 94), (253, 177, 55)),
    "day": ((255, 231, 176), (234, 143, 68), (22, 68, 72)),
    "red": ((173, 45, 27), (217, 76, 28), (255, 221, 144)),
    "blue": ((36, 82, 211), (27, 45, 95), (238, 189, 99)),
    "still-blue": ((36, 82, 211), (27, 45, 95), (238, 189, 99)),
    "poster": ((78, 155, 165), (45, 110, 122), (238, 235, 177)),
    "teal": ((12, 144, 139), (8, 116, 130), (227, 251, 231)),
    "brick": ((218, 55, 59), (189, 40, 49), (255, 239, 169)),
}


def picture(name, width, height, tick):
    if name == "white":
        return b"\xff" * (width * height * 3)
    if name == "pan":
        speed = max(0, min(tick - 16, 18)) * 12
        row = b"".join((b"\xed\xdc\xac" if ((x + speed) // 24) % 2 else b"\x11\x2a\x43")
                       for x in range(width))
        return row * height
    if name in ("poster", "still-blue"):
        tick = 0
    sky, sea, accent = map(bytes, PALETTES[name])
    w, h = width, height
    row = sky * w
    water = sea * w
    pixels = bytearray(row * (h * 3 // 5) + water * (h - h * 3 // 5))
    # A small sun behind the waterline. The close-up shares colors but changes framing.
    r = int(min(w, h) * (.25 if name == "night-close" else .105))
    cx = int(w * (.27 if name in ("day", "night-close") else .69) +
             w * .07 * math.sin(tick * math.pi / 50))
    cy = int(h * .37 + .024 * h * math.cos(tick * math.pi / 60))
    for dy in range(-r, r + 1):
        dx = math.isqrt(r * r - dy * dy)
        start, end = (cy + dy) * w + max(0, cx - dx), (cy + dy) * w + min(cx + dx + 1, w)
        pixels[start * 3:end * 3] = accent * (end - start)
    for i in range(4):
        a = (h * 3 // 5 + 3 + 4 * i) * w
        x = int(w * (.43 + .22 * math.sin((tick + i * 17) * math.pi / 36)))
        span = int(w * (.15 - .021 * i))
        pixels[(a + x) * 3:(a + x + span) * 3] = accent * span
    assert len(pixels) == width * height * 3
    return bytes(pixels)


def sequence(blocks, w, h):
    tick = 0
    for name, n in blocks:
        for i in range(n):
            if name == "fade":
                a, b = (picture(which, w, h, tick) for which in ("night", "day"))
                yield bytes((x * (n - i) + y * (i + 1)) // (n + 1) for x, y in zip(a, b))
            else:
                yield picture(name, w, h, tick)
            tick += 1


def make(out, spec, *, audio=True, clock=None):
    w, h = spec.get("size", (192, 108))
    rate = spec.get("rate", 24)
    args = ["ffmpeg", "-nostdin", "-nostats", "-v", "error", "-n", "-f", "rawvideo",
            "-pixel_format", "rgb24", "-framerate", str(rate), "-video_size", f"{w}x{h}",
            "-i", "pipe:0", "-filter_threads", "2"]
    n = sum(k for _, k in spec["blocks"])
    if audio:
        from fractions import Fraction
        samples = round(n * 48000 / Fraction(rate))
        tone = ("aevalsrc=0.1*sin(2*PI*(220*t+30*t*t))|0.09*sin(2*PI*(294*t+10*t*t))"
                f":s=48000:d={samples / 48000 + .2},atrim=end_sample={samples}")
        args += ["-f", "lavfi", "-i", tone, "-c:a", "pcm_s16le"]
    if clock == "vfr":
        args += ["-vf", r"settb=expr=1/1000,setpts=if(lt(N\,24)\,N*40\,960+(N-24)*70)",
                 "-enc_time_base", "1:1000", "-fps_mode", "vfr"]
    elif clock == "offset":
        args += ["-vf", "setpts=PTS+0.5/TB", "-fps_mode", "passthrough"]
    args += ["-threads", "2", "-c:v", "ffv1", "-level", "3", "-pix_fmt", "yuv420p", "-fflags", "+bitexact", str(out)]
    subprocess.run(args, input=b"".join(sequence(spec["blocks"], w, h)), check=True)
    return n


def create(folder, *, full=True):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=False)
    truth = {}
    sources = {**DIAGNOSTICS, **HELD_OUT} if full else {"hard": DIAGNOSTICS["hard"]}
    for name, spec in sources.items():
        n = make(folder / f"{name}.mkv", spec)
        truth[name] = dict(spec, count=n, sample="held-out" if name in HELD_OUT else "diagnostic")
    make(folder / "take.mkv", {"blocks": [("blue", 24)]}, audio=False)
    if full:
        make(folder / "variable.mkv", DIAGNOSTICS["hard"], audio=False, clock="vfr")
        make(folder / "offset.mkv", DIAGNOSTICS["hard"], audio=True, clock="offset")
        make(folder / "silent.mkv", DIAGNOSTICS["hard"], audio=False)
    (folder / "truth.json").write_text(json.dumps(truth, indent=2) + "\n", encoding="utf-8")
    return truth


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--small", action="store_true")
    options = parser.parse_args()
    print("Fixtures", len(create(options.output, full=not options.small)))
