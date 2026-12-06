# -*- coding: utf-8 -*-
import csv
import hashlib
import json
import zipfile
from datetime import datetime, timezone
from pathlib import Path

rc2 = Path(r"D:\AI-Studio\projects\jensen-huang\R01\01-grok\RC2")
now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


assets = [
    {
        "file_name": "Canopus_GeForce_256_DDR.png",
        "event": "Photograph of a Canopus board using an early NVIDIA graphics chip. The file date is 2010. The hardware is older than the photograph. Not a portrait and not a film frame.",
        "license": "Public domain. Confirmed by Commons API. Research copy. Not cleared for the trailer.",
        "use": "Early hardware scale. Product still, carpet background, limited cinematic value.",
        "kind": "photo",
    },
    {
        "file_name": "Energy_Efficient_Processors.jpg",
        "event": "Two people beside a wall of cooling fans. Intel Free Press, 2013-09-05. Not an NVIDIA site and not a 2026 event.",
        "license": "CC BY 2.0. Attribution required. Confirmed by Commons API. Not cleared for the trailer.",
        "use": "Human scale next to machines. Identifiable people remain a likeness issue.",
        "kind": "photo",
    },
    {
        "file_name": "Nvidia_DGX_GB200.jpg",
        "event": "A rack of NVIDIA compute hardware, photographed as a full-height cabinet. No person in frame.",
        "license": "CC BY-SA 4.0. Author Pokiiri. Share-alike applies to derivatives. Confirmed by Commons API. Not cleared for the trailer.",
        "use": "Infrastructure scale. Do not treat it as a portrait of Jensen Huang.",
        "kind": "photo",
    },
    {
        "file_name": "AlexNet_Original_block_diagram.svg",
        "event": "A block diagram of a neural-network architecture. A drawing, not a photograph of a machine.",
        "license": "CC BY-SA 4.0. Confirmed by Commons API. Not cleared for the trailer.",
        "use": "Diagram only. Do not present it as historical footage.",
        "kind": "diagram",
    },
]

manifest_path = rc2 / "DOWNLOAD-MANIFEST.csv"
with manifest_path.open(encoding="utf-8", newline="") as handle:
    reader = csv.DictReader(handle)
    manifest_fields = reader.fieldnames
    manifest_rows = list(reader)
existing = {row["file_name"] for row in manifest_rows}
for asset in assets:
    path = rc2 / "originals" / "commons" / asset["file_name"]
    if asset["file_name"] in existing or not path.exists():
        continue
    manifest_rows.append({
        "file_name": asset["file_name"],
        "bytes": path.stat().st_size,
        "sha256": sha256(path),
        "source_url": json.loads(Path(str(path) + ".rights.json").read_text(encoding="utf-8")).get("source_url", ""),
        "publisher": "Wikimedia Commons",
        "published": "",
        "downloaded_at": now,
        "media_type": path.suffix.lstrip("."),
        "resolution": "",
        "fps": "",
        "duration_s": "",
        "video_codec": "",
        "audio": "",
        "rights_holder": "see rights json",
        "license": asset["license"],
        "use_scope": "Research only.",
        "event": asset["event"],
        "timecode": "",
        "narrative_function": asset["use"],
        "picture_quality": "see file",
        "ai_risk": "no",
        "local_path": str(path),
        "status": "SAVED",
    })
with manifest_path.open("w", encoding="utf-8", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=manifest_fields)
    writer.writeheader()
    writer.writerows(manifest_rows)

index_path = rc2 / "OVERSEAS-ASSET-INDEX.csv"
with index_path.open(encoding="utf-8", newline="") as handle:
    reader = csv.DictReader(handle)
    index_fields = reader.fieldnames
    index_rows = list(reader)
known = {row["asset_id"] for row in index_rows}
for asset in assets:
    path = rc2 / "originals" / "commons" / asset["file_name"]
    if asset["file_name"] in known or not path.exists():
        continue
    index_rows.append({
        "asset_id": asset["file_name"],
        "kind": asset["kind"],
        "event_date": "",
        "status": "SAVED",
        "rights": asset["license"],
        "discovered_by": "grok_rc2_from_commons",
        "local_path": str(path),
        "sha256": sha256(path),
        "note": asset["event"],
    })
with index_path.open("w", encoding="utf-8", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=index_fields)
    writer.writeheader()
    writer.writerows(index_rows)

photos = [{
    "select_id": asset["file_name"],
    "source": "Wikimedia Commons",
    "status": "SAVED_RESEARCH_ONLY",
    "rights": asset["license"],
    "note": asset["event"] + " " + asset["use"],
} for asset in assets if asset["kind"] == "photo"]
with (rc2 / "PHOTO-SELECTS.csv").open("w", encoding="utf-8", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=list(photos[0]))
    writer.writeheader()
    writer.writerows(photos)

manifest_lines = []
for path in sorted(rc2.rglob("*")):
    if path.is_file() and path.name != "MANIFEST.sha256" and path.suffix != ".zip":
        manifest_lines.append(f"{sha256(path)}  {path.relative_to(rc2).as_posix()}")
(rc2 / "MANIFEST.sha256").write_text("\n".join(manifest_lines) + "\n", encoding="utf-8")

safe = {".md", ".csv", ".json", ".jsonl", ".txt"}
zip_path = rc2 / "CHATGPT-REVIEW-PACK.zip"
if zip_path.exists():
    zip_path.unlink()
with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as pack:
    for path in sorted(rc2.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in safe:
            continue
        if "frames" in path.parts or "REFERENCE-CONTACT-SHEETS" in path.parts:
            continue
        pack.write(path, path.relative_to(rc2).as_posix())
    pack.write(rc2 / "MANIFEST.sha256", "MANIFEST.sha256")
print("manifest_rows", len(manifest_rows), "zip", zip_path.stat().st_size)
