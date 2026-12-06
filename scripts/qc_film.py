#!/usr/bin/env python3
"""
qc_film.py - measure the delivered film instead of asserting its quality.

Writes a machine-readable QC report: container/stream facts, measured EBU R128
loudness, black-frame intervals, and a set of extracted stills for eyeballing.
Any value that cannot be measured is reported as null, never guessed.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys

FILM = r"D:\AI-Studio\outputs\doubao\film\deliver\AI-STUDIO_teaser_1080p24.mp4"
QC = r"D:\AI-Studio\outputs\doubao\film\qc"
REPORT = r"D:\AI-Studio\outputs\doubao\film\qc\qc-report.json"

TARGETS = {"width": 1920, "height": 1080, "fps": 24.0, "vcodec": "h264",
           "acodec": "aac", "loudness_lufs": -16.0, "loudness_tol": 2.0}


def sh(args: list[str]) -> str:
    p = subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return (p.stdout or "") + (p.stderr or "")


def probe(path: str) -> dict:
    out = sh(["ffprobe", "-v", "error", "-show_streams", "-show_format",
              "-of", "json", path])
    return json.loads(out[out.find("{"):])


def loudness(path: str) -> dict:
    txt = sh(["ffmpeg", "-hide_banner", "-nostats", "-i", path,
              "-filter_complex", "ebur128=peak=true", "-f", "null", "-"])
    tail = txt[-2500:]
    res = {}
    m = re.search(r"I:\s*([-\d.]+)\s*LUFS", tail)
    if m:
        res["integrated_lufs"] = float(m.group(1))
    m = re.search(r"LRA:\s*([-\d.]+)\s*LU", tail)
    if m:
        res["lra_lu"] = float(m.group(1))
    m = re.search(r"Peak:\s*([-\d.]+)\s*dBFS", tail)
    if m:
        res["true_peak_dbfs"] = float(m.group(1))
    return res


def black_frames(path: str) -> list[dict]:
    txt = sh(["ffmpeg", "-hide_banner", "-nostats", "-i", path,
              "-vf", "blackdetect=d=0.10:pix_th=0.10", "-f", "null", "-"])
    hits = []
    for m in re.finditer(r"black_start:([\d.]+)\s+black_end:([\d.]+)\s+black_duration:([\d.]+)", txt):
        hits.append({"start": float(m.group(1)), "end": float(m.group(2)),
                     "duration": float(m.group(3))})
    return hits


def main() -> int:
    if not os.path.exists(FILM):
        print(json.dumps({"ok": False, "error": "film missing"}, ensure_ascii=False))
        return 2
    os.makedirs(QC, exist_ok=True)
    f = probe(FILM)
    v = next((s for s in f["streams"] if s["codec_type"] == "video"), None)
    a = next((s for s in f["streams"] if s["codec_type"] == "audio"), None)
    if not v:
        print(json.dumps({"ok": False, "error": "no video stream"}, ensure_ascii=False))
        return 3

    num, den = (v["r_frame_rate"].split("/") + ["1"])[:2]
    fps = round(float(num) / float(den), 3)
    dur = float(f["format"]["duration"])
    size = int(f["format"]["size"])

    checks = []
    def chk(name, actual, ok, note=""):
        checks.append({"check": name, "actual": actual, "target": TARGETS.get(name),
                       "pass": bool(ok), "note": note})

    chk("width", v["width"], v["width"] == TARGETS["width"])
    chk("height", v["height"], v["height"] == TARGETS["height"])
    chk("fps", fps, abs(fps - TARGETS["fps"]) < 0.01)
    chk("vcodec", v["codec_name"], v["codec_name"] == TARGETS["vcodec"])
    chk("pix_fmt", v.get("pix_fmt"), v.get("pix_fmt") == "yuv420p")
    chk("acodec", a["codec_name"] if a else None, bool(a) and a["codec_name"] == TARGETS["acodec"])
    chk("duration_s", round(dur, 3), 11.0 <= dur <= 14.0, "teaser length window")

    loud = loudness(FILM)
    if "integrated_lufs" in loud:
        chk("loudness_lufs", loud["integrated_lufs"],
            abs(loud["integrated_lufs"] - TARGETS["loudness_lufs"]) <= TARGETS["loudness_tol"])
    if "true_peak_dbfs" in loud:
        chk("true_peak_dbfs", loud["true_peak_dbfs"], loud["true_peak_dbfs"] <= -1.0,
            "must stay under -1 dBFS to avoid clipping on playback")

    black = black_frames(FILM)
    chk("unintended_black", len(black), len(black) == 0,
        "no fully black interval >= 100 ms is expected; plates are tinted, not black")

    stills = []
    for t in (1.9, 4.6, 8.2, 11.2):
        dst = os.path.join(QC, f"verify_{str(t).replace('.', 'p')}.jpg")
        sh(["ffmpeg", "-hide_banner", "-y", "-loglevel", "error", "-ss", str(t),
            "-i", FILM, "-frames:v", "1", "-vf", "scale=960:-2", "-q:v", "4", dst])
        if os.path.exists(dst):
            stills.append({"t": t, "file": dst})

    passed = all(c["pass"] for c in checks)
    report = {
        "ok": True,
        "film": FILM,
        "bytes": size,
        "megabytes": round(size / 1e6, 2),
        "duration_s": round(dur, 3),
        "video": {k: v.get(k) for k in ("codec_name", "profile", "width", "height",
                                        "pix_fmt", "r_frame_rate", "bit_rate")},
        "audio": {k: a.get(k) for k in ("codec_name", "sample_rate", "channels", "bit_rate")} if a else None,
        "loudness": loud,
        "black_intervals": black,
        "checks": checks,
        "all_pass": passed,
        "stills": stills,
    }
    with open(REPORT, "w", encoding="utf-8") as fh:
        json.dump(report, fh, ensure_ascii=False, indent=2)
    print(json.dumps({k: report[k] for k in ("all_pass", "duration_s", "megabytes", "loudness")},
                     ensure_ascii=False, indent=2))
    for c in checks:
        print(f"  [{'PASS' if c['pass'] else 'FAIL'}] {c['check']}: {c['actual']}")
    return 0 if passed else 4


if __name__ == "__main__":
    sys.exit(main())
