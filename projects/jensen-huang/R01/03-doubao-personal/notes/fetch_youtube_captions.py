"""Fetch public YouTube caption tracks only; no video download, no third-party packages."""
from __future__ import annotations
import json, re, sys, urllib.request
from pathlib import Path
from urllib.parse import urlparse, parse_qs

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36"

def get(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"})
    with urllib.request.urlopen(req, timeout=45) as r:
        return r.read()

def main() -> int:
    if len(sys.argv) != 4:
        print("usage: script.py YOUTUBE_URL VIDEO_ID OUT_DIR")
        return 2
    url, video_id, out_arg = sys.argv[1:]
    out = Path(out_arg)
    out.mkdir(parents=True, exist_ok=True)
    html_b = get(url)
    (out / f"{video_id}_page.html").write_bytes(html_b)
    html = html_b.decode("utf-8", "replace")
    m = re.search(r'"captionTracks":(\[.*?\])', html)
    if not m:
        print("NO_CAPTION_TRACKS")
        return 3
    tracks = json.loads(m.group(1))
    (out / f"{video_id}_caption_tracks.json").write_text(json.dumps(tracks, ensure_ascii=False, indent=2), encoding="utf-8")
    print("TRACKS", [(t.get("languageCode"), t.get("kind"), t.get("name", {}).get("simpleText")) for t in tracks])
    track = next((t for t in tracks if t.get("languageCode") == "en" and t.get("kind") != "asr"), None)
    track = track or next((t for t in tracks if t.get("languageCode") == "en"), tracks[0])
    base = track["baseUrl"]
    cap_url = base + ("&" if "?" in base else "?") + "fmt=json3"
    cap_b = get(cap_url)
    (out / f"{video_id}_captions.json3").write_bytes(cap_b)
    data = json.loads(cap_b.decode("utf-8", "replace"))
    lines = []
    for event in data.get("events", []):
        segs = event.get("segs") or []
        text = "".join(s.get("utf8", "") for s in segs).replace("\n", " ").strip()
        if not text:
            continue
        ms = int(event.get("tStartMs", 0))
        h, rem = divmod(ms, 3600000)
        mi, rem = divmod(rem, 60000)
        sec, milli = divmod(rem, 1000)
        lines.append(f"[{h:02d}:{mi:02d}:{sec:02d}.{milli:03d}] {text}")
    (out / f"{video_id}_captions.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"CAPTION_LINES={len(lines)} OUT={out}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
