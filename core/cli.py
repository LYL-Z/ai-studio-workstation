"""Command line entry for the shared workstation."""

from __future__ import annotations

import argparse
import json

from . import tasks
from .benchmarks import run as run_benchmarks
from .diagnose import run as run_diagnose
from .gpu_queue import acquire, release, status
from .logutil import utc_now
from .mcp_client import handshake
from .paths import ROOT, agent_id, ensure_tree
from .render_sample import render


def main(argv: list[str] | None = None) -> int:
    ensure_tree()
    parser = argparse.ArgumentParser(prog="ai-studio")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("diagnose")
    sub.add_parser("benchmark")
    sub.add_parser("mcp-handshake")
    sub.add_parser("gpu-status")
    gpu_acquire = sub.add_parser("gpu-acquire")
    gpu_acquire.add_argument("--task", required=True)
    gpu_acquire.add_argument("--vram-mb", type=int, required=True)
    gpu_acquire.add_argument("--ttl", type=int, default=1800)
    sub.add_parser("gpu-release")

    create = sub.add_parser("task-create")
    create.add_argument("--id", required=True)
    create.add_argument("--title", required=True)
    create.add_argument("--details", default="")
    claim = sub.add_parser("task-claim")
    claim.add_argument("--id", required=True)
    complete = sub.add_parser("task-complete")
    complete.add_argument("--id", required=True)
    complete.add_argument("--result-json", required=True)
    sub.add_parser("render-sample")

    args = parser.parse_args(argv)
    if args.command == "diagnose":
        report = run_diagnose()
        print(json.dumps({"root": str(ROOT), "counts": report["counts"], "report": str(ROOT / "reports" / "verification.json")}, ensure_ascii=False))
        return 0
    if args.command == "benchmark":
        print(json.dumps(run_benchmarks(), ensure_ascii=False))
        return 0
    if args.command == "mcp-handshake":
        print(json.dumps(handshake(), ensure_ascii=False))
        return 0
    if args.command == "gpu-status":
        print(json.dumps(status(), ensure_ascii=False))
        return 0
    if args.command == "gpu-acquire":
        print(json.dumps(acquire(args.task, args.vram_mb, ttl_seconds=args.ttl), ensure_ascii=False))
        return 0
    if args.command == "gpu-release":
        print(json.dumps(release(), ensure_ascii=False))
        return 0
    if args.command == "task-create":
        print(json.dumps(tasks.create(args.id, args.title, args.details), ensure_ascii=False))
        return 0
    if args.command == "task-claim":
        print(json.dumps(tasks.claim(args.id), ensure_ascii=False))
        return 0
    if args.command == "task-complete":
        print(json.dumps(tasks.complete(args.id, json.loads(args.result_json)), ensure_ascii=False))
        return 0
    if args.command == "render-sample":
        print(json.dumps({"started": utc_now(), "agent": agent_id()}))
        report = render()
        print(json.dumps({"passed": report["qc"]["passed"], "output": report["output"]}, ensure_ascii=False))
        return 0 if report["qc"]["passed"] else 2
    return 1
