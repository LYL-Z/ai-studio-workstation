# -*- coding: utf-8 -*-
"""Download a small set of Commons images whose stored license is explicit."""
import csv
import hashlib
import json
import urllib.request
from pathlib import Path

rc2 = Path(r"D:\AI-Studio\projects\jensen-huang\R01\01-grok\RC2")
wb = Path(r"D:\AI-Studio\projects\jensen-huang\R01\02-workbuddy\rights_evidence\commons_search_candidates.json")
out_dir = rc2 / "originals" / "commons"
out_dir.mkdir(parents=True, exist_ok=True)
items = json.loads(wb.read_text(encoding="utf-8"))["items"]
allowed = ("public domain", "cc by 4.0", "cc by-sa 4.0", "cc by 2.0", "cc by-sa 2.0")
want = ("geforce 256 ddr", "nv10", "cleanroom", "wafer", "server", "cooling", "datacenter", "data center", "alexnet")
picked = []
seen_subject = set()
for item in items:
    license_name = (item.get("license") or "").lower()
    if not any(flag in license_name for flag in allowed):
        continue
    if not str(item.get("mime", "")).startswith("image/"):
        continue
    size = int(item.get("size_bytes") or 0)
    if size <= 0 or size > 8_000_000:
        continue
    title = item.get("title") or ""
    blob = (title + " " + (item.get("description") or "")).lower()
    subject = next((key for key in want if key in blob), None)
    if subject is None or subject in seen_subject:
        continue
    seen_subject.add(subject)
    picked.append(item)
    if len(picked) >= 8:
        break

rows = []
for item in picked:
    url = item["url"].split("?")[0]
    name = url.rsplit("/", 1)[-1]
    dest = out_dir / name
    try:
        request = urllib.request.Request(url, headers={"User-Agent": "AI-Studio-research/1.0 (archive; contact local)"})
        with urllib.request.urlopen(request, timeout=60) as response:
            data = response.read()
        dest.write_bytes(data)
        digest = hashlib.sha256(data).hexdigest()
        (dest.with_suffix(dest.suffix + ".rights.json")).write_text(
            json.dumps({
                "source_url": url,
                "page": item.get("descriptionurl"),
                "license": item.get("license"),
                "license_url": item.get("license_url"),
                "artist": item.get("artist"),
                "date": item.get("date"),
                "sha256": digest,
                "bytes": len(data),
                "note": "License text taken from WorkBuddy's Commons metadata cache and the file was fetched from upload.wikimedia.org. Not cleared for the trailer.",
            }, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        rows.append({
            "file_name": name,
            "bytes": len(data),
            "sha256": digest,
            "license": item.get("license"),
            "page": item.get("descriptionurl"),
            "local_path": str(dest),
            "status": "SAVED",
        })
        print("saved", name, len(data), item.get("license"))
    except Exception as exc:
        rows.append({"file_name": name, "bytes": 0, "sha256": "", "license": item.get("license"), "page": item.get("descriptionurl"), "local_path": "", "status": f"FAILED {exc}"})
        print("fail", name, exc)
(rc2 / "commons_download_log.csv").write_text("", encoding="utf-8")
if rows:
    with (rc2 / "commons_download_log.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
print("picked", len(picked), "saved", sum(1 for row in rows if row["status"] == "SAVED"))
