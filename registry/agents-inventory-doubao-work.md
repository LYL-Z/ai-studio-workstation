# 四套 Agent 环境盘点（doubao-work 实测）

时间：2026-12-06 15:10 CST
原则：只写本机可执行文件、配置文件和目录计数；**不读取账号凭证，不声称登录状态，不把“已安装”写成“已连接”**。

## 总表

| Agent | 版本 | 安装/配置位置 | 用户级技能数 | MCP 现状 | 本轮可核验结论 |
|---|---|---:|---:|---|---|
| 豆包工作 | 2.39.21 | 平台客户端；沙箱 `DoubaoWork\User Data\sandbox_runtime` | — | 原生插件/连接器；未暴露通用 stdio MCP | 原生能力最完整；MCP 走文件/CLI 桥接 |
| 豆包个人端 | 2.37.18 | `C:\Users\Lenovo\Doubao`；`~\.doubao\skills` | 94 | 与工作端各自独立沙箱 | 已安装；未在本会话直接驱动 |
| WorkBuddy | 5.12.2 / WorkBuddy AI 5.11.7 | `~\.workbuddy` | 92 | 11 个（8 原有 + 3 新增） | 3 个视频 MCP 已增量合并，待重启验证 |
| Grok Build | 3.33.23 / Grok Bot 1.2.3 | `~\.grok` | 100 | `config.toml` 无 `[mcp_servers]` | 技能已补齐；MCP 待写入并重启验证 |
| Codex CLI | 0.154.0 | `~\.codex` | 115 | 约 19 个服务（含 `.env` 段共 27 个 section） | 当前最完整 MCP 宿主 |
| Claude Code | 2.1.299 | `~\.claude` | 101 | 未逐项核验 | 技能已补齐 |
| Cursor | 3.33.23 | `~\.cursor` | 0（用户级） | 未逐项核验 | 用户级技能为空；项目级未知 |
| 通用技能库 | — | `~\.agents\skills` | 173 | — | 共享技能的源头 |

## 豆包工作

- 客户端版本 2.39.21；个人端 2.37.18。
- 已观测到剪映 MCP 子进程：`npx --package=@capcut/jianying-mcp@0.8.96 jianying-mcp`，与个人端各自独立沙箱缓存。
- 当前会话可直接使用的原生能力类别：
  - 图像/视频：即梦、即梦短剧、创意视频、创意设计、LibTV。
  - 剪辑：剪映。
  - 办公：文档、表格、PPT、PDF、Word、HTML。
  - 自动化：浏览器自动化、桌面操作、本地文件读写、PowerShell。
  - 连接器：地图、Gmail、GitHub、Wolfram。
- 扩展机制：Agent Skills + 原生插件/连接器；通用 stdio MCP 未见公开协议。若需 MCP，优先通过本地 CLI/文件交接实现等价能力，不伪造连接。
- 账号权限/团队空间/模型清单：平台托管，本机不可枚举；未读取账号信息。

## WorkBuddy

- 版本 5.12.2；WorkBuddy AI 5.11.7。
- 配置：`~\.workbuddy\mcp.json`、`settings.json`、`models.json`、`skills\`、`connectors\`、`plugins\`。
- MCP 11 个：原有 `math-modeling`、`axiom-math`、`mcp-mathematics`、`lighthouse-ops`、`cloudflare`、`supabase`、`armorbreak`、`haloflux-status`；本轮增量加入 `ai-studio-filesystem`、`ai-studio-playwright`、`ai-studio-comfy`。原文件已备份为 `mcp.json.bak-20261205231418`。
- 技能 92 个；视频 profile 的 50 个技能已通过 junction 链接。
- `models.json` 为空，模型由客户端/账号侧决定；未读取凭证。
- 新增 3 个 MCP 的命令已用 WorkBuddy 自带 Node 22.23.4 做过握手；WorkBuddy 客户端是否加载命名空间，需重启后验证。

## Grok Build

- 版本 3.33.23；Grok Bot 1.2.3。
- 配置：`~\.grok\config.toml`、`skills\`、`marketplace\`、`plugins\`。
- 技能 100 个；视频 profile 已链接。
- `config.toml` 只有 `[cli]`、`[ui]`、`[marketplace]`，未发现 `[mcp_servers]`。
- CLI 可执行文件未在 PATH；`~\.grok\bin` 仅见 `grok.exe.old`。桌面端可用，但 CLI 侧未验证。
- 缺口：MCP 未接入；模板见 `mcp\configs\grok.toml.snippet`，需重启验证。

## Codex CLI

- 版本 0.154.0。
- 配置：`~\.codex\config.toml`；`model = "gpt-6.2-sol"`，`approval_policy = "never"`，`sandbox_mode = "danger-full-access"`。
- 技能 115 个；已含 HyperFrames、Remotion、storyboard、video-use、audio、caption 等完整视频链。
- MCP 服务（去重后的关键项）：`playwright`、`ai-studio-fs`、`comfyui`、`blender-mcp`、`wolfram-cloud`、`matlab`、`math-modeling`、`mcp-mathematics`、`open-design`、`cloudflare`、`supabase`、`node_repl`、`MCP_DOCKER`、`fetch`、`engineering-desktop`、`armorbreak`、`haloflux-status` 等。
- 结论：Codex 是当前最适合做“重活/长任务”的宿主；本轮的真实 ComfyUI 生成与 MCP 证据由 doubao-work 分支补入。

## Claude Code / Cursor

- Claude Code 2.1.299；技能 101 个；MCP 未逐项核验。
- Cursor 3.33.23；用户级技能目录 `~\.cursor\skills` 为 0；项目级技能未核验。
- 若要让 Cursor 获得视频技能，可在 `link-store-skills.ps1` 的 `agentDirs` 中加入 cursor 目标，或手工 junction；本轮未改。

## 共享技能层

- 源头：`C:\Users\Lenovo\.agents\skills`（173 个）。
- 视频 profile：`registry\skill-profiles.json` 中 50 个名称；`scripts\link-store-skills.ps1` 已实测 `linked=0, already=50, source-missing=0`（四个 Agent 均已有）。
- 覆盖：HyperFrames、Remotion、storyboard、trailer-editor、pacing、titles、colour-grade、audio-ducking、caption-styling、video-use、general-video、character-designer、image/video generation gateways 等。
- 注意：技能“存在”不等于“运行时可用”；例如 HyperFrames 技能已装，但 CLI 渲染未验证；Remotion 技能已装，但运行时许可未确认。

## 账号与权限边界

- 未读取任何 `auth.json`、`.env`、token、cookie、API Key。
- 未判断“已登录/未登录”，只记录本机版本、配置与目录。
- WorkBuddy 的 8 个 MCP、Codex 的 19 个服务均为**配置存在**；本轮只对 filesystem、playwright、comfy 三个本地 stdio 服务做了真实握手/调用。
- 豆包工作的账号权限、团队空间、模型白名单：未验证。
