"""Append-only JSONL diagnostics. Never put credentials in these records."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from typing import Any

from .paths import LOGS, ensure_tree


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def write_json(path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")


def log_event(kind: str, **data: Any) -> None:
    ensure_tree()
    record = {"ts": utc_now(), "kind": kind, **data}
    with (LOGS / "studio.jsonl").open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, ensure_ascii=False) + "\n")
