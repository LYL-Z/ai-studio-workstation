# MCP 配置片段（已验证路径）

这些文件是**片段**，不会自动写入任何 Agent 的配置。合并前先备份原文件；不要覆盖已有同名服务。

## 已验证的 stdio 端点

| 服务 | 命令 | 工具数 | 验证方式 |
|---|---|---:|---|
| filesystem | `node D:/AI-Studio/mcp/node_modules/@modelcontextprotocol/server-filesystem/dist/index.js D:/AI-Studio D:/Jensenhuang` | 14 | `list_allowed_directories` 真实调用 |
| playwright | `node D:/AI-Studio/tools/playwright-mcp-local/node_modules/@playwright/mcp/cli.js --headless --browser chrome` | 25 | 打开 example.com + snapshot |
| comfy | `D:/AI-Studio/tools/py-mcp/Scripts/comfy-mcp.exe`，`COMFY_BIN=D:/AI-Studio/tools/py-mcp/Scripts/comfy.exe` | 41 | `server_info` + `system_stats` |

`comfy` 的关键：`comfy-mcp` 只是 `comfy-cli` 的封装。没有 `comfy-cli`，或 `comfy` 不在 PATH，工具调用会报 `UnexpectedToolError`。本机已在 `tools/py-mcp` 与 `tools/venv` 两处安装 `comfy-cli 1.29.0`，并用 `COMFY_BIN` 显式指定。

## 各宿主

- Codex：`codex.toml.snippet` 追加到 `~/.codex/config.toml`；Codex 已有 `playwright`、`ai-studio-fs`、`comfyui` 条目，先检查再合并。
- WorkBuddy：`workbuddy.additions.json` 合并到 `~/.workbuddy/mcp.json` 的 `mcpServers`；WorkBuddy 现有条目没有 `type` 字段，保持同样格式。
- Grok：`grok.toml.snippet` 追加到 `~/.grok/config.toml`；Grok 当前没有 `[mcp_servers]`，是否支持需重启后验证。
- 豆包/豆包工作：沙箱未暴露通用 stdio MCP；若支持，使用 `filesystem.json` / `playwright.json` 的 `mcpServers` 结构。不要声称已连接。

## 合并前的安全检查

1. 备份：`Copy-Item ~/.workbuddy/mcp.json ~/.workbuddy/mcp.json.bak-$(Get-Date -Format yyyyMMddHHmm)`。
2. 只添加新键，不改旧键；JSON 用 `ConvertFrom-Json` / `ConvertTo-Json -Depth 10` 校验。
3. 合并后重启客户端，再跑一次 `tools/list`；没有真实调用证据前，状态写“配置已写入，待验证”。

## 复验命令

```powershell
# 握手 + tools/list
node D:\AI-Studio\mcp\handshake.mjs comfy D:\AI-Studio\tools\py-mcp\Scripts\comfy-mcp.exe

# 真实调用
$env:COMFY_BIN='D:\AI-Studio\tools\py-mcp\Scripts\comfy.exe'
node D:\AI-Studio\mcp\mcp-call.mjs comfy D:\AI-Studio\tools\py-mcp\Scripts\comfy-mcp.exe '[{"tool":"system_stats","args":{}}]'
```
