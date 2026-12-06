"""Task claim, dependency, and handoff records.

Agents do not need a direct RPC channel. A task file plus an exclusive
lock is the coordination primitive.
"""

from __future__ import annotations

import json
from typing import Any

from . import locks
from .logutil import log_event, utc_now, write_json
from .paths import INBOX, TASKS, agent_id, ensure_tree


class TaskError(RuntimeError):
    pass


def task_path(task_id: str):
    return TASKS / f"{task_id}.json"


def create(task_id: str, title: str, details: str = "", depends_on: list[str] | None = None, outputs: list[str] | None = None) -> dict[str, Any]:
    ensure_tree()
    path = task_path(task_id)
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    record = {
        "id": task_id,
        "title": title,
        "details": details,
        "depends_on": depends_on or [],
        "outputs": outputs or [],
        "status": "open",
        "owner": None,
        "claimed_at": None,
        "lease_expires": None,
        "result": None,
        "updated_at": utc_now(),
    }
    write_json(path, record)
    log_event("task.create", task=task_id, agent=agent_id())
    return record


def get(task_id: str) -> dict[str, Any]:
    path = task_path(task_id)
    if not path.exists():
        raise TaskError(f"unknown task {task_id}")
    return json.loads(path.read_text(encoding="utf-8"))


def claim(task_id: str, owner: str | None = None, ttl_seconds: int = 7200) -> dict[str, Any]:
    owner = owner or agent_id()
    record = get(task_id)
    for dep in record.get("depends_on", []):
        dep_record = get(dep)
        if dep_record.get("status") != "done":
            raise TaskError(f"{task_id} is waiting on {dep} ({dep_record.get('status')})")
    if record.get("status") == "done":
        raise TaskError(f"{task_id} is already done")
    lock = locks.acquire(f"task-{task_id}", owner=owner, ttl_seconds=ttl_seconds, payload={"task": task_id})
    record["status"] = "claimed"
    record["owner"] = owner
    record["claimed_at"] = lock["acquired_at"]
    record["lease_expires"] = lock["expires_at"]
    record["updated_at"] = utc_now()
    write_json(task_path(task_id), record)
    log_event("task.claim", task=task_id, agent=owner)
    return record


def complete(task_id: str, result: dict[str, Any], owner: str | None = None, status: str = "done") -> dict[str, Any]:
    owner = owner or agent_id()
    record = get(task_id)
    if record.get("owner") not in {None, owner}:
        raise TaskError(f"{task_id} is owned by {record.get('owner')}")
    record["status"] = status
    record["result"] = result
    record["updated_at"] = utc_now()
    write_json(task_path(task_id), record)
    try:
        locks.release(f"task-{task_id}", owner=owner)
    except locks.LockError:
        pass
    log_event("task.complete", task=task_id, agent=owner, status=status)
    return record


def submit_inbox(agent: str, summary: str, artifacts: list[str], status: str = "submitted") -> dict[str, Any]:
    ensure_tree()
    payload = {
        "agent": agent,
        "status": status,
        "summary": summary,
        "artifacts": artifacts,
        "submitted_at": utc_now(),
    }
    path = INBOX / f"{agent}-result.json"
    write_json(path, payload)
    log_event("handoff.submit", agent=agent, status=status)
    return payload
