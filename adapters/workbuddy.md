# WorkBuddy 适配配置

> 2026-12-06 合并版：并行工作流探测到的产品能力 + 本次实测的接入结果。

## 身份与版本

- 产品 WorkBuddy；注册表登记 `5.12.2`，另有 `WorkBuddy AI 5.11.7` 并存；
  安装目录名报 `5.12.3`（版本号在三处不一致，以界面为准）
- 路径 `C:\Users\Lenovo\AppData\Local\Programs\WorkBuddy`
- 主机名「老黄之友」，Windows 11 Build 26300

## 已验证能力（并行工作流实测）

| 类别 | 结果 |
| --- | --- |
| 文件系统 | Read / Write / Edit / Glob / Grep / Bash / PowerShell 可用 |
| 网络 | WebFetch / WebSearch 可用 |
| 技能 | 用户级技能曾在技能页枚举为 47 项；插件缓存约 32 项 |
| 专家团 | `promo-creator-team`、`mvp-dev-expert-team`、`game-development-studio`、`software-company`、`senior-developer`、`ui-designer`、`lighthouse-ops` 已缓存；可激活性【未验证】 |
| 子代理 | `general-purpose`、`sheet-agent`、`doc-writer/formatter/converter` |
| 连接器 | 7 个：ima / 腾讯会议 / 腾讯问卷 / CloudBase 已连；腾讯文档 disabled；GitHub、企鹅教师助手 auth-required |
| 电脑操作 | `mcp__computer-use__*` 在会话内可用 |
| 自动化 | 支持一次性与周期任务 |

## 已实测：技能接入（本次）

- 目录 `C:\Users\Lenovo\.workbuddy\skills`
- **92 个条目，69 个 Junction** → `C:\Users\Lenovo\.agents\skills`（原有 23 项保持原样，未覆盖）
- 原因：WorkBuddy **不在** `skills` CLI 的合法 agent 列表内，只能走 Junction

```powershell
pwsh D:\AI-Studio\scripts\link-store-skills.ps1 -Profile video -Agent workbuddy
```

## 已实测：MCP

| 路径 | 内容 | 状态 |
| --- | --- | --- |
| `~/.workbuddy/mcp.json` | 原有 8 个（math-modeling / axiom-math / mcp-mathematics / lighthouse-ops / cloudflare / supabase / armorbreak / haloflux-status） | 未改动；会话工具清单未出现其命名空间，**不能声称握手成功** |
| `~/.mcp.json`（用户级） | 本次新增 playwright(25) / ai-studio-fs(16) / comfyui(41) | 三者均完成 `initialize`+`tools/list` 真握手 ✅ |

两个路径的**加载优先级未验证**。若 WorkBuddy 只读 `.workbuddy\mcp.json`，
把 `mcp\configs\` 里的片段合并进去即可（脚本 `install-mcp-configs.ps1` 已支持备份+幂等）。

## 已发现缺口

1. `high-quality-video-generation` 引用 `skill-auto-router`、`ppt-narrated-video`、`deai-promax`、
   `infimind-video-generation`，实测均未安装，仅 `scripts/qc_check.py` 存在 → 该技能链路跑不通
2. `~/.workbuddy/mcp.json` 的 `supabase` 条目带 project_ref；本工作站不复制、不回显任何凭证
3. C 盘仅剩约 10.7 GB，缓存必须指向 D:

## 边界

- 不自动 push 远端 Git；不改 `D:\The Memory` 等重要项目
- 不消耗 infimind / Comfy credits
- `~/.workbuddy/skills` 本次**已写入 Junction**（只增不改，无删除）；如需回退，
  `registry\backups\` 旁可对照，逐条删除 Junction 即可
