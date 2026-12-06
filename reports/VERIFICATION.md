# 真实验证报告（2026-12-05）

## 1. 环境普查

| 项 | 实测结果 |
|---|---|
| OS | Windows 11 家庭版中文版 Build 26300 |
| CPU | Intel Core Ultra 9 290HX Plus，24 核 / 24 线程 |
| 内存 | 63.68 GB（普查时可用 26.42 GB） |
| GPU | RTX 5090，24463 MiB 显存，驱动 617.42，CUDA UMD 13.4 |
| 磁盘 | C: 剩 12 GB（98% 用）；D: 剩 276 GB |
| 运行时 | Python 3.13.14 / 3.13.12，Node 22.23.4，npm 10.9.9，Git 2.55.0，Java 21，FFmpeg 8.1.1，Blender 5.2.2 LTS |
| ComfyUI | Desktop v0.29.0-env1 / Core v0.28.0（commit 07642324），torch 2.12.1+cu130，`cuda=True` |
| 已装冲突工具 | mcp-for-blender 2.0.0 与 blender-mcp 2.0.0，进程 PID 8036 运行中；未重复安装 |

## 2. 源码研究与克隆

| 仓库 | commit | 状态 |
|---|---|---|
| anthropics/skills | c82f95b | clone 成功 |
| obra/superpowers | 22f0b46 | clone 成功（MIT） |
| microsoft/playwright-mcp | 1c32920 | clone 成功 |
| modelcontextprotocol/servers | e849e7c | clone 成功（v2.7.0） |
| Comfy-Org/comfy-mcp | 42cf0d1 | clone 成功 |
| heygen-com/hyperframes | 0403f28 | clone 完成（观测时另一进程仍在收尾；Apache-2.0） |

原始官方文档 12 份见 `research/raw/`。许可、依赖、安装命令与付费边界汇总见 `research/TOOL_RESEARCH.md`。

## 3. 安装验证

| 组件 | 版本 | 结果 |
|---|---|---|
| `@playwright/mcp` | 0.0.86 | npm install 成功，日志 `logs/npm-playwright-mcp.log` |
| `comfy-mcp` | 0.11.0 | pip install 成功，日志 `logs/pip-comfy-mcp.log` |
| Python MCP SDK | 2.3.0 | 同上 |
| 市场技能 FFmpeg视频剪辑 / Playwright MCP / MCP Server 手把手自建器 | 市场版本 | 安装返回 `installed`，待重启后技能页复核 |

