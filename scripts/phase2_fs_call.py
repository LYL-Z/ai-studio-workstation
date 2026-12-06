import json
import subprocess
import sys

node = r"C:\Program Files\nodejs\node.exe"
server = r"D:\AI-Studio\mcp\node_modules\@modelcontextprotocol\server-filesystem\dist\index.js"
messages = [
    {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {
        "protocolVersion": "2025-06-18", "capabilities": {},
        "clientInfo": {"name": "phase2", "version": "1"}}},
    {"jsonrpc": "2.0", "method": "notifications/initialized"},
    {"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {
        "name": "list_allowed_directories", "arguments": {}}},
]
proc = subprocess.Popen(
    [node, server, r"D:\AI-Studio", r"D:\Jensenhuang"],
    stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
)
out, err = proc.communicate("\n".join(json.dumps(m) for m in messages) + "\n", timeout=30)
lines = [json.loads(line) for line in out.splitlines() if line.strip()]
report = {"exit": proc.returncode, "messages": lines, "stderr": err[-500:]}
path = r"D:\AI-Studio\logs\phase2-fs-call.json"
with open(path, "w", encoding="utf-8") as handle:
    json.dump(report, handle, ensure_ascii=False, indent=2)
print(path)
called = next(item for item in lines if item.get("id") == 2)
print(json.dumps(called.get("result", called.get("error")), ensure_ascii=False)[:500])
sys.exit(0 if "result" in called else 1)
