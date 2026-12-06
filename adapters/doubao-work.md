# 豆包工作适配配置

> 2026-12-06 合并版。本次在**当前会话**直接观测到可用插件与技能，据此更新原【未验证】项。

## 本机观测

- 与个人端同版本的剪映 MCP（`@capcut/jianying-mcp@0.8.96`）在
  `C:\Users\Lenovo\AppData\Local\DoubaoWork\User Data\sandbox_runtime\` 下独立运行，
  **两套沙箱缓存互不共享**
- 账号权限、团队空间、MCP 白名单：平台侧未公开，【未验证】

## 已实测：技能接入（本次）

- 目录 `C:\Users\Lenovo\.doubao\skills`（与个人端共用该用户级目录）
- **94 个条目，69 个 Junction** → `C:\Users\Lenovo\.agents\skills`
- 会话内另有平台内建技能：`html` / `ppt` / `sheet` / `word` / `pdf` /
  `lark-doc|sheet|base|im|mail|drive` / `doubao-creative-design` / `doubao-creative-video`

## 已实测：平台原生插件（当前会话可见）

| 插件 | 接入方式 | 用途 |
| --- | --- | --- |
| 即梦（`dreamina-canvas`） | connector: CLI | 文生图 / 图生图 / 文生视频 / 首尾帧 / 配音 / 音乐，含画布管理 |
| 剪映（`jianying-video-editor`） | connector: MCP（`tool_search` 发现） | 多轨剪辑、口播去水词、智能包装、按稿粗剪、导出 |
| 创意设计 / 创意视频 | 内建技能 | 海报、长图、详情页、TVC、UGC 口播 |
| 飞书（`lark`） | connector: CLI | 文档、表格、IM、日历、邮件 |
| GitHub | connector: `tool_search` | 仓库 / Issue / PR |

**这是"能加载"，不是"已消费额度"。** 即梦与剪映的云端生成需要账号额度，
本工作站未触发任何一次生成。

## 推荐接入方式

```text
共享读：D:\AI-Studio\skills\ , D:\AI-Studio\projects\ , D:\AI-Studio\docs\
独占写：D:\AI-Studio\outputs\doubao\<project>\
```

交接流程（已在本次预告片里跑通前 4 步）：

1. 分镜与字幕由本工作站产出（`build\teaser.ass` / `build\teaser.srt`）
2. 素材：本地 GPU 出片（`comfy-gen.cmd`）或导入既有素材
3. 剪辑：FFmpeg 合成（`outputs\doubao\film\build_render.py`）或交剪映插件做精修
4. 质检：`film-qc.cmd` 客观复检，结果写 `logs\` 与 `qc-report.json`

## 与个人端的差异

| 项 | 个人端 | 工作端 |
| --- | --- | --- |
| 剪映 MCP 缓存 | `...\Doubao\User Data\...` | `...\DoubaoWork\User Data\...`，互不共享 |
| 原生插件可见性 | 【未验证】 | 即梦 / 剪映 / 创意设计 / 创意视频 / 飞书 / GitHub 均已披露 |
| 文件系统 | 受限沙箱 | 本会话工作区 + 项目目录 `D:\Jensenhuang` |

## 边界

- 不消耗即梦 / 剪映云端额度，不购买服务，不读取账号凭证
- 不在未授权情况下调用 `comfy` 的 `partner_generate`（会扣云端 credits）
