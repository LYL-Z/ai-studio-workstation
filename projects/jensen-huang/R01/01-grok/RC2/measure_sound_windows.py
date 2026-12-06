# -*- coding: utf-8 -*-
"""Ten-second RMS windows. Measured levels only. Not a hearing of the film."""
import csv
import re
import subprocess
from pathlib import Path

rc2 = Path(r"D:\AI-Studio\projects\jensen-huang\R01\01-grok\RC2")
videos = {
    "REF-A": Path(r"D:\Jensenhuang\奥本海默\SVID_20261206_155312_1.mp4"),
    "REF-B": Path(r"D:\Jensenhuang\奥本海默\SVID_20261206_165531_1.mp4"),
}
durations = {"REF-A": 183.22, "REF-B": 116.265}
rows = []
for ref, path in videos.items():
    t = 0.0
    while t < durations[ref] - 0.2:
        length = min(10.0, durations[ref] - t)
        proc = subprocess.run(
            ["ffmpeg", "-hide_banner", "-ss", f"{t:.3f}", "-t", f"{length:.3f}", "-i", str(path),
             "-af", "volumedetect", "-f", "null", "-"],
            capture_output=True, text=True, encoding="utf-8", errors="replace",
        )
        text = proc.stderr
        mean = re.search(r"mean_volume:\s*([-\d.]+) dB", text)
        peak = re.search(r"max_volume:\s*([-\d.]+) dB", text)
        rows.append({
            "ref_id": ref,
            "t_start": f"{t:.3f}",
            "t_end": f"{t + length:.3f}",
            "kind": "MEASURED_WINDOW",
            "mean_db": mean.group(1) if mean else "",
            "max_db": peak.group(1) if peak else "",
            "note": "volumedetect on the screen-recording mix. Not speech, music, or room tone.",
        })
        print(ref, f"{t:.0f}", rows[-1]["mean_db"], flush=True)
        t += 10.0
out = rc2 / "reference_sound_windows.csv"
with out.open("w", encoding="utf-8", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)
print("windows", len(rows))
