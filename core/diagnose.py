"""Measure the workstation. A catalog note is not a passing probe."""

from __future__ import annotations

import json
import platform
import shutil
import subprocess
import urllib.request
from pathlib import Path

from . import locks, tasks
from .catalog import entries
from .gpu_queue import nvidia_smi
from .logutil import log_event, utc_now, write_json
from .mcp_client import handshake
from .paths import REPORTS, ROOT, VENV_PYTHON, ensure_tree


def _run(command: list[str], timeout: int = 30) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        command,
        capture_output=True,
        text=True,
        timeout=timeout,
        check=False,
    )


def _clip(text: str, limit: int = 500) -> str:
    text = (text or "").strip()
    return text[:limit]


def probe_one(entry: dict) -> dict:
    probe = entry["probe"]
    kind = probe["type"]
    result = {
        "id": entry["id"],
        "name": entry["name"],
        "category": entry["category"],
        "license": entry["license"],
        "cost": entry["cost"],
        "source": entry["source"],
        "note": entry.get("note", ""),
        "status": "BLOCKED",
        "evidence": "",
    }
    try:
        if kind == "command":
            executable = probe["cmd"][0]
            if executable.lower().endswith("python.exe") and not Path(executable).exists():
                result["status"] = "BLOCKED"
                result["evidence"] = f"missing interpreter {executable}"
                return result
            if not executable.lower().endswith("python.exe") and shutil.which(executable) is None and not Path(executable).exists():
                result["status"] = "MISSING"
                result["evidence"] = f"{executable} not on PATH"
                return result
            completed = _run(probe["cmd"])
            output = (completed.stdout or "") + (completed.stderr or "")
            if completed.returncode == 0 and probe["expect"] in output:
                result["status"] = "VERIFIED"
            else:
                result["status"] = "BLOCKED"
            result["evidence"] = _clip(output) or f"exit {completed.returncode}"
        elif kind == "path-version":
            path = Path(probe["path"])
            if not path.exists():
                result["status"] = "MISSING"
                result["evidence"] = f"missing {path}"
                return result
            completed = _run([str(path), *probe["args"]], timeout=60)
            output = (completed.stdout or "") + (completed.stderr or "")
            if completed.returncode == 0 and probe["expect"].lower() in output.lower():
                result["status"] = "VERIFIED"
            else:
                result["status"] = "INSTALLED"
            result["evidence"] = _clip(output) or f"exit {completed.returncode}"
        elif kind == "path":
            path = Path(probe["path"])
            result["status"] = "INSTALLED" if path.exists() else "MISSING"
            result["evidence"] = str(path if path.exists() else f"missing {path}")
        elif kind == "file":
            path = Path(probe["path"])
            if not path.exists():
                result["status"] = "MISSING"
                result["evidence"] = f"missing {path}"
                return result
            size = path.stat().st_size
            result["status"] = "INSTALLED" if size >= probe.get("min_bytes", 1) else "BLOCKED"
            result["evidence"] = f"{path} bytes={size}"
        elif kind == "http":
            try:
                with urllib.request.urlopen(probe["url"], timeout=3) as response:
                    body = response.read(800).decode("utf-8", errors="replace")
                result["status"] = "VERIFIED" if response.status == 200 else "INSTALLED"
                result["evidence"] = _clip(body)
            except Exception as exc:  # noqa: BLE001 - the probe must record the real failure
                result["status"] = "CONDITIONAL"
                result["evidence"] = f"endpoint not reachable: {exc}"
        elif kind == "manual":
            result["status"] = probe["status"]
            result["evidence"] = probe["evidence"]
        else:
            result["status"] = "BLOCKED"
            result["evidence"] = f"unknown probe {kind}"
    except Exception as exc:  # noqa: BLE001
        result["status"] = "BLOCKED"
        result["evidence"] = f"{type(exc).__name__}: {exc}"
    return result


