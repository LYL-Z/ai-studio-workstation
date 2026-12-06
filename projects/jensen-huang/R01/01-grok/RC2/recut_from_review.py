# -*- coding: utf-8 -*-
"""Apply the dense-frame cut times to the detector shot list."""
import csv
import json
from pathlib import Path

rc2 = Path(r"D:\AI-Studio\projects\jensen-huang\R01\01-grok\RC2")
FPS = 50.0

# Interior boundaries, in seconds, inside the parent shot.
CUTS = {
    "REF-A-S002": [2.70, 3.50, 4.20],
    "REF-A-S014": [25.90, 26.50],
    "REF-A-S015": [32.14],
    "REF-A-S025": [50.70],
    "REF-A-S026": [55.35],
    "REF-A-S027": [56.85, 58.52, 58.70],
    "REF-A-S041": [84.00],
    "REF-A-S047": [33.20],
    "REF-A-S054": [104.93, 105.27],
    "REF-A-S087": [149.80],
    "REF-B-S002": [8.30, 9.80],
    "REF-B-S012": [32.35],
    "REF-B-S014": [36.00],
    "REF-B-S032": [60.05, 60.85],
    "REF-B-S040": [77.10, 77.45],
    "REF-B-S050": [89.05],
    "REF-B-S052": [90.95],
    "REF-B-S054": [133.40, 133.85],
    "REF-B-S056": [96.65],
    "REF-B-S059": [99.40],
    "REF-B-S065": [105.60, 106.10, 106.92],
}

# (new in, new out). None keeps the detector edge.
TRIMS = {
    "REF-A-S034": (70.28, None),
    "REF-A-S070": (None, 129.79),
    "REF-A-S079": (139.29, None),
    "REF-A-S089": (155.00, None),
    "REF-A-S095": (161.00, 161.55),
}

LABELS = {
    ("REF-A-S002", 0): "studio logo still on screen",
    ("REF-A-S002", 1): "title card",
    ("REF-A-S002", 2): "particles",
    ("REF-A-S002", 3): "a light streak and a small figure",
    ("REF-A-S014", 0): "backlit hat and press",
    ("REF-A-S014", 1): "black",
    ("REF-A-S014", 2): "color room of badged men",
    ("REF-A-S015", 0): "wide instrument room",
    ("REF-A-S015", 1): "close face looking up",
    ("REF-A-S025", 0): "interior, optical instrument",
    ("REF-A-S025", 1): "camp street",
    ("REF-A-S026", 0): "hands and cable",
    ("REF-A-S026", 1): "dark field of specks",
    ("REF-A-S027", 0): "light streaks and a black frame",
    ("REF-A-S027", 1): "officer beside a car",
    ("REF-A-S027", 2): "one red frame",
    ("REF-A-S027", 3): "rushing tracks",
    ("REF-A-S041", 0): "older face",
    ("REF-A-S041", 1): "hands on metal",
    ("REF-A-S047", 0): "man in a hat",
    ("REF-A-S047", 1): "a different man indoors",
    ("REF-A-S054", 0): "light streaks",
    ("REF-A-S054", 1): "brief fire texture",
    ("REF-A-S054", 2): "profile face",
    ("REF-A-S087", 0): "black",
    ("REF-A-S087", 1): "held close face",
    ("REF-B-S002", 0): "eye",
    ("REF-B-S002", 1): "particles",
    ("REF-B-S002", 2): "rain",
    ("REF-B-S012", 0): "opening sphere",
    ("REF-B-S012", 1): "bowl of small spheres",
    ("REF-B-S014", 0): "pale arcs",
    ("REF-B-S014", 1): "sparks",
    ("REF-B-S032", 0): "water",
    ("REF-B-S032", 1): "sparks",
    ("REF-B-S032", 2): "blast wall",
    ("REF-B-S040", 0): "fire core",
    ("REF-B-S040", 1): "director card",
    ("REF-B-S040", 2): "black tail",
    ("REF-B-S050", 0): "light streaks",
    ("REF-B-S050", 1): "hands on a cable",
    ("REF-B-S052", 0): "night road and tower",
    ("REF-B-S052", 1): "close metal device",
    ("REF-B-S054", 0): "tracks",
    ("REF-B-S054", 1): "blue light and one red frame",
    ("REF-B-S054", 2): "fire",
    ("REF-B-S056", 0): "night tower",
    ("REF-B-S056", 1): "two men in a hallway",
    ("REF-B-S059", 0): "bright water",
    ("REF-B-S059", 1): "fire",
    ("REF-B-S065", 0): "a man indoors",
    ("REF-B-S065", 1): "countdown device",
    ("REF-B-S065", 2): "close face",
    ("REF-B-S065", 3): "night tower",
    ("REF-A-S034", 0): "corridor, dark opening frame removed",
    ("REF-A-S070", 0): "hallway, black tail removed",
    ("REF-A-S079", 0): "fire, black opening frame removed",
    ("REF-A-S089", 0): "hearing setup, black head removed",
    ("REF-A-S095", 0): "short light burst, surrounding black removed",
}


