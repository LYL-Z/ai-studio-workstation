"""Call one or more MCP tools in a single stdio session.

Usage: python mcp_call.py --out report.json -- <command> [args...] --call '{"name":"...","arguments":{}}'
"""
import argparse
import json
import subprocess
import sys
import time


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--timeout", type=int, default=60)
    ap.add_argument("cmd", nargs=argparse.REMAINDER)
    args = ap.parse_args()

    cmd = args.cmd[1:] if args.cmd and args.cmd[0] == "--" else args.cmd
    calls = []
    clean = []
    i = 0
    while i < len(cmd):
        if cmd[i] == "--call":
            calls.append(json.loads(cmd[i + 1]))
            i += 2
        else:
            clean.append(cmd[i])
            i += 1

    messages = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {
            "protocolVersion": "2025-06-18", "capabilities": {},
            "clientInfo": {"name": "ai-studio-tool-probe", "version": "1.0"}}},
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
    ]
    for idx, call in enumerate(calls, start=2):
        messages.append({"jsonrpc": "2.0", "id": idx, "method": "tools/call", "params": call})
    payload = "\n".join(json.dumps(m, ensure_ascii=False) for m in messages) + "\n"

    report = {"command": clean, "calls": calls, "started_at": time.strftime("%Y-%m-%dT%H:%M:%S")}
    try:
        proc = subprocess.run(clean, input=payload, capture_output=True, text=True,
                              encoding="utf-8", errors="replace", timeout=args.timeout,
                              cwd="D:/AI-Studio")
        report["returncode"] = proc.returncode
        report["stderr_tail"] = (proc.stderr or "")[-1200:]
        results = {}
        for line in (proc.stdout or "").splitlines():
            line = line.strip()
            if not line.startswith("{"):
                continue
            try:
                msg = json.loads(line)
            except json.JSONDecodeError:
                continue
            mid = msg.get("id")
            if isinstance(mid, int) and mid >= 2:
                results[str(mid - 2)] = msg
        report["results"] = results
        report["ok"] = all("result" in r for r in results.values()) and len(results) == len(calls)
    except subprocess.TimeoutExpired as exc:
        report["timeout"] = True
        report["ok"] = False
        report["stderr_tail"] = str(exc.stderr)[-1200:]
    except Exception as exc:  # noqa: BLE001
        report["exception"] = repr(exc)
        report["ok"] = False

    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(report, fh, ensure_ascii=False, indent=2)
    print(json.dumps(report, ensure_ascii=False, indent=2)[:8000])
    return 0 if report.get("ok") else 1


if __name__ == "__main__":
    sys.exit(main())
