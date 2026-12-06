import csv
import json
from pathlib import Path

root = Path(r"D:\AI-Studio\projects\jensen-huang\R01\01-grok")
rc2 = root / "RC2"
notes = {
    ("REF-A", "1"): "Black, then the Universal globe. Studio card, not story.",
    ("REF-A", "2"): "Black, a dim title, then a light streak. Boundary is uncertain.",
    ("REF-A", "3"): "Black into a night tower and practical lights. Wide scale.",
    ("REF-A", "4"): "Hands continue across the instrument. One action, not three cuts.",
    ("REF-A", "5"): "Young man in a warm close-up turns toward camera.",
    ("REF-A", "6"): "A man at an optical instrument, then the instrument fills the frame.",
    ("REF-A", "7"): "Dark hardware. The three samples barely change.",
    ("REF-A", "8"): "Only a midpoint of blue and red particles. No move can be claimed.",
    ("REF-A", "17"): "Fire, then a uniformed man by a chalkboard. Image and implied sound are different events.",
    ("REF-A", "18"): "Classroom wide shot. The standing man points. The room holds authority.",
    ("REF-A", "19"): "Seated man answers. Angle changes while the exchange continues.",
    ("REF-A", "20"): "Empty desert, then a dark frame. No hero face.",
    ("REF-A", "37"): "Three men in a glass corridor. Military and civilian clothes share one hallway.",
    ("REF-A", "38"): "Near-black opening, then a laboratory sphere. Do not treat the black frame as part of the lab action.",
    ("REF-A", "39"): "Tighter corridor. One man speaks. Subtitle persists across the reframing.",
    ("REF-A", "40"): "Two figures by a pond. A hat crosses the frame. Exterior pause.",
    ("REF-A", "57"): "A man beside a military truck and a tower.",
    ("REF-A", "58"): "Doorway with arriving uniforms. A public threshold.",
    ("REF-A", "59"): "Close face against instrument lights.",
    ("REF-A", "60"): "Spherical apparatus replaces the face.",
    ("REF-A", "101"): "Black-and-white hearing table. Two men. Institutional questioning.",
    ("REF-A", "102"): "A hand moves toward controls. The decision is a hand.",
    ("REF-A", "103"): "One repeated frame of sparks. No move.",
    ("REF-A", "104"): "IMAX, director, and studio end card. Narrative has stopped.",
    ("REF-B", "1"): "Fire fills the frame. Player UI is not part of the film.",
    ("REF-B", "2"): "A face fragment, then rain. Boundary uncertain.",
    ("REF-B", "3"): "Rain on a window and a silhouette. The shot holds.",
    ("REF-B", "4"): "Extreme close-up of an eye. A subtitle appears.",
    ("REF-B", "17"): "Two men work a device in a tent.",
    ("REF-B", "18"): "Abstract gold texture. No person.",
    ("REF-B", "19"): "Older man in a hat, hand at his mouth, people behind him.",
    ("REF-B", "20"): "Hands on a device. The hat returns in the last sample.",
    ("REF-B", "37"): "Rear of a U.S. military truck. The stencil carries the institution.",
    ("REF-B", "38"): "Closer on the covered load and a profile.",
    ("REF-B", "39"): "Frontal close-up. The eyes drop by the last frame.",
    ("REF-B", "40"): "Bright core, then a director card. Do not treat them as one image.",
    ("REF-B", "65"): "Three samples show different images. Missed cut or inaccurate seek. Not one camera move.",
    ("REF-B", "66"): "A wall of fire. Player UI remains.",
    ("REF-B", "67"): "Hand on a control. Only the midpoint was stored.",
    ("REF-B", "68"): "Title appears in stages on black, with a platform watermark.",
}

rows = []
for ref, csv_name in (("REF-A", "REF-A-scenes.csv"), ("REF-B", "REF-B-scenes.csv")):
    text = (root / "tool_evidence" / csv_name).read_text(encoding="utf-8-sig").splitlines()
    start = next(i for i, line in enumerate(text) if line.startswith("Scene Number"))
    for rec in csv.DictReader(text[start:]):
        key = (ref, rec["Scene Number"])
        seen = key in notes
        num = int(rec["Scene Number"])
        rows.append({
            "ref_id": ref,
            "shot_id": f"{ref}-S{num:03d}",
            "in_frame": rec["Start Frame"],
            "out_frame": rec["End Frame"],
            "tc_in": rec["Start Timecode"],
            "tc_out": rec["End Timecode"],
            "duration_s": rec["Length (seconds)"],
            "visual_status": "REVIEWED_CONTACT_SHEET" if seen else "NOT_REVIEWED_RC2",
            "subject_event": notes[key] if seen else "",
            "camera_motion": "not_asserted",
            "confidence": "0.6" if seen else "",
            "evidence": f"REFERENCE-CONTACT-SHEETS/{ref}/{ref}-sheet-{(num - 1) // 4 + 1:02d}.jpg",
            "unknowns": "50 fps is the screen recording, not the film edit rate. No lens data." if seen else "Sheet exists but was not read.",
        })

outp = rc2 / "reference_shots_verified.csv"
with outp.open("w", encoding="utf-8", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)
reviewed = sum(1 for row in rows if row["visual_status"] == "REVIEWED_CONTACT_SHEET")
coverage = {
    "generated_at": "2026-12-06T10:45:00Z",
    "candidate_shots": len(rows),
    "visually_reviewed_shots": reviewed,
    "visual_coverage_ratio": round(reviewed / len(rows), 4),
    "frames_extracted": 460,
    "contact_sheets_built": 43,
    "contact_sheets_read": [
        "REF-A-sheet-01", "REF-A-sheet-02", "REF-A-sheet-05",
        "REF-A-sheet-10", "REF-A-sheet-15", "REF-A-sheet-26",
        "REF-B-sheet-01", "REF-B-sheet-05", "REF-B-sheet-10", "REF-B-sheet-17",
    ],
    "status": "PARTIAL",
    "not_fully_complete": True,
}
(rc2 / "VISUAL-REVIEW-COVERAGE.json").write_text(json.dumps(coverage, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(coverage))
