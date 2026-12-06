# 豆包个人端适配配置

> 2026-12-06 合并版：进程级观测 + 本次实测的技能接入。凡未在界面侧验证的能力一律标【未验证】。

## 本机观测

- 两个运行中的子进程来自 `C:\Users\Lenovo\AppData\Local\Doubao\User Data\sandbox_runtime\`：
  - `npx --package=@capcut/jianying-mcp@0.8.96 jianying-mcp`
  - `.../jianying-mcp/runtime/server.mjs --standalone`
- 说明其沙箱具备 npx/Node 运行能力，且**剪映 MCP 正在运行**。
  这是进程观测，不等于界面侧可直接调用。

## 已实测：技能接入（本次）

- 目录 `C:\Users\Lenovo\.doubao\skills`
- **94 个条目，69 个 Junction** → `C:\Users\Lenovo\.agents\skills`
- 原有 25 项（`browser-task`、`lark-*` 系列、`doubao-creative-design`、`skill-creator-for-task`）保持原样
- 豆包同样不在 `skills` CLI 合法 agent 列表内，只能走 Junction：

```powershell
pwsh D:\AI-Studio\scripts\link-store-skills.ps1 -Profile video -Agent doubao
```

## 原生能力清单

| 能力 | 状态 |
| --- | --- |
| 即梦 / 即梦短剧 | 【未验证】需账号与额度 |
| 剪映 / 剪映 MCP | **进程已观测**；界面侧可调用性【未验证】 |
| 创意视频 / 创意设计 | 【未验证】 |
| 操作电脑 | 【未验证】 |
| 任意 stdio MCP 自注册 | 本会话**未见入口**【未验证】 |

## 等价能力方案（不伪造连接）

1. 沙箱允许 npx 时：`@playwright/mcp`（浏览器）、`server-filesystem D:/AI-Studio`（受限文件）
2. 只允许受限接口时：走**中间产物交接** —— 由具备完整工具链的 Agent 产出
   分镜 JSON / ASS 字幕 / WAV 音频 / PNG 序列，豆包侧只做导入与编辑
3. 直接调用本地渲染：用 `D:\AI-Studio\software\bin\` 的包装脚本（见下）

```powershell
D:\AI-Studio\software\bin\studio-doctor.cmd          # 工作站体检
D:\AI-Studio\software\bin\film-qc.cmd                # 成片质检
D:\AI-Studio\software\bin\comfy-gen.cmd --prompt "..." --width 832 --height 480 --length 49 --out D:\AI-Studio\outputs\doubao\film\shots
```

这三条都是真 CLI，走本地 GPU / FFmpeg，零付费。这是"无法挂 MCP 时的等价能力"，
不是模拟连接。

## 边界

- 不反向控制豆包账号、不读取沙箱 token
- 即梦 / 剪映云端额度属收费或订阅资源，本工作站不调用、不测试、不消耗
