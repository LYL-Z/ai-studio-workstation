#!/usr/bin/env python3
"""
mcp_probe.py - dependency-free MCP stdio handshake verifier.

Speaks raw JSON-RPC 2.0 over the server's stdin/stdout so it works even when no
`mcp` Python package is installed. Reports what actually happened: whether
`initialize` completed, the negotiated protocol version, server identity, and
the tool catalogue with schemas.

Usage:
    python mcp_probe.py --cmd npx --arg -y --arg @playwright/mcp --timeout 60
    python mcp_probe.py --cmd python --arg path/to/server.py --json report.json

Exit codes: 0 = handshake + tools/list both succeeded, 3 = handshake failed,
            4 = handshake ok but tools/list failed.
"""
from __future__ import annotations

import argparse
import json
import os
import queue
import subprocess
import sys
import threading
import time
import uuid

PROTOCOL_VERSION = "2025-06-18"
CLIENT_INFO = {"name": "ai-studio-probe", "version": "1.0.0"}


class StdioClient:
    def __init__(self, cmd, args, env=None, cwd=None):
        full_env = os.environ.copy()
        full_env.setdefault("PYTHONIOENCODING", "utf-8")
        if env:
            full_env.update(env)
        self.proc = subprocess.Popen(
            [cmd, *args],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            env=full_env, cwd=cwd, bufsize=0,
        )
        self.q = queue.Queue()
        self.stderr_lines = []
        threading.Thread(target=self._read_stdout, daemon=True).start()
        threading.Thread(target=self._read_stderr, daemon=True).start()

    def _read_stdout(self):
        for raw in iter(self.proc.stdout.readline, b""):
            line = raw.decode("utf-8", "replace").strip()
            if not line:
                continue
            try:
                self.q.put(json.loads(line))
            except json.JSONDecodeError:
                self.q.put({"__nonjson__": line})

    def _read_stderr(self):
        for raw in iter(self.proc.stderr.readline, b""):
            self.stderr_lines.append(raw.decode("utf-8", "replace").rstrip())

    def send(self, payload: dict):
        data = (json.dumps(payload) + "\n").encode("utf-8")
        self.proc.stdin.write(data)
        self.proc.stdin.flush()

    def wait_for(self, req_id, timeout):
        deadline = time.time() + timeout
        while time.time() < deadline:
            try:
                msg = self.q.get(timeout=max(0.05, deadline - time.time()))
            except queue.Empty:
                break
            if msg.get("id") == req_id:
                return msg
            if "__nonjson__" in msg:
                self.stderr_lines.append("[stdout] " + msg["__nonjson__"])
        return None

    def close(self):
        try:
            self.proc.stdin.close()
        except Exception:
            pass
        try:
            self.proc.terminate()
            self.proc.wait(timeout=5)
        except Exception:
            try:
                self.proc.kill()
            except Exception:
                pass


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--cmd", required=True)
    ap.add_argument("--arg", action="append", default=[])
    ap.add_argument("--cwd", default=None)
    ap.add_argument("--env", action="append", default=[], help="KEY=VALUE")
    ap.add_argument("--timeout", type=float, default=60.0)
    ap.add_argument("--json", dest="json_out", default=None)
    ap.add_argument("--label", default=None)
    args = ap.parse_args()

    env = {}
    for kv in args.env:
        if "=" in kv:
            k, v = kv.split("=", 1)
            env[k] = v

    label = args.label or f"{args.cmd} {' '.join(args.arg)}"
    report = {
        "label": label,
        "command": [args.cmd, *args.arg],
        "started_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "handshake_ok": False,
        "protocol_version": None,
        "server": None,
        "tools_ok": False,
        "tool_count": 0,
        "tools": [],
        "error": None,
        "stderr_tail": [],
    }

    client = StdioClient(args.cmd, args.arg, env=env, cwd=args.cwd)
    try:
        init_id = str(uuid.uuid4())
        client.send({
            "jsonrpc": "2.0", "id": init_id, "method": "initialize",
            "params": {
                "protocolVersion": PROTOCOL_VERSION,
                "capabilities": {"roots": {"listChanged": True}, "sampling": {}},
                "clientInfo": CLIENT_INFO,
            },
        })
        resp = client.wait_for(init_id, min(args.timeout, 90))
        if not resp:
            report["error"] = "no response to initialize"
        elif "error" in resp:
            report["error"] = f"initialize error: {resp['error']}"
        else:
            result = resp.get("result", {})
            report["handshake_ok"] = True
            report["protocol_version"] = result.get("protocolVersion")
            report["server"] = result.get("serverInfo")
            report["instructions"] = (result.get("instructions") or "")[:400]

            client.send({"jsonrpc": "2.0", "method": "notifications/initialized", "params": {}})

            list_id = str(uuid.uuid4())
            client.send({"jsonrpc": "2.0", "id": list_id, "method": "tools/list", "params": {}})
            tresp = client.wait_for(list_id, min(args.timeout, 90))
            if not tresp:
                report["error"] = "no response to tools/list"
            elif "error" in tresp:
                report["error"] = f"tools/list error: {tresp['error']}"
            else:
                tools = tresp.get("result", {}).get("tools", [])
                report["tools_ok"] = True
                report["tool_count"] = len(tools)
                report["tools"] = [
                    {"name": t.get("name"), "description": (t.get("description") or "")[:140],
                     "has_input_schema": bool(t.get("inputSchema"))}
                    for t in tools
                ]
    finally:
        report["stderr_tail"] = client.stderr_lines[-12:]
        client.close()

    out = json.dumps(report, ensure_ascii=False, indent=2)
    print(out)
    if args.json_out:
        with open(args.json_out, "w", encoding="utf-8") as fh:
            fh.write(out)

    if not report["handshake_ok"]:
        return 3
    if not report["tools_ok"]:
        return 4
    return 0


if __name__ == "__main__":
    sys.exit(main())
