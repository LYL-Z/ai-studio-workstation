# -*- coding: utf-8 -*-
import json
from pathlib import Path

items = json.loads(Path(r"D:\AI-Studio\projects\jensen-huang\R01\02-workbuddy\rights_evidence\commons_search_candidates.json").read_text(encoding="utf-8"))["items"]
keys = ("wafer", "clean", "server", "cool", "water", "hand", "corridor", "door", "fan", "chip", "silicon", "fab")
for item in items:
    blob = ((item.get("title") or "") + " " + (item.get("description") or "")).lower()
    if not any(key in blob for key in keys):
        continue
    size = int(item.get("size_bytes") or 0)
    if size > 8_000_000:
        continue
    print(f"{size:8d} | {(item.get('license') or '')[:32]:32} | {item.get('title')}")
