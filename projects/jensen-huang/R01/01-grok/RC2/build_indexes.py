# -*- coding: utf-8 -*-
"""Archive indexes, metrics, batch log, manifest, and the safe review zip."""
import csv
import hashlib
import json
import subprocess
import zipfile
from datetime import datetime, timezone
from pathlib import Path

rc2 = Path(r"D:\AI-Studio\projects\jensen-huang\R01\01-grok\RC2")
now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
notes = json.loads((rc2 / "notes_reviewed.json").read_text(encoding="utf-8"))


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def write_csv(name, rows):
    path = rc2 / name
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    return path


press = [
    ("nvidia-2026-11-08-board-statement.html", "2026-11-08", "https://investor.nvidia.com/news/press-release-details/2026/Statement-from-NVIDIA-Board-of-Directors/default.aspx", "Board opens an independent investigation. Not a finding."),
    ("nvidia-2026-11-12-ceo-transition.html", "2026-11-12", "https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-CEO-Transition/default.aspx", "Resignation effective immediately. Kress interim CEO. Jones first chair."),
    ("nvidia-2026-11-23-reinstatement.html", "2026-11-23", "https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Board-Reinstates-Jensen-Huang-as-President-CEO-and-Board-Director/default.aspx", "Unanimous reinstatement as CEO and director, not chair. Investigation continues."),
]
downloads = []
for name, date, url, event in press:
    path = rc2 / "originals" / "press" / name
    downloads.append({
        "file_name": name,
        "bytes": path.stat().st_size,
        "sha256": sha256(path),
        "source_url": url,
        "publisher": "NVIDIA Investor Relations",
        "published": date,
        "downloaded_at": now,
        "media_type": "html",
        "resolution": "",
        "fps": "",
        "duration_s": "",
        "video_codec": "",
        "audio": "",
        "rights_holder": "NVIDIA Corporation",
        "license": "Public company announcement. Saved for research. Not a film license.",
        "use_scope": "Research and quotation with attribution. Not trailer picture.",
        "event": event,
        "timecode": "",
        "narrative_function": "Document on screen, or voice read from this text. Not a reenactment.",
        "picture_quality": "text",
        "ai_risk": "no",
        "local_path": str(path),
        "status": "SAVED",
    })

news = list((rc2 / "originals" / "sec").glob("*.html"))
for path in news:
    downloads.append({
        "file_name": path.name,
        "bytes": path.stat().st_size,
        "sha256": sha256(path),
        "source_url": "https://nvidianews.nvidia.com/news/statement-from-nvidia-board-of-directors",
        "publisher": "NVIDIA Newsroom",
        "published": "2026-11-08",
        "downloaded_at": "prior RC2 session",
        "media_type": "html",
        "resolution": "",
        "fps": "",
        "duration_s": "",
        "video_codec": "",
        "audio": "",
        "rights_holder": "NVIDIA Corporation",
        "license": "Public company announcement. Research copy.",
        "use_scope": "Research. Cross-check against the investor-relations copy.",
        "event": "Same 8 November statement, newsroom wrapper.",
        "timecode": "",
        "narrative_function": "Duplicate carrier of the 8 November statement.",
        "picture_quality": "text",
        "ai_risk": "no",
        "local_path": str(path),
        "status": "SAVED",
    })
write_csv("DOWNLOAD-MANIFEST.csv", downloads)

