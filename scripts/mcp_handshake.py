"""Real stdio MCP handshake probe.

Launches a local MCP server as a subprocess, sends initialize + initialized +
tools/list over stdin, and parses stdout. No network, no credentials.

Usage:
  python mcp_handshake.py --name <label> --out <report.json> -- <command> [args...]
"""
import argparse
import json
import subprocess
import sys
import time


def build_messages():
    init = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "initialize",
        "params": {
            "protocolVersion": "2025-06-18",
            "capabilities": {},
            "clientInfo": {"name": "ai-studio-handshake-probe", "version": "1.0"},
        },
    }
    ready = {"jsonrpc": "2.0", "method": "notifications/initialized"}
    tools = {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}}
    return "\n".join(json.dumps(m, ensure_ascii=False) for m in (init, ready, tools)) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--timeout", type=int, default=45)
    ap.add_argument("cmd", nargs=argparse.REMAINDER)
    args = ap.parse_args()

    cmd = args.cmd[1:] if args.cmd and args.cmd[0] == "--" else args.cmd
    if not cmd:
        print(json.dumps({"error": "empty command"}, ensure_ascii=False))
        return 2

    started = time.time()
    result = {
        "probe": "mcp_handshake.py",
        "name": args.name,
        "command": cmd,
        "started_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
    }
    try:
        proc = subprocess.run(
            cmd,
            input=build_messages(),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=args.timeout,
            cwd="D:/AI-Studio",
        )
        result["returncode"] = proc.returncode
        result["stdout_bytes"] = len(proc.stdout or "")
        result["stderr_tail"] = (proc.stderr or "")[-1500:]
        parsed = []
        for line in (proc.stdout or "").splitlines():
            line = line.strip()
            if not line.startswith("{"):
                continue
            try:
                parsed.append(json.loads(line))
            except json.JSONDecodeError:
                continue
        result["jsonrpc_messages"] = len(parsed)
        for msg in parsed:
            if msg.get("id") == 1 and "result" in msg:
                r = msg["result"]
                result["initialize"] = {
                    "protocolVersion": r.get("protocolVersion"),
                    "serverInfo": r.get("serverInfo"),
                    "capabilities": r.get("capabilities"),
                }
            if msg.get("id") == 1 and "error" in msg:
                result["initialize_error"] = msg["error"]
            if msg.get("id") == 2 and "result" in msg:
                tools = msg["result"].get("tools", [])
                result["tools_count"] = len(tools)
                result["tools"] = sorted(t.get("name", "") for t in tools)
            if msg.get("id") == 2 and "error" in msg:
                result["tools_error"] = msg["error"]
        result["handshake_ok"] = bool(result.get("initialize")) and result.get("tools_count", 0) > 0
    except subprocess.TimeoutExpired as exc:
        result["timeout"] = True
        result["stderr_tail"] = (exc.stderr or b"")[-1500:].decode("utf-8", "replace") if isinstance(exc.stderr, bytes) else str(exc.stderr)[-1500:]
        result["handshake_ok"] = False
    except Exception as exc:  # noqa: BLE001
        result["exception"] = repr(exc)
        result["handshake_ok"] = False

    result["elapsed_sec"] = round(time.time() - started, 2)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(result, fh, ensure_ascii=False, indent=2)
    print(json.dumps({k: v for k, v in result.items() if k != "stderr_tail"}, ensure_ascii=False, indent=2))
    return 0 if result.get("handshake_ok") else 1


if __name__ == "__main__":
    sys.exit(main())
