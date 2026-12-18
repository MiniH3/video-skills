"""Verify a bounded edit with generated test patterns, FFmpeg and Python 3.9+."""
from pathlib import Path
from subprocess import check_output
from tempfile import TemporaryDirectory


def ffmpeg(*args):
    return check_output(["ffmpeg", "-nostdin", "-v", "error", "-xerror", *args], timeout=45)


def decode(path):
    raw = ffmpeg("-i", path, "-map", "0:v:0", "-f", "framemd5", "-")
    frames = [tuple(field.strip() for field in line.split(","))
              for line in raw.decode().splitlines() if line and not line.startswith("#")]
    audio = ffmpeg("-i", path, "-map", "0:a:0", "-f", "s16le", "-")
    if len(frames) != 72 or len(audio) != 144000 * 2:
        raise ValueError("Unexpected frame or mono PCM sample count")
    return frames, audio


def run(directory):
    original = directory / "original.mkv"
    codec = ["-c:v", "ffv1", "-c:a", "pcm_s16le"]
    ffmpeg("-f", "lavfi", "-i", "testsrc2=s=320x180:r=24:d=3",
           "-f", "lavfi", "-i", "sine=f=523:r=48000:d=3", *codec, original)
    before, sound = decode(original)
    expected = set(range(24, 48))
    for start in (24, 25):
        result = directory / f"edit-{start}.mkv"
        graph = (f"[0:v]trim=end_frame={start},setpts=PTS-STARTPTS[a];"
                 f"[0:v]trim=start_frame={start + 24},setpts=PTS-STARTPTS[b];"
                 "[a][1:v][b]concat=n=3:v=1:a=0[v]")
        ffmpeg("-i", original, "-f", "lavfi", "-i", "smptebars=s=320x180:r=24:d=1",
               "-filter_complex", graph, "-map", "[v]", "-map", "0:a:0", *codec, result)
        after, output_sound = decode(result)
        if [row[:-1] for row in before] != [row[:-1] for row in after]:
            raise ValueError("Frame timing or decoded frame size changed")
        diff = {i for i, (a, b) in enumerate(zip(before, after)) if a[-1] != b[-1]}
        if diff != set(range(start, start + 24)) or sound != output_sound:
            raise ValueError("Fixture produced unexpected frame differences or audio changes")
        missing, extra = sorted(expected - diff), sorted(diff - expected)
        accepted = not missing and not extra
        if accepted != (start == 24):
            raise ValueError("Bounded edit check failed")
        label = "ACCEPT" if accepted else "REJECT"
        print(f"{label}  changed={min(diff)}..{max(diff)}  missing={missing}  "
              f"outside={extra}  pcm=identical  preserved={48 - len(extra)}/48")


if __name__ == "__main__":
    with TemporaryDirectory(prefix="one-shot-") as temp:
        run(Path(temp))