所有缓存重定向到 `D:\AI-Studio\.cache\`，未写入紧张的 C 盘。

## 4. MCP 握手与真实调用

| 服务 | 握手 | 工具数 | 真实工具调用 |
|---|---|---|---|
| Playwright MCP | **成功**：protocolVersion 2025-06-18，serverInfo Playwright 1.66.0-alpha-2026-11-18 | **25** | 握手阶段 tools/list 返回完整工具名；单次工具调用未在本次执行 |
| comfy-mcp | **成功**：serverInfo comfy-mcp 0.11.0 | **41**（README 写 42，实测 41） | **`which` 调用失败**：`UnexpectedToolError`，根因为 `comfy-cli` 未安装；与官方 README 的警告一致 |

证据：`reports/mcp-playwright.json`、`reports/mcp-comfy.json`、`reports/mcp-comfy-call.json`。

结论：握手成功不等于工具可用。comfy-mcp 需补装 `comfy-cli >= 1.14.0` 并启动 ComfyUI（8188 端口当前未监听）后才能调用。

## 5. 测试视频端到端

产物：`test-video/output/workbuddy/trailer-final.mp4`

| 阶段 | 实现 | 结果 |
|---|---|---|
| 分镜规划 | `test-video/storyboard.json`，8 镜头 × 4s，0.5s 交叉淡化 | 完成 |
| 素材生成 | FFmpeg lavfi（gradients / life / mandelbrot / cellauto / color+noise），本地程序化生成；无外部素材、无 AI 图片 API | 完成 |
| 字幕 | `subtitles/trailer.zh.ass`，8 条中文字幕，libass 烧录，Noto Sans SC | 完成，抽帧可见 |
| 配乐与音效 | `aevalsrc` 合成低频 pad + 1 秒脉冲，loudnorm 到 -16 LUFS | 完成 |
| 剪辑与转场 | `xfade` 7 次，统一调色 `eq + vignette` | 完成 |
| 渲染 | `h264_nvenc` p4/cq20，1920×1080@30，28.5s | 完成，耗时约 13s |
| 质检 | `qc_check.py` 客观指标 + 抽帧目视 | **PASS** |

### 修复链路（真实失败→修复→复测）

1. v1：真峰值 0.8 dBTP，超过 -1.5 dBTP 上限 → FAIL。原因：`alimiter` 后 AAC 编码产生 inter-sample overshoot。
2. v2：改为 `loudnorm TP=-3` 后真峰值 -4.8 dBTP 合格，但 AAC 尾部填充使音频 28.6s，音画差 0.1s → FAIL。
3. v3：增加 `atrim=0:28.5` + `asetpts` + `-t 28.5`，音画差 0.0s → PASS。
4. final：并入统一调色与修正后的音频链，一次渲染，QC 全项 PASS。

终检实测：时长 28.5s（偏差 0%）、1920×1080、30fps、音画差 0.0s、-16.0 LUFS、-4.8 dBTP、黑帧 0、过曝 0、帧亮度 12.2–106.7（均值 42.0）。

目视复核：8 个镜头均可见，字幕位于底部安全区，标题无溢出、无黑屏、顺序正确。分形镜头仍偏彩色——这是程序化测试素材的视觉局限，不是渲染故障。

## 6. 未达标 / 未验证项

- `high-quality-video-generation` 技能所依赖的 `skill-auto-router`、`ppt-narrated-video`、`deai-promax`、`infimind-video-generation` 均未安装；本次改用自建确定性管线，不声称该技能链路可用。
- comfy-mcp 工具调用、ComfyUI 实际生成、Blender MCP 控制、hyperframes 渲染、Remotion 技能、vidmoat 技能：均未做端到端验证。
- Grok Build CLI 缺失；豆包/豆包工作端只观测到剪映 MCP 进程，未接入。
- 当前会话未暴露 `~/.workbuddy/mcp.json` 中 8 个自定义服务的工具命名空间，不声称握手成功。
- 市场技能安装后未重启 WorkBuddy，加载状态待复核。

## 7. 后续优化建议（按优先级）

1. 补装 `comfy-cli >= 1.14.0`，启动 ComfyUI，再做一次 `server_info` 真实调用；配置 `COMFY_LOCAL_URL` 指向实际端口。
2. 将 `vidmoat/skills` 的 `caption-styling`、`audio-ducking`、`pacing` 三个工具无关技能复制到 `skills/`，补齐剪辑工艺层。
3. 为 `high-quality-video-generation` 技能补装缺失依赖，或改写为不依赖 `skill-auto-router` 的确定性版本。
4. 用 `npx skills add remotion-dev/skills` 安装 Remotion 技能，再评估是否值得引入 Remotion 运行时。
5. 为四套 Agent 建立自动认领脚本（`scripts/claim.py`），把 `.claims/` 与 `.locks/` 从人工纪律升级为强制检查。
6. 若需要配音，先用本机 SAPI/离线 TTS 可行性测试，不调用收费语音 API。

## 8. Git 记录与并发写入

| commit | 内容 |
|---|---|
| `feb46cbcd105a31af43ff18ef0a242cc1a4137fc` | 初次提交：工作站骨架、研究报告、适配配置、验证脚本、预告片与质检报告 |
| `c7d19da3eae11c2b98b14d71c75cfbc35669285d` | 修正：从索引剔除并行进程创建的 `tools/venv`（5213 个运行时文件）与字体缓存；磁盘文件保留 |

当前受版本控制文件数：**67**。未 push 远端。

建设期间持续观测到另一 Agent 进程写入 `mcp/`、`scripts/`、`logs/`、`core/`、`projects/` 等目录（例如 `mcp/mcp-call.mjs`、`scripts/mcp_probe.py`、`registry/skill-profiles.json`）。这些是**其他 Agent 的在制品**：本工作站未覆盖、未代其提交，留待各自认领者处理。这正是 `protocol/TASK_HANDOFF.md` 与 `scripts/claim.py` 存在的原因；认领脚本已实测通过（重复认领被正确拒绝）。
