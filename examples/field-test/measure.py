"""Measure these particular test subjects. Requires FFmpeg, NumPy and OpenCV.

All coordinates refer to the included images and clips. No network or file writes.
The measurements flag review points. They cannot certify a real product color.
"""
import json
import subprocess
from pathlib import Path

import cv2 as cv
import numpy as np


ROOT = Path(__file__).resolve().parent


def frames(name):
    clip = cv.VideoCapture(str(ROOT / (name + ".mp4")))
    try:
        for frame in range(124):
            ok, image = clip.read()
            if not ok:
                raise ValueError(f"{name} stopped at {frame}")
            yield image
        if clip.read()[0]:
            raise ValueError(f"Unexpected extra frames in {name}")
    finally:
        clip.release()


def height(name):
    width = int(name.split("-")[-1])
    raw = subprocess.check_output([
        "ffmpeg", "-nostdin", "-v", "error", "-protocol_whitelist", "file",
        "-i", str(ROOT / (name + ".mp4")), "-vf",
        r"select=eq(n\,24)+eq(n\,96)+eq(n\,119)", "-fps_mode", "vfr",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-"
    ], stdin=subprocess.DEVNULL, timeout=30)
    frames_rgb = np.frombuffer(raw, dtype=np.uint8).reshape(3, width, width, 3)
    readings = {}
    for n, frame in zip((24, 96, 119), frames_rgb):
        r, g, b = frame.astype(np.int16).transpose(2, 0, 1)
        readings[n] = []
        for threshold in (30, 38, 45):
            inside = (np.minimum(g, b) - r > threshold) & (g > 92)
            ys = np.flatnonzero(inside.any(axis=1))
            if len(ys) == 0:
                raise ValueError("Hook not located")
            readings[n].append(int(ys[-1] - ys[0] + 1))
    return readings


def plate(frame, patch):
    # Locate the five printed glyphs using only the green channel.
    window = frame[498:696, 68:242, 1]
    candidates = []
    for factor in np.arange(0.45, 0.837, 0.012):
        needle = cv.resize(patch[:, :, 1], None, fx=factor, fy=factor, interpolation=cv.INTER_AREA)
        scores = cv.matchTemplate(window, needle, cv.TM_CCOEFF_NORMED)
        _, score, _, (left, top) = cv.minMaxLoc(scores)
        candidates.append((score, left + 68, top + 498, *needle.shape))
    score, x, y, h, w = max(candidates)
    if score < 0.70:
        raise ValueError("Check label manually before measuring")
    return np.median(frame[y:y+h, x:x+w, ::-1], axis=(0, 1))


def main():
    cv.setNumThreads(1)
    original = cv.imread(str(ROOT / "lantern.png"))
    if original is None or original.shape[:2] != (1600, 900):
        raise ValueError("Expected the original lantern input")
    patch = original[1118:1238, 213:357]
    target = np.median(patch[:, :, ::-1], axis=(0, 1))
    print("Input patch, median RGB", target.tolist())
    for name in ("lantern-first", "lantern-retry"):
        series = np.array([plate(image, patch) for image in frames(name)])
        deviation = np.abs(series - target)
        print(name, "max absolute RGB differences", deviation.max(axis=0).tolist(),
              "at frames", deviation.argmax(axis=0).tolist())
    for name in ("hook-480", "hook-768"):
        print(name, "height in pixels by frame [thresholds 30, 38, 45]", json.dumps(height(name)))


if __name__ == "__main__":
    main()
