"""Exclusive file locks with a lease. Stale leases can be replaced."""

from __future__ import annotations

import json
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

from .logutil import utc_now
from .paths import LOCKS, agent_id, ensure_tree


class LockError(RuntimeError):
    pass


def _parse(value: str) -> datetime:
    return datetime.fromisoformat(value)


def acquire(name: str, owner: str | None = None, ttl_seconds: int = 3600, payload: dict[str, Any] | None = None) -> dict[str, Any]:
    ensure_tree()
    owner = owner or agent_id()
    path = LOCKS / f"{name}.lock"
    now = datetime.now(timezone.utc)
    record = {
        "name": name,
        "owner": owner,
        "acquired_at": now.isoformat(),
        "expires_at": (now + timedelta(seconds=ttl_seconds)).isoformat(),
        "payload": payload or {},
    }
    flags = os.O_CREAT | os.O_EXCL | os.O_WRONLY
    try:
        fd = os.open(path, flags)
    except FileExistsError:
        existing = read(name)
        if existing and _parse(existing["expires_at"]) > now and existing.get("owner") != owner:
            raise LockError(
                f"lock {name} is held by {existing.get('owner')} until {existing.get('expires_at')}"
            )
        path.unlink(missing_ok=True)
        fd = os.open(path, flags)
    with os.fdopen(fd, "w", encoding="utf-8") as handle:
        json.dump(record, handle, ensure_ascii=False, indent=2)
    return record


def read(name: str) -> dict[str, Any] | None:
    path = LOCKS / f"{name}.lock"
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def release(name: str, owner: str | None = None) -> dict[str, Any]:
    owner = owner or agent_id()
    existing = read(name)
    path = LOCKS / f"{name}.lock"
    if existing is None:
        return {"name": name, "released": False, "reason": "not-held"}
    if existing.get("owner") not in {owner, ""}:
        raise LockError(f"lock {name} is owned by {existing.get('owner')}, not {owner}")
    path.unlink(missing_ok=True)
    return {"name": name, "released": True, "owner": owner, "at": utc_now()}


def lock_path(name: str) -> Path:
    return LOCKS / f"{name}.lock"
