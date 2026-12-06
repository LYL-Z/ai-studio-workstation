# MCP 配置片段（仅片段，不自动写入任何 Agent 的 mcp.json）

> 所有配置均为本地 stdio 或明确标注的远程服务。写入前须由对应 Agent 的所有者确认；本工作站不声称"已连接"。

## WorkBuddy（`~/.workbuddy/mcp.json` 的 `mcpServers` 节点）

```json
{
  "playwright-local": {
    "command": "C:/Users/Lenovo/.workbuddy/binaries/node/versions/22.23.4-6/node.exe",
    "args": ["D:/AI-Studio/tools/playwright-mcp-local/node_modules/@playwright/mcp/cli.js", "--browser", "chrome"],
    "env": {}
  },
  "comfy-local": {
    "command": "D:/AI-Studio/tools/py-mcp/Scripts/comfy-mcp.exe",
    "args": [],
    "env": {
      "COMFY_MCP_ASSUME_CONSENT": "",
      "DISABLE_TELEMETRY": "true"
    }
  },
  "filesystem-aistudio": {
    "command": "npx",
    "args": ["-y", "@modelcontextprotocol/server-filesystem", "D:/AI-Studio"]
  }
}
```

注意：

1. `comfy-local` 的必填引擎 `comfy-cli >= 1.14.0` 尚未安装。握手成功但工具调用会失败；安装前不要加入生产配置。
2. 不要设置 `COMFY_MCP_ASSUME_CONSENT=all`，它会预授权安装/更新等非扣费动作；扣费动作**不在**预授权范围内，但仍不建议打开。
3. `filesystem-aistudio` 的写入范围应限制在 `D:/AI-Studio`，不得指向 `D:/The Memory`。

## Grok Build（`~/.grok/config.toml` 或 CLI 对应位置）

```toml
[mcp_servers.playwright]
command = "C:/Users/Lenovo/.workbuddy/binaries/node/versions/22.23.4-6/node.exe"
args = ["D:/AI-Studio/tools/playwright-mcp-local/node_modules/@playwright/mcp/cli.js", "--browser", "chrome"]

[mcp_servers.filesystem]
command = "npx"
args = ["-y", "@modelcontextprotocol/server-filesystem", "D:/AI-Studio"]
```

## 豆包 / 豆包工作（若其沙箱支持 stdio MCP）

```json
{
  "mcpServers": {
    "playwright-local": {
      "command": "node",
      "args": ["D:/AI-Studio/tools/playwright-mcp-local/node_modules/@playwright/mcp/cli.js"]
    }
  }
}
```

若沙箱不支持 MCP，仅使用其已观测到的 npx 能力（如剪映 MCP），并通过 `test-video/` 的文件交接实现等价能力。

## 握手验证命令

```bash
python D:/AI-Studio/scripts/mcp_handshake.py --name <name> --out D:/AI-Studio/reports/mcp-<name>.json -- <command> [args...]
```

真实结果见 `reports/mcp-playwright.json`、`reports/mcp-comfy.json`。
