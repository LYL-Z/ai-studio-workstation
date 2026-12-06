"""A single-writer GPU lease.

This does not kill other processes. It refuses a new studio GPU job when
a lease is still valid or when free VRAM is below the request.
"""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path
from typing import Any

from . import locks
from .logutil import log_event
from .paths import agent_id


def nvidia_smi() -> dict[str, Any]:
    executable = shutil.which("nvidia-smi")
    if not executable:
        return {"available": False, "reason": "nvidia-smi not on PATH"}
    completed = subprocess.run(
        [
            executable,
            "--query-gpu=name,memory.used,memory.total,utilization.gpu,driver_version",
            "--format=csv,noheader,nounits",
        ],
        capture_output=True,
        text=True,
        timeout=20,
        check=False,
    )
    if completed.returncode != 0:
        return {
            "available": False,
            "reason": (completed.stderr or completed.stdout or "nvidia-smi failed").strip(),
        }
    line = completed.stdout.strip().splitlines()[0]
    name, used, total, util, driver = [part.strip() for part in line.split(",")]
    used_mb = int(float(used))
    total_mb = int(float(total))
    return {
        "available": True,
        "name": name,
        "memory_used_mb": used_mb,
        "memory_total_mb": total_mb,
        "memory_free_mb": total_mb - used_mb,
        "utilization_gpu": int(float(util)),
        "driver_version": driver,
    }


CANONICAL_LOCK = Path(r"D:\AI-Studio\scripts\studio-lock.ps1")


def _canonical(action: str, owner: str, ttl_minutes: int = 30, purpose: str = "") -> subprocess.CompletedProcess[str]:
    command = [
        "powershell",
        "-NoProfile",
        "-File",
        str(CANONICAL_LOCK),
        "-Resource",
        "gpu",
        "-Agent",
        owner,
        "-Action",
        action,
    ]
    if action in {"acquire", "renew"}:
        command.extend(["-TtlMinutes", str(max(1, ttl_minutes)), "-Purpose", purpose or action])
    return subprocess.run(command, capture_output=True, text=True, timeout=40, check=False)


def status() -> dict[str, Any]:
    listed = _canonical("status", agent_id())
    return {
        "gpu": nvidia_smi(),
        "canonical_lock": (listed.stdout or listed.stderr or "").strip(),
        "authority": "D:\\AI-Studio\\locks\\gpu.lock",
    }


def acquire(task: str, vram_mb: int, owner: str | None = None, ttl_seconds: int = 1800) -> dict[str, Any]:
    owner = owner or agent_id()
    gpu = nvidia_smi()
    if gpu.get("available") and gpu.get("memory_free_mb", 0) < vram_mb:
        reason = (
            f"need {vram_mb} MB free, observed {gpu.get('memory_free_mb')} MB free "
            f"on {gpu.get('name')}"
        )
        log_event("gpu.refuse", task=task, agent=owner, reason=reason)
        raise locks.LockError(reason)
    completed = _canonical("acquire", owner, max(1, (ttl_seconds + 59) // 60), task)
    if completed.returncode != 0:
        reason = (completed.stdout or completed.stderr or "gpu lock refused").strip()
        log_event("gpu.refuse", task=task, agent=owner, reason=reason)
        raise locks.LockError(reason)
    record = {"owner": owner, "task": task, "vram_mb": vram_mb, "stdout": completed.stdout.strip()}
    log_event("gpu.acquire", task=task, agent=owner, vram_mb=vram_mb)
    return record


def release(owner: str | None = None) -> dict[str, Any]:
    owner = owner or agent_id()
    completed = _canonical("release", owner)
    result = {"released": completed.returncode == 0, "stdout": (completed.stdout or completed.stderr).strip()}
    log_event("gpu.release", agent=owner, released=result["released"])
    if completed.returncode != 0:
        raise locks.LockError(result["stdout"])
    return result
