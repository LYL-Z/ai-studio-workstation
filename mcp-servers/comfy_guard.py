"""Stdio proxy in front of comfy-mcp.

Partner, billing-login, and model-download tools are rejected here, before
the request reaches comfy-mcp. A prompt reminder is not the control.
"""

from __future__ import annotations

import json
import subprocess
import sys
import threading

CHILD = r"D:\AI-Studio\tools\py-mcp\Scripts\comfy-mcp.exe"
DENIED = {
    "auth_login",
    "download",
    "download_model",
    "emit_partner_workflow",
    "list_partner_models",
    "partner_generate",
    "partner_model_schema",
}


def deny(message: dict) -> dict:
    name = ((message.get("params") or {}).get("name")) or ""
    return {
        "jsonrpc": "2.0",
        "id": message.get("id"),
        "error": {
            "code": -32010,
            "message": f"AI-Studio refused {name}: paid, partner, or weight-download tool",
        },
    }


def main() -> int:
    child = subprocess.Popen(
        [CHILD],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
    )

    def pump_stderr() -> None:
        assert child.stderr is not None
        for line in child.stderr:
            print(line.rstrip(), file=sys.stderr)

    threading.Thread(target=pump_stderr, daemon=True).start()
    assert child.stdin is not None and child.stdout is not None
    for line in sys.stdin:
        if not line.strip():
            continue
        try:
            message = json.loads(line)
        except json.JSONDecodeError:
            child.stdin.write(line)
            child.stdin.flush()
            continue
        name = ((message.get("params") or {}).get("name")) if isinstance(message, dict) else ""
        if message.get("method") == "tools/call" and name in DENIED:
            sys.stdout.write(json.dumps(deny(message), ensure_ascii=False) + "\n")
            sys.stdout.flush()
            continue
        child.stdin.write(json.dumps(message, ensure_ascii=False) + "\n")
        child.stdin.flush()
        if "id" in message:
            reply = child.stdout.readline()
            if not reply:
                break
            sys.stdout.write(reply if reply.endswith("\n") else reply + "\n")
            sys.stdout.flush()
    child.kill()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