def tc_seconds(value: str) -> float:
    hours, minutes, seconds = value.split(":")
    return int(hours) * 3600 + int(minutes) * 60 + float(seconds)


def as_tc(seconds: float) -> str:
    seconds = max(0.0, seconds)
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    remain = seconds - hours * 3600 - minutes * 60
    return f"{hours:02d}:{minutes:02d}:{remain:06.3f}"


rows = list(csv.DictReader((rc2 / "reference_shots_verified.csv").open(encoding="utf-8")))
out_rows = []
counters = {"REF-A": 0, "REF-B": 0}
for row in rows:
    ref = row["ref_id"]
    parent = row["shot_id"]
    start = tc_seconds(row["tc_in"])
    end = tc_seconds(row["tc_out"])
    if parent in TRIMS:
        new_in, new_out = TRIMS[parent]
        if new_in is not None:
            start = max(start, new_in)
        if new_out is not None:
            end = min(end, new_out)
    points = [start]
    for cut in CUTS.get(parent, []):
        if start + 0.05 < cut < end - 0.05:
            points.append(cut)
    points.append(end)
    action = "split" if parent in CUTS else ("trim" if parent in TRIMS else "keep")
    for index in range(len(points) - 1):
        counters[ref] += 1
        t0, t1 = points[index], points[index + 1]
        out_rows.append({
            "ref_id": ref,
            "recut_id": f"{ref}-R{counters[ref]:03d}",
            "parent_shot_id": parent,
            "piece": index + 1,
            "piece_count": len(points) - 1,
            "t_in": f"{t0:.3f}",
            "t_out": f"{t1:.3f}",
            "tc_in": as_tc(t0),
            "tc_out": as_tc(t1),
            "duration_s": f"{t1 - t0:.3f}",
            "in_frame": str(int(round(t0 * FPS))),
            "out_frame": str(int(round(t1 * FPS))),
            "action": action if action != "keep" else "keep",
            "label": LABELS.get((parent, index), row["subject_event"]),
            "basis": "dense-frame review" if action != "keep" else "detector shot kept",
        })

fields = list(out_rows[0])
with (rc2 / "reference_shots_recut.csv").open("w", encoding="utf-8", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=fields)
    writer.writeheader()
    writer.writerows(out_rows)

summary = {
    "detector_shots": len(rows),
    "recut_shots": len(out_rows),
    "by_ref": {
        ref: sum(1 for row in out_rows if row["ref_id"] == ref) for ref in ("REF-A", "REF-B")
    },
    "split_parents": len(CUTS),
    "trimmed_parents": len(TRIMS),
    "method": "Detector edges kept except where BOUNDARY-RESCANS.md recorded a cut or a black-frame trim. Times are about 0.17s.",
    "not_a_new_automatic_detect": True,
}
(rc2 / "RECUT-SUMMARY.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(summary))
