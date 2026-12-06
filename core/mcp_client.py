"""Spawn the local MCP server and perform one real handshake."""

from __future__ import annotations

import json
import subprocess
import sys
from typing import Any

from .paths import MCP_SERVERS, PYTHON312


class HandshakeError(RuntimeError):
    pass


def handshake() -> dict[str, Any]:
    python = PYTHON312 if PYTHON312.exists() else sys.executable
    server = MCP_SERVERS / "studio_mcp.py"
    process = subprocess.Popen(
        [str(python), str(server)],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
    )
    assert process.stdin and process.stdout

    def request(message: dict[str, Any], expect_response: bool = True) -> dict[str, Any] | None:
        process.stdin.write(json.dumps(message, ensure_ascii=False) + "\n")
        process.stdin.flush()
        if not expect_response:
            return None
        line = process.stdout.readline()
        if not line:
            error = process.stderr.read() if process.stderr else ""
            raise HandshakeError(f"server closed stdout: {error[:500]}")
        return json.loads(line)

    try:
        initialized = request(
            {
                "jsonrpc": "2.0",
                "id": 1,
                "method": "initialize",
                "params": {
                    "protocolVersion": "2024-11-05",
                    "capabilities": {},
                    "clientInfo": {"name": "ai-studio-diagnose", "version": "0.1.0"},
                },
            }
        )
        request({"jsonrpc": "2.0", "method": "notifications/initialized"}, expect_response=False)
        listed = request({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}})
        called = request(
            {
                "jsonrpc": "2.0",
                "id": 3,
                "method": "tools/call",
                "params": {"name": "studio_gpu_status", "arguments": {}},
            }
        )
        names = [item["name"] for item in listed["result"]["tools"]]
        ok = (
            initialized.get("result", {}).get("serverInfo", {}).get("name") == "ai-studio"
            and "studio_gpu_status" in names
            and "structuredContent" in called.get("result", {})
        )
        return {
            "ok": ok,
            "server": initialized.get("result", {}).get("serverInfo"),
            "tools": names,
            "gpu_call_ok": called.get("result", {}).get("structuredContent", {}).get("gpu", {}).get("available"),
        }
    finally:
        process.kill()
        process.wait(timeout=5)
