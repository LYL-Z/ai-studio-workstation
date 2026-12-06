# Grok Build 适配配置

> 2026-12-06 合并版：保留并行工作流的官方文档依据，并补入本次**实测**结果。
> 未验证处标【未验证】。

## 身份

| 项 | 值 |
| --- | --- |
| 版本 | 3.33.23（注册表 `Grok Build (User)`），安装于 `D:\cursor` |
| 发行商 | Anysphere —— **Cursor 内核**，因此读 Cursor 的配置路径 |
| 附随 | `Grok Bot 1.2.3`（SpaceXAI） |
| CLI | `~/.grok/bin/agent.exe` 存在；`grok` 未进 PATH（`command -v grok` 无结果） |

## 官方支持依据

- `obra/superpowers` README 有 "Grok Build CLI" 安装条目（抓取件 `research/raw/superpowers-README.md`）
- `microsoft/playwright-mcp` README 给出 Grok 的 MCP 配置格式（TOML）

## 已实测：技能

- 目录 `C:\Users\Lenovo\.grok\skills`
- **100 个条目，99 个是 Junction** → `C:\Users\Lenovo\.agents\skills`
- 覆盖影视 50 / 研发 15 / 文档 12
- 安装方式（CLI 合法 agent 名为 `grok`）：

```powershell
npx skills add vidmoat/skills -g -a grok -s trailer-editor -y
pwsh D:\AI-Studio\scripts\link-store-skills.ps1 -Profile video -Agent grok
```

## 已实测：MCP

配置：`C:\Users\Lenovo\.cursor\mcp.json`（写入前备份至 `registry\backups\`）

| server | 工具数 | 握手 |
| --- | --- | --- |
| playwright | 25 | ✅ |
| ai-studio-fs | 16 | ✅ |
| comfyui | 41 | ✅ |

原有 math-modeling / axiom-math / matlab / engineering-desktop / armorbreak **未改动**。

`playwright-mcp` 也支持 TOML 写法，若后续改用 `~/.grok/config.toml`：

```toml
[mcp_servers.playwright]
command = "C:/Program Files/nodejs/node.exe"
args = ["D:/AI-Studio/mcp/node_modules/@playwright/mcp/cli.js"]
```

绝对路径 + `node` 是为了避开 GUI 启动不继承 PATH 的老问题。

## 启用步骤

1. 重启 Grok Build（MCP 列表启动时读取）
2. 面板确认三个 server 出现
3. 首个动作：用 `playwright` 打开 `http://127.0.0.1:8188` 截图，验证浏览器链路

## 限制

- `grok` CLI 不在 PATH，脚本用 `C:\Users\Lenovo\.grok\bin\agent.exe`
- superpowers 对 "Grok Build CLI" 的支持**未验证**（本机无该 CLI）
- 100 个技能条目偏多，若上下文吃紧用 profile 收缩，不要全删

## 费用

全部本地 stdio，无 Key、无订阅。
