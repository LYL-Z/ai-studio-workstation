# -*- coding: utf-8 -*-
"""Dense, output-seeked frames for candidates whose three stills were not one image."""
import csv
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

rc2 = Path(r"D:\AI-Studio\projects\jensen-huang\R01\01-grok\RC2")
videos = {
    "REF-A": Path(r"D:\Jensenhuang\奥本海默\SVID_20261206_155312_1.mp4"),
    "REF-B": Path(r"D:\Jensenhuang\奥本海默\SVID_20261206_165531_1.mp4"),
}
out_root = rc2 / "boundary-frames"
sheet_root = rc2 / "boundary-sheets"
out_root.mkdir(exist_ok=True)
sheet_root.mkdir(exist_ok=True)

rows = list(csv.DictReader((rc2 / "reference_shots_verified.csv").open(encoding="utf-8")))
extra = {"REF-A-S015", "REF-A-S034", "REF-A-S035", "REF-A-S054", "REF-A-S095"}
targets = [r for r in rows if r["boundary_issue"] == "yes" or r["shot_id"] in extra]


def tc_seconds(value: str) -> float:
    hours, minutes, seconds = value.split(":")
    return int(hours) * 3600 + int(minutes) * 60 + float(seconds)


font = ImageFont.load_default()
for row in targets:
    ref, shot = row["shot_id"].rsplit("-", 1)
    start = tc_seconds(row["tc_in"])
    end = tc_seconds(row["tc_out"])
    duration = max(0.2, end - start)
    dest = out_root / ref / shot
    dest.mkdir(parents=True, exist_ok=True)
    if not any(dest.glob("f_*.jpg")):
        lead = min(0.5, start)
        subprocess.run(
            [
                "ffmpeg", "-y", "-ss", f"{start - lead:.3f}", "-i", str(videos[ref]),
                "-ss", f"{lead:.3f}", "-t", f"{duration:.3f}",
                "-vf", "fps=6,scale=420:-2", "-q:v", "4",
                str(dest / "f_%03d.jpg"),
            ],
            capture_output=True, check=False,
        )
    frames = sorted(dest.glob("f_*.jpg"))
    if not frames:
        print("empty", row["shot_id"])
        continue
    thumbs = []
    for index, frame in enumerate(frames):
        image = Image.open(frame).convert("RGB")
        label_h = 16
        canvas = Image.new("RGB", (image.width, image.height + label_h), (12, 12, 12))
        canvas.paste(image, (0, label_h))
        draw = ImageDraw.Draw(canvas)
        stamp = start + index / 6.0
        draw.text((4, 1), f"{row['shot_id']} {stamp:.2f}s", fill=(230, 230, 230), font=font)
        thumbs.append(canvas)
    cols = 6
    cell_w = max(item.width for item in thumbs)
    cell_h = max(item.height for item in thumbs)
    rows_n = (len(thumbs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * cell_w, rows_n * cell_h), (0, 0, 0))
    for index, thumb in enumerate(thumbs):
        sheet.paste(thumb, ((index % cols) * cell_w, (index // cols) * cell_h))
    sheet_path = sheet_root / f"{row['shot_id']}.jpg"
    sheet.save(sheet_path, quality=85)
    print(row["shot_id"], len(frames), sheet_path.name)
print("targets", len(targets))