sources = [
    ("G-001", "NVIDIA IR 8 Nov 2026", "NVIDIA", "2026-11-08", press[0][2], "SAVED", "grok_rc2", "Opened and saved this round."),
    ("G-002", "NVIDIA IR 12 Nov 2026", "NVIDIA", "2026-11-12", press[1][2], "SAVED", "grok_rc2", "Opened and saved this round."),
    ("G-003", "NVIDIA IR 23 Nov 2026", "NVIDIA", "2026-11-23", press[2][2], "SAVED", "grok_rc2", "Opened and saved this round."),
    ("G-004", "SEC 8-K 11 Nov 2026", "U.S. SEC", "2026-11-11", "https://www.sec.gov/Archives/edgar/data/1045810/000104581026000082/nvda-20261111.htm", "BLOCKED_403", "grok_rc2", "Search snippet only. Earlier download returned 403. Not bypassed."),
    ("G-005", "SEC 8-K 22 Nov 2026", "U.S. SEC", "2026-11-22", "https://www.sec.gov/Archives/edgar/data/1045810/000104581026000090/nvda-20261122.htm", "BLOCKED_403", "grok_rc2", "Search snippet only. Not bypassed."),
    ("G-006", "Senate hearing page", "U.S. Senate Banking", "2026-12-03", "https://www.banking.senate.gov/hearings/protecting-americas-ai-advantage-oversight-of-us-export-controls", "NOT_OPENED", "task_seed", "Not reopened this round."),
    ("G-007", "Hearing video", "C-SPAN / YouTube", "2026-12-03", "https://www.youtube.com/watch?v=KHXsEA4Pg18", "NOT_DOWNLOADED", "task_seed", "Not watched. No timecodes adopted."),
    ("G-008", "C-SPAN program page", "C-SPAN", "2026-12-03", "https://www.c-span.org/program/senate-committee/reinstated-nvidia-ceo-jensen-huang-publicly-testifies-over-spy-scandal/688593", "SEARCH_HIT_ONLY", "grok_rc2", "URL seen in search. Page not opened. Video not downloaded."),
    ("G-009", "House transcript release", "U.S. House", "2026-12-04", "https://foreignaffairs.house.gov/news/press-releases/chairmen-mast-and-moolenaar-release-complete-transcript-of-jensen-huang-transcribed-interview", "NOT_OPENED", "task_seed", "WorkBuddy holds a local PDF. Not read here."),
    ("G-010", "CHM oral history", "Computer History Museum", "2024-08-09", "https://www.youtube.com/watch?v=0c8i4T9BSqY", "NOT_DOWNLOADED", "task_seed", "Collection 102809035. Rights remain with the museum."),
    ("G-011", "OSU 2009 commencement", "Oregon State", "2009", "https://www.youtube.com/watch?v=lMW5v7wK7zo", "NOT_DOWNLOADED", "task_seed", "Not opened."),
    ("G-012", "Stanford interview", "Stanford", "2024-03-05", "https://www.youtube.com/watch?v=lXLBTBBil2U", "NOT_DOWNLOADED", "task_seed", "Not opened."),
    ("G-013", "Caltech 2024 commencement note", "Caltech", "2024", "https://commencement.caltech.edu/news/2024-commencement-speaker-jensen-huang", "NOT_OPENED", "task_seed", "Not opened."),
    ("G-014", "NVIDIA corporate multimedia", "NVIDIA", "", "https://nvidianews.nvidia.com/multimedia/corporate", "NOT_OPENED", "task_seed", "Not a substitute for the 2026 hearing."),
    ("G-015", "Jensen talks index", "jensentalks.com", "", "https://www.jensentalks.com/", "NOT_USED", "task_seed", "Index only. Not an authority and not a licensor."),
]
write_csv("SOURCE-INDEX.csv", [
    {
        "source_id": a, "title": b, "publisher": c, "event_date": d, "url": e,
        "status": f, "discovered_by": g, "note": h,
    }
    for a, b, c, d, e, f, g, h in sources
])

write_csv("OVERSEAS-ASSET-INDEX.csv", [
    {
        "asset_id": row["file_name"],
        "kind": "document",
        "event_date": row["published"],
        "status": row["status"],
        "rights": row["license"],
        "discovered_by": "grok_rc2",
        "local_path": row["local_path"],
        "sha256": row["sha256"],
        "note": row["event"],
    }
    for row in downloads
])

write_csv("VIDEO-SELECTS.csv", [
    {
        "select_id": "V-NONE",
        "source": "",
        "timecode_in": "",
        "timecode_out": "",
        "what_is_visible": "",
        "status": "NO_VIDEO_SAVED",
        "rights": "",
        "note": "No hearing, early-life, or technology video was downloaded or watched this round. GTC talks were not used as a substitute.",
    }
])

write_csv("PHOTO-SELECTS.csv", [
    {
        "select_id": "P-NONE",
        "source": "",
        "status": "NO_PHOTO_SAVED",
        "rights": "",
        "note": "No historical still was saved. No synthetic portrait was made. WorkBuddy stills were not copied.",
    }
])

write_csv("RIGHTS-MATRIX.csv", [
    {"class": "SAVED_PRESS_PAGE", "may_quote_in_research": "yes", "may_use_in_trailer": "no", "why": "Company announcement saved for the file. Picture use still needs a decision."},
    {"class": "SEC_FILING", "may_quote_in_research": "not_yet", "may_use_in_trailer": "no", "why": "Page returned 403 here. Do not bypass."},
    {"class": "CSPAN_OR_YOUTUBE", "may_quote_in_research": "no", "may_use_in_trailer": "no", "why": "Not watched. Film use needs a license even for a public hearing."},
    {"class": "CLOSED_DOOR", "may_quote_in_research": "transcript_only_later", "may_use_in_trailer": "no", "why": "No interior picture exists to collect. Do not stage one."},
    {"class": "REFERENCE_SCREEN_RECORDING", "may_quote_in_research": "internal", "may_use_in_trailer": "no", "why": "Research only. Do not publish frames or contact sheets."},
    {"class": "WORKBUDDY_LOCAL", "may_quote_in_research": "after_reread", "may_use_in_trailer": "no", "why": "Their handoff already says nothing is cleared for picture."},
])

