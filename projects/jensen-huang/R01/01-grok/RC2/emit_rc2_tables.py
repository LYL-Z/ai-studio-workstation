# -*- coding: utf-8 -*-
"""Rebuild RC2 indexes from scene CSV, reviewed notes, and measured silence."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path

root = Path(r"D:\AI-Studio\projects\jensen-huang\R01\01-grok")
rc2 = root / "RC2"
notes = json.loads((rc2 / "notes_reviewed.json").read_text(encoding="utf-8"))

READ_SHEETS = {
    "REF-A": set(range(1, 27)),
    "REF-B": set(range(1, 18)),
}


def sheet_no(num):
    return (num - 1) // 4 + 1


rows = []
shots = []
for ref, csv_name in (("REF-A", "REF-A-scenes.csv"), ("REF-B", "REF-B-scenes.csv")):
    text = (root / "tool_evidence" / csv_name).read_text(encoding="utf-8-sig").splitlines()
    start = next(i for i, line in enumerate(text) if line.startswith("Scene Number"))
    for rec in csv.DictReader(text[start:]):
        num = int(rec["Scene Number"])
        key = f"{ref}:{num}"
        seen = key in notes
        note = notes.get(key, "")
        low = note.lower()
        boundary = any(w in note for w in ("uncertain", "Not one", "Missed", "Three images", "Three events", "Boundary", "not one"))
        shots.append({
            "ref": ref,
            "num": num,
            "t0": float(rec["Start Time (seconds)"]),
            "t1": float(rec["End Time (seconds)"]),
            "note": note,
            "seen": seen,
        })
        rows.append({
            "ref_id": ref,
            "shot_id": f"{ref}-S{num:03d}",
            "in_frame": rec["Start Frame"],
            "out_frame": rec["End Frame"],
            "tc_in": rec["Start Timecode"],
            "tc_out": rec["End Timecode"],
            "duration_s": rec["Length (seconds)"],
            "subject_event": note,
            "scale": "",
            "composition": "",
            "eyeline": "",
            "camera_motion": "not_asserted" if seen else "",
            "light": "",
            "color": "",
            "performance": "",
            "sound": "not_heard" if seen else "",
            "narrative_function": "",
            "emotion_function": "",
            "metaphor": "",
            "relation_to_neighbors": "see reference_sequence_analysis.csv" if seen else "",
            "confidence": "0.40" if seen and boundary else ("0.62" if seen else ""),
            "evidence": f"REFERENCE-CONTACT-SHEETS/{ref}/{ref}-sheet-{sheet_no(num):02d}.jpg",
            "unknowns": (
                "Screen recording at 50 fps, not the film edit rate. No lens, aperture, or camera model. Sound not identified."
                + (" Boundary inside this candidate is unresolved." if boundary else "")
                if seen else "Contact sheet exists and was not read."
            ),
            "visual_status": "REVIEWED_CONTACT_SHEET" if seen else "NOT_REVIEWED_RC2",
            "boundary_issue": "yes" if seen and boundary else ("no" if seen else ""),
        })

fields = list(rows[0])
with (rc2 / "reference_shots_verified.csv").open("w", encoding="utf-8", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)

reviewed = sum(1 for row in rows if row["visual_status"] == "REVIEWED_CONTACT_SHEET")
read_names = []
for ref, nums in READ_SHEETS.items():
    read_names.extend(f"{ref}-sheet-{n:02d}" for n in sorted(nums))
coverage = {
    "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "candidate_shots": len(rows),
    "visually_reviewed_shots": reviewed,
    "visual_coverage_ratio": round(reviewed / len(rows), 4),
    "unreviewed_shots": len(rows) - reviewed,
    "unreviewed_ranges": [],
    "frames_extracted": 460,
    "contact_sheets_built": 43,
    "contact_sheets_read": read_names,
    "method": "Every contact sheet was read as stills. This is not continuous playback, and it is not a hearing of the mix.",
    "visual_sheet_coverage": "complete",
    "status": "VISUAL_SHEETS_READ_RC2_STILL_PARTIAL",
    "not_fully_complete": True,
    "still_open": [
        "Boundary candidates are not a locked cut list.",
        "Sound was measured, not heard.",
        "Five comparison trailers were not watched.",
        "No hearing video and no early-life picture was saved."
    ],
}
(rc2 / "VISUAL-REVIEW-COVERAGE.json").write_text(json.dumps(coverage, ensure_ascii=False, indent=2), encoding="utf-8")

sequences = [
    ("A1", "REF-A", 1, 16, "Cards, night tower, hands, a young face, press cameras, then fire.", "The film announces itself, then asks who is being looked at, before the work is explained.", "REVIEWED"),
    ("A2", "REF-A", 17, 40, "Classroom, desert, lab window, camp labor, corridor, pond.", "One caption family rides across places that cannot exist at the same moment. People stay smaller than the project.", "REVIEWED"),
    ("A3", "REF-A", 41, 64, "Assembly, a waiting button, a two-person exchange, fire, a year card, an officer, laundry.", "A private doubt is cut like a hearing. The domestic shot is not inside the office.", "REVIEWED"),
    ("A4", "REF-A", 65, 80, "Laundry, bodies face down, a speech, a cheering crowd, hands meeting, soldiers, then fire and a crate.", "Public joy is cut against people lying down and against fire. The crowd is not the last word.", "REVIEWED"),
    ("A6", "REF-A", 81, 100, "Fire, a truck, faces, black frames, a monochrome committee, a pen on a map, an embrace, a countdown that becomes a machine.", "The title card counts down, then the same countdown sits on a device inside the hearing. Measured quiet starts in a candidate that opens on black and then shows a face, and it also lands on later black frames.", "REVIEWED"),
    ("A5", "REF-A", 101, 104, "Monochrome table, a hand, sparks, end card.", "Question, action, light, stop. The card ends the story.", "REVIEWED"),
    ("B1", "REF-B", 1, 44, "Fire, rain, desert, labor, abstract light, blast wall, board, arrival, corridor.", "Result images and work images alternate. Words often sit on a picture with no speaker.", "REVIEWED"),
    ("B2", "REF-B", 45, 64, "The sphere in the tower, hands, cable, a case of parts, tracks, fire, a walk away, a face that looks up and then closes, hands to the head.", "Work is shown as hands. Fire is answered by a body, then by a gesture that covers the ears.", "REVIEWED"),
    ("B3", "REF-B", 65, 68, "Disputed cut, fire, a hand, title card.", "S065 is not one shot. The title ends the piece and the platform watermark is still there.", "REVIEWED"),
]
seq_rows = []
by_key = {(s["ref"], s["num"]): s for s in shots}
for sid, ref, a, b, picture, function, status in sequences:
    group = [by_key[(ref, n)] for n in range(a, b + 1)]
    seq_rows.append({
        "sequence_id": sid,
        "ref_id": ref,
        "shot_start": f"S{a:03d}",
        "shot_end": f"S{b:03d}",
        "tc_in": f"{group[0]['t0']:.3f}",
        "tc_out": f"{group[-1]['t1']:.3f}",
        "duration_s": f"{group[-1]['t1'] - group[0]['t0']:.3f}",
        "visual_status": status,
        "picture": picture,
        "function": function,
        "evidence": "reference_shots_verified.csv" if status == "REVIEWED" else "",
        "unknowns": "Sound not heard. 50 fps is the recording." if status == "REVIEWED" else "Sheets not read.",
    })
with (rc2 / "reference_sequence_analysis.csv").open("w", encoding="utf-8", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=list(seq_rows[0]))
    writer.writeheader()
    writer.writerows(seq_rows)


def shot_at(ref, t):
    best = None
    for shot in shots:
        if shot["ref"] != ref:
            continue
        if shot["t0"] <= t < shot["t1"]:
            return f"{ref}-S{shot['num']:03d}"
        best = shot
    return f"{ref}-S{best['num']:03d}" if best else ""


silence = [
    ("REF-A", 17.304458, 17.887271, 0.582812),
    ("REF-A", 147.673854, 150.391125, 2.717271),
    ("REF-A", 157.696583, 158.623812, 0.927229),
    ("REF-A", 159.30325, 160.000229, 0.696979),
    ("REF-B", 113.889021, 114.804979, 0.915958),
    ("REF-B", 115.071208, 116.264854, 1.193646),
]
sound_rows = [
    {
        "ref_id": "REF-A",
        "t_start": "0",
        "t_end": "183.220",
        "kind": "MEASURED_LOUDNESS",
        "detail": "Integrated -16.8 LUFS, LRA 9.8 LU, gate -27.2 LUFS. Capture, not a print master.",
        "nearest_shot": "",
        "confidence": "measured",
        "source": "tool_evidence/REF-A-audio.txt",
    },
    {
        "ref_id": "REF-B",
        "t_start": "0",
        "t_end": "116.265",
        "kind": "MEASURED_LOUDNESS",
        "detail": "Integrated -16.0 LUFS, LRA 18.5 LU, gate -27.1 LUFS. Capture, not a print master.",
        "nearest_shot": "",
        "confidence": "measured",
        "source": "tool_evidence/REF-B-audio.txt",
    },
]
for ref, a, b, dur in silence:
    sound_rows.append({
        "ref_id": ref,
        "t_start": f"{a:.3f}",
        "t_end": f"{b:.3f}",
        "kind": "MEASURED_SILENCE",
        "detail": f"silencedetect noise=-36dB duration>={dur:.3f}s. Below the gate. Not identified as music, voice, or room tone.",
        "nearest_shot": shot_at(ref, a),
        "confidence": "measured",
        "source": f"tool_evidence/{ref}-audio.txt",
    })
sound_rows.append({
    "ref_id": "BOTH",
    "t_start": "",
    "t_end": "",
    "kind": "NOT_HEARD",
    "detail": "No speech recognition, no stem separation, no claim about score, J-cut, or L-cut. Burned-in captions are picture, not a transcript of the mix.",
    "nearest_shot": "",
    "confidence": "limit",
    "source": "RC2 session",
})
with (rc2 / "reference_sound_map_full.csv").open("w", encoding="utf-8", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=list(sound_rows[0]))
    writer.writeheader()
    writer.writerows(sound_rows)


class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in {"script", "style"}:
            self.skip += 1

    def handle_endtag(self, tag):
        if tag in {"script", "style"} and self.skip:
            self.skip -= 1

    def handle_data(self, data):
        if self.skip:
            return
        text = data.strip()
        if text:
            self.parts.append(text)


press = rc2 / "originals" / "press"
for path in sorted(press.glob("*.html")):
    parser = TextExtractor()
    parser.feed(path.read_text(encoding="utf-8", errors="replace"))
    out = path.with_suffix(".txt")
    out.write_text("\n".join(parser.parts), encoding="utf-8")

print(json.dumps(coverage, ensure_ascii=False))
