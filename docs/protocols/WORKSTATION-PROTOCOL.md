# 工作站协议 v1.0

本文件是四套 Agent 在同一台机器上协作的**唯一约定**。任何 Agent 在动手前应先读本节。

## 1. 身份与边界

| Agent | 技能目录 | MCP 接入 | 备注 |
| --- | --- | --- | --- |
| Grok Build | `~/.grok/skills` | `~/.cursor/mcp.json` | Cursor 内核（Anysphere 发行） |
| WorkBuddy | `~/.workbuddy/skills` | `~/.mcp.json` | 腾讯发行，兼容用户级 MCP 列表 |
| 豆包（个人端） | `~/.doubao/skills` | 无自注册入口 | 用 `bin\` CLI 包装等价能力 |
| 豆包工作 | 会话内建 `.skills` + `~/.doubao/skills` | 平台预置 connector | 即梦 / 剪映 / 飞书 connector |
| Claude Code（参考实现） | `~/.claude/skills` | `~/.claude.json`（`claude mcp add`） | 用于交叉验证 |
| Codex CLI | `~/.codex/skills` | `~/.codex/config.toml` | 已有 blender / matlab / wolfram |

**技能以 `C:\Users\Lenovo\.agents\skills` 为唯一规范库。** 各 Agent 目录里的条目是 Junction，
不是副本。新增技能走 `scripts\link-store-skills.ps1`，不要手工复制。

## 2. 资源锁（租约模型）

锁文件：`locks\<resource>.lock`，内容为 JSON。获取用 `File.Open(CreateNew)` 原子创建，
两个 Agent 不可能同时成功。

**关键设计：锁不因持有进程退出而释放。** 一个 Agent 会话会派生许多短命进程；
若用"进程已死"判定过期，第二个 Agent 会抢走仍在使用的资源——这正是要避免的竞态。
因此：

- 锁的生命周期 = TTL 租约
- 长任务：`-TtlMinutes` 给足预期时长，或定期 `-Action renew`
- 只有 TTL 到期、文件损坏，或显式 `-Action force-release` 才会被回收
- 释放必须是持有者主动 `-Action release`

保留资源名：`gpu`、`comfy`、`render`、`model-download`、`ffmpeg`（批量转码时）。

```powershell
pwsh scripts\studio-lock.ps1 -Resource gpu -Agent doubao -Action acquire -TtlMinutes 240 -Purpose "Wan 出片"
pwsh scripts\studio-lock.ps1 -Resource gpu -Agent doubao -Action renew  -TtlMinutes 120
pwsh scripts\studio-lock.ps1 -Resource gpu -Agent doubao -Action release
pwsh scripts\studio-lock.ps1 -Resource gpu -Action list
```

退出码：`0` 拿到 / 成功，`2` 被他人占用（不要重试轰炸，先看 `list`）。

## 3. 任务交接

任务卡是 JSON，状态迁移靠**原子 rename** 实现，抢占天然互斥。

```
handoff\inbox\<id>.json     待领
handoff\claimed\<id>.json   已被某人领走
handoff\done\<id>.json      完成或失败（state=done|failed）
```

卡字段：`id / title / from / to / priority / acceptance / inputs / outputs_dir /
claimed_by / result / reason`。

```powershell
pwsh scripts\studio-task.ps1 -Action submit -Title "镜头02 出片" -Agent doubao -To comfy `
     -Acceptance "1080p24, 质检通过" -Priority high
pwsh scripts\studio-task.ps1 -Action claim -Agent comfy
pwsh scripts\studio-task.ps1 -Action complete -Id task-... -Agent comfy -Result "路径"
```

规则：
- `to: any` 表示任何人可领；`to: <agent>` 只有该 Agent 能领
- 领取后必须在 `acceptance` 上交付；做不到就 `-Action fail -Reason "..."`
- 禁止把别人的 `claimed` 卡改回 `inbox`

## 4. 输出隔离

- 每个 Agent 只写 `outputs\<自身>\<project>\`
- 合并成片时，谁负责终版谁在自己目录里产出，其他人的素材只读
- 不移动、不重命名、不删除他人文件；需要"整理"时另开任务卡

## 5. 技能接入流程

```
发现 → 读官方 README/LICENSE/依赖 → 评估许可证与运行成本 → 装进规范库 → 挂 profile → 记录
```

1. 优先 `npx skills add <repo> -g -a grok -a claude-code -a codex`（官方 CLI，自带 skills.sh 安全审计）
2. CLI 不认识的 Agent（WorkBuddy / 豆包）用 `link-store-skills.ps1` 建 Junction
3. 只存在于某个 Agent 目录里的技能，用 `adopt-skill.ps1` 收编进规范库再分发
4. 每次安装把原始 JSON 回执留在 `logs\install-*.json`

禁止：不经审计 `--bypass-audit` 批量装；把来源不明的可执行文件放进技能目录。

## 6. MCP 接入

统一入口 `scripts\install-mcp-configs.ps1`：先备份到 `registry\backups\`，只添加缺失项，
绝不覆盖既有 server。

验证不是"看配置文件存在"，而是真握手：

```powershell
py -3.12 scripts\mcp_probe.py --cmd <exe> --arg <a> --json logs\probe.json
```

`mcp_probe.py` 走原始 JSON-RPC（initialize → notifications/initialized → tools/list），
不依赖 `mcp` Python 包，因此能在任何环境复现。

## 7. GPU 使用

- ComfyUI 常驻 `127.0.0.1:8188`，用前查 `/queue` 是否空闲
- 出片前拿 `gpu` 锁；批量任务结束释放
- 系统 Python 3.12 的 torch 2.6.0+cu124 **不支持 sm_120**（Blackwell）。
  任何 GPU 计算必须用 `D:\ComfyUI\ComfyUI\.venv`（torch 2.12.1+cu130）或
  `mcp\servers\comfy\.venv`，否则会报 CUDA capability 不兼容。

## 8. 日志

`logs\studio-YYYYMMDD.jsonl`，一行一条：`ts / agent / action / target / level / detail / pid`。
写入用 `Write-StudioLog`。安装与握手回执单独存 `logs\install-*`、`logs\mcp-probe-*`，作为证据链。