batches = []
for ref, count in (("REF-A", 104), ("REF-B", 68)):
    for num in range(1, count + 1, 4):
        sheet = (num - 1) // 4 + 1
        ids = list(range(num, min(num + 4, count + 1)))
        texts = [notes.get(f"{ref}:{i}", "") for i in ids]
        read = all(texts)
        batches.append({
            "batch": f"{ref}-sheet-{sheet:02d}",
            "shots": [f"{ref}-S{i:03d}" for i in ids],
            "read": read,
            "analysis": " | ".join(texts) if read else "Sheet not read.",
            "evidence": f"REFERENCE-CONTACT-SHEETS/{ref}/{ref}-sheet-{sheet:02d}.jpg",
        })
with (rc2 / "visual_review_batches.jsonl").open("w", encoding="utf-8") as handle:
    for row in batches:
        handle.write(json.dumps(row, ensure_ascii=False) + "\n")

probe = {}
videos = {
    "REF-A": r"D:\Jensenhuang\奥本海默\SVID_20261206_155312_1.mp4",
    "REF-B": r"D:\Jensenhuang\奥本海默\SVID_20261206_165531_1.mp4",
}
for ref, path in videos.items():
    proc = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration,size,bit_rate",
         "-show_entries", "stream=codec_type,codec_name,width,height,avg_frame_rate,nb_frames,sample_rate,channels",
         "-of", "json", path],
        capture_output=True, text=True, check=False,
    )
    probe[ref] = json.loads(proc.stdout) if proc.returncode == 0 else {"error": proc.stderr[-400:]}
    (rc2 / "tool_evidence" / f"{ref}-ffprobe-rc2.json").write_text(
        proc.stdout or proc.stderr, encoding="utf-8")

coverage = json.loads((rc2 / "VISUAL-REVIEW-COVERAGE.json").read_text(encoding="utf-8"))
metrics = {
    "generated_at": now,
    "visual": coverage,
    "audio_measured": {
        "REF-A": {"integrated_lufs": -16.8, "lra_lu": 9.8, "silence_gate_db": -36, "source": "../tool_evidence/REF-A-audio.txt"},
        "REF-B": {"integrated_lufs": -16.0, "lra_lu": 18.5, "silence_gate_db": -36, "source": "../tool_evidence/REF-B-audio.txt"},
    },
    "hearing": "not_heard",
    "speech_recognition": "not_run",
    "ffprobe_rc2": probe,
    "sha256_expected": {
        "REF-A": "0a81d1c8c027d97455430872e2f1a7b3c0bcb356bee0e752873951f3ad83e97d",
        "REF-B": "2071bd327cea2d1f11a02c37611f6e7b4918f6dd5971ffbff814ed6e3de45599",
    },
    "note": "SHA256 was matched in the prior round and was not recomputed here. 50 fps is the screen recording.",
}
(rc2 / "reference_metrics.json").write_text(json.dumps(metrics, ensure_ascii=False, indent=2), encoding="utf-8")

manifest_lines = []
for path in sorted(rc2.rglob("*")):
    if not path.is_file():
        continue
    if path.name == "MANIFEST.sha256" or path.suffix == ".zip":
        continue
    rel = path.relative_to(rc2).as_posix()
    manifest_lines.append(f"{sha256(path)}  {rel}")
(rc2 / "MANIFEST.sha256").write_text("\n".join(manifest_lines) + "\n", encoding="utf-8")

safe_suffix = {".md", ".csv", ".json", ".jsonl", ".txt"}
zip_path = rc2 / "CHATGPT-REVIEW-PACK.zip"
if zip_path.exists():
    zip_path.unlink()
with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as pack:
    for path in sorted(rc2.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in safe_suffix:
            continue
        if "frames" in path.parts or "REFERENCE-CONTACT-SHEETS" in path.parts:
            continue
        pack.write(path, path.relative_to(rc2).as_posix())

print(json.dumps({
    "downloads": len(downloads),
    "sources": len(sources),
    "batches": len(batches),
    "batches_read": sum(1 for b in batches if b["read"]),
    "zip_bytes": zip_path.stat().st_size,
    "ffprobe_ok": {k: "error" not in v for k, v in probe.items()},
}, ensure_ascii=False))
