"""Extract start, mid, and end frames for detected reference shots.

Seeking is input-seek for speed. Times come from the existing scene CSV.
Short shots keep one midpoint frame only.
"""

from __future__ import annotations

import csv
import subprocess
from pathlib import Path

FFMPEG = "ffmpeg"
ROOT = Path(r"D:\AI-Studio\projects\jensen-huang\R01\01-grok")
OUT = Path(r"D:\AI-Studio\projects\jensen-huang\R01\01-grok\RC2\frames")
SOURCES = {
    "REF-A": Path(r"D:\Jensenhuang\奥本海默\SVID_20261206_155312_1.mp4"),
    "REF-B": Path(r"D:\Jensenhuang\奥本海默\SVID_20261206_165531_1.mp4"),
}
FPS = 50


def scenes(ref: str) -> list[dict]:
    text = (ROOT / "tool_evidence" / f"{ref}-scenes.csv").read_text(encoding="utf-8-sig").splitlines()
    start = next(i for i, line in enumerate(text) if line.startswith("Scene Number"))
    return list(csv.DictReader(text[start:]))


def grab(src: Path, seconds: float, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and dest.stat().st_size > 1000:
        return
    cmd = [
        FFMPEG, "-y", "-ss", f"{max(0.0, seconds):.3f}", "-i", str(src),
        "-frames:v", "1", "-vf", "scale=640:-2", "-q:v", "3", str(dest),
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)


def main() -> None:
    count = 0
    for ref, src in SOURCES.items():
        for row in scenes(ref):
            number = int(row["Scene Number"])
            start = float(row["Start Time (seconds)"])
            end = float(row["End Time (seconds)"])
            dur = end - start
            mid = (start + end) / 2
            folder = OUT / ref
            stem = f"S{number:03d}"
            points = [("mid", mid)]
            if dur >= 0.8:
                points = [("in", start + 0.04), ("mid", mid), ("out", max(start, end - 0.06))]
            for label, t in points:
                grab(src, t, folder / f"{stem}_{label}.jpg")
                count += 1
        print(ref, "requested", count)
    print("done", count)


if __name__ == "__main__":
    main()