def coordination_self_test() -> dict:
    task_id = "self-test-coordination"
    tasks.create(task_id, "Coordination self-test", "Created and removed by diagnose.")
    claimed = tasks.claim(task_id, ttl_seconds=120)
    done = tasks.complete(task_id, {"ok": True})
    released = locks.read(f"task-{task_id}") is None
    tasks.task_path(task_id).unlink(missing_ok=True)
    ok = claimed["status"] == "claimed" and done["status"] == "done" and released
    return {
        "id": "coordination",
        "name": "Task claim and file lock",
        "category": "coordination",
        "license": "AI-Studio first-party",
        "cost": "free-local",
        "source": str(ROOT / "core"),
        "note": "",
        "status": "VERIFIED" if ok else "BLOCKED",
        "evidence": json.dumps({"claimed": claimed["status"], "done": done["status"], "lock_released": released}),
    }


def environment() -> dict:
    gpu = nvidia_smi()
    return {
        "measured_at": utc_now(),
        "root": str(ROOT),
        "platform": platform.platform(),
        "processor": platform.processor(),
        "python": platform.python_version(),
        "machine": platform.machine(),
        "venv_python": str(VENV_PYTHON),
        "venv_python_exists": VENV_PYTHON.exists(),
        "gpu": gpu,
    }


def run() -> dict:
    ensure_tree()
    measured = [probe_one(entry) for entry in entries()]
    measured.append(coordination_self_test())
    try:
        mcp = handshake()
        measured.append(
            {
                "id": "studio-mcp",
                "name": "AI-Studio stdio MCP",
                "category": "mcp",
                "license": "AI-Studio first-party",
                "cost": "free-local",
                "source": str(ROOT / "mcp-servers" / "studio_mcp.py"),
                "note": "Loopback stdio only. It is not bound to a network port.",
                "status": "VERIFIED" if mcp.get("ok") else "BLOCKED",
                "evidence": json.dumps(mcp, ensure_ascii=False)[:800],
            }
        )
    except Exception as exc:  # noqa: BLE001
        measured.append(
            {
                "id": "studio-mcp",
                "name": "AI-Studio stdio MCP",
                "category": "mcp",
                "license": "AI-Studio first-party",
                "cost": "free-local",
                "source": str(ROOT / "mcp-servers" / "studio_mcp.py"),
                "note": "",
                "status": "BLOCKED",
                "evidence": f"{type(exc).__name__}: {exc}",
            }
        )
    counts: dict[str, int] = {}
    for item in measured:
        counts[item["status"]] = counts.get(item["status"], 0) + 1
    report = {"measured_at": utc_now(), "environment": environment(), "counts": counts, "tools": measured}
    write_json(REPORTS / "verification.json", report)
    write_json(ROOT / "tools" / "registry.json", {"generated_at": report["measured_at"], "tools": measured})
    (REPORTS / "capability-matrix.md").write_text(render_matrix(report), encoding="utf-8")
    log_event("diagnose.complete", counts=counts)
    return report


def render_matrix(report: dict) -> str:
    lines = [
        "# AI-Studio 能力矩阵",
        "",
        f"测量时间：{report['measured_at']}",
        "",
        "状态只来自本机探针。`INSTALLED` 表示文件或程序在，但没有完成本阶段要求的运行验证。",
        "",
        "| 状态 | 数量 |",
        "| --- | ---: |",
    ]
    for key in ("VERIFIED", "INSTALLED", "AVAILABLE", "CONDITIONAL", "BLOCKED", "REJECTED", "MISSING"):
        lines.append(f"| {key} | {report['counts'].get(key, 0)} |")
    lines.extend(["", "| ID | 工具 | 类别 | 状态 | 许可证 / 费用 | 证据 |", "| --- | --- | --- | --- | --- | --- |"])
    for item in report["tools"]:
        evidence = item["evidence"].replace("\n", " ").replace("|", "/")[:180]
        lines.append(
            f"| {item['id']} | {item['name']} | {item['category']} | {item['status']} | {item['license']} / {item['cost']} | {evidence} |"
        )
    lines.append("")
    return "\n".join(lines)
