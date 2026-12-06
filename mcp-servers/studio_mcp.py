"""Stdio MCP server for the shared workstation.

The process speaks newline-delimited JSON-RPC on stdin/stdout and never
opens a socket. Logs go to stderr.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

CORE = Path(__file__).resolve().parents[1]
if str(CORE) not in sys.path:
    sys.path.insert(0, str(CORE))

from core.gpu_queue import status as gpu_status  # noqa: E402
from core.tasks import claim, complete, create, get  # noqa: E402


PROTOCOL = "2024-11-05"
TOOLS = [
    {
        "name": "studio_gpu_status",
        "description": "Read the current NVIDIA measurement and the studio GPU lease. Does not start a model.",
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
    },
    {
        "name": "studio_create_task",
        "description": "Create a shared task record if it does not already exist.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "task_id": {"type": "string"},
                "title": {"type": "string"},
                "details": {"type": "string"},
            },
            "required": ["task_id", "title"],
            "additionalProperties": False,
        },
    },
    {
        "name": "studio_claim_task",
        "description": "Claim an open task with an exclusive file lock.",
        "inputSchema": {
            "type": "object",
            "properties": {"task_id": {"type": "string"}},
            "required": ["task_id"],
            "additionalProperties": False,
        },
    },
    {
        "name": "studio_complete_task",
        "description": "Mark a task done and release its lock. Result must be a JSON object.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "task_id": {"type": "string"},
                "result": {"type": "object"},
            },
            "required": ["task_id", "result"],
            "additionalProperties": False,
        },
    },
    {
        "name": "studio_get_task",
        "description": "Read one shared task record.",
        "inputSchema": {
            "type": "object",
            "properties": {"task_id": {"type": "string"}},
            "required": ["task_id"],
            "additionalProperties": False,
        },
    },
]


def send(payload: dict) -> None:
    sys.stdout.write(json.dumps(payload, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def tool_result(payload: dict) -> dict:
    return {
        "content": [{"type": "text", "text": json.dumps(payload, ensure_ascii=False)}],
        "structuredContent": payload,
        "isError": False,
    }


def call_tool(name: str, arguments: dict) -> dict:
    if name == "studio_gpu_status":
        return tool_result(gpu_status())
    if name == "studio_create_task":
        return tool_result(create(arguments["task_id"], arguments["title"], arguments.get("details", "")))
    if name == "studio_claim_task":
        return tool_result(claim(arguments["task_id"]))
    if name == "studio_complete_task":
        return tool_result(complete(arguments["task_id"], arguments["result"]))
    if name == "studio_get_task":
        return tool_result(get(arguments["task_id"]))
    raise KeyError(name)


def handle(message: dict) -> None:
    method = message.get("method")
    request_id = message.get("id")
    if method == "initialize":
        params = message.get("params") or {}
        version = params.get("protocolVersion") or PROTOCOL
        send(
            {
                "jsonrpc": "2.0",
                "id": request_id,
                "result": {
                    "protocolVersion": version,
                    "capabilities": {"tools": {"listChanged": False}},
                    "serverInfo": {"name": "ai-studio", "version": "0.1.0"},
                },
            }
        )
        return
    if method == "notifications/initialized":
        return
    if method == "tools/list":
        send({"jsonrpc": "2.0", "id": request_id, "result": {"tools": TOOLS}})
        return
    if method == "tools/call":
        params = message.get("params") or {}
        try:
            result = call_tool(params.get("name", ""), params.get("arguments") or {})
            send({"jsonrpc": "2.0", "id": request_id, "result": result})
        except Exception as exc:  # noqa: BLE001
            send(
                {
                    "jsonrpc": "2.0",
                    "id": request_id,
                    "error": {"code": -32000, "message": f"{type(exc).__name__}: {exc}"},
                }
            )
        return
    if request_id is not None:
        send(
            {
                "jsonrpc": "2.0",
                "id": request_id,
                "error": {"code": -32601, "message": f"method not found: {method}"},
            }
        )


def main() -> int:
    for line in sys.stdin:
        if not line.strip():
            continue
        try:
            message = json.loads(line)
        except json.JSONDecodeError as exc:
            print(f"invalid json: {exc}", file=sys.stderr)
            continue
        handle(message)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
