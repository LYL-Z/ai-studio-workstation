# 开源工具研究结论（基于官方文档原文）

> 采集时间：2026-12-05。原始抓取件在 `research/raw/`。许可证以仓库 `LICENSE` 原文为准；README 未披露的一律标"未确认"。

| 项目 | 实际能力 | 许可证（原文） | 安装/运行要求 | 付费边界 |
|---|---|---|---|---|
| `anthropics/skills` | Agent Skills 示例与 Agent Skills 规范；每个技能是 `SKILL.md` + 脚本/资源目录 | README：多数技能 Apache-2.0；仓库根 `LICENSE` 抓取为 404，按子目录为准 | `npx skills add` 或 Claude Code `/plugin marketplace add anthropics/skills` | 免费；Claude.ai 侧部分能力需付费计划 |
| `obra/superpowers` | 编码 Agent 技能框架 + 软件开发方法论（brainstorming/writing-plans/TDD/review/debugging/SDD） | **MIT**，Copyright (c) 2025 Jesse Vincent | Git、Bash、Node.js、jq/yq v4；支持 Claude Code/Codex/Cursor/OpenCode/Devin/Muse/Grok Build CLI 等 | 仓库本身免费；宿主 CLI 可能收费 |
| `ella-wang-opus/awesome-video-skills` | 视频技能**精选索引**：18 个 Core、5 个 Visual Support、5 个 Visual Resources | 页面未列许可 | 无安装命令；需进入各项目仓库 | 未披露 |
| `skills.sh` / `vercel-labs/skills` | Skills 目录 + CLI（`npx skills add/find/list/sync`） | **MIT** | **Node.js ≥ 22.20**（本机 22.23.4 满足） | 免费 |
| SkillHub (`skillhub.cn`) | 国内 Skill 商店，CLI + 优先源；腾讯系安全审核流程 | 站点声明 GitHub MIT 开源 | `skillhub search/install <name> --dir <skills目录>`；安装脚本见 `raw/skillhub-install.md` | 免费技能为主；SkillPay 按调用收费（不启用） |
| `microsoft/playwright-mcp` | 通过 Playwright accessibility snapshot 操作浏览器，非截图依赖 | 仓库有 LICENSE（本次未逐字取回） | **Node.js ≥ 20**；`npx @playwright/mcp@latest`；浏览器可 `install-browser chrome` | 未见强制付费 |
| `modelcontextprotocol/servers` | MCP 参考实现：Everything / Fetch / Filesystem / Git / Memory / Sequential Thinking / Time；Puppeteer、SQLite 等已归档 | 新贡献 **Apache-2.0**，旧代码 **MIT** | `npx -y @modelcontextprotocol/server-memory`；Python 用 `uvx mcp-server-git` | 免费 |
| `Comfy-Org/ComfyUI` | 本地扩散模型推理引擎 | **GPL-3.0** | Python 3.12–3.14；torch ≥2.7，NVIDIA 20 系需 cu130+；本机已装 v0.28.0 / torch 2.12.1+cu130 | 核心可完全离线；`--offline` 禁用付费 API nodes |
| `Comfy-Org/comfy-mcp` | stdio MCP，薄封装 `comfy-cli`，42 个工具 | **AGPL-3.0-or-later OR Commercial** | Python ≥3.10、`comfy-cli ≥1.14.0`、ComfyUI 先启动 | `partner_generate` 会花 Comfy credits；必须单独确认 |
| `heygen-com/hyperframes` | HTML/CSS → 确定性 MP4；开源 AI 视频编辑器 | **Apache-2.0**，Copyright 2026 HeyGen, Inc. | 本地 CLI/Studio + 云端 runner 并存；仓库含 5 个 skills | Studio 免费；API key 为可选增强 |
| `remotion-dev/skills` | 14 个 Remotion 官方 skills（create/markup/render/captions/maps/license 等） | 仓库未在 README 明示 | `npx remotion skills add` 或 `npx skills add remotion-dev/skills` | 技能免费；Remotion 商用许可需另行确认 |
| `ahujasid/mcp-for-blender` | Blender 插件 + MCP server；12 个工具；`execute_blender_code` 可执行任意 Python | v2.4.0+ **GPL-3.0-or-later**，≤2.3.4 MIT | Blender ≥3.0、Python ≥3.10、推荐 uv/uvx；socket 9876 无认证 | 免费；Meshy/Tripo/Hyper3D/WorldLabs/fal.ai 等生成 API 收费 |
| `vidmoat/skills` | 视频剪辑工艺 skills：caption-styling、audio-ducking、pacing、colour-grade、music-bed 等 | 技能文本 **CC-BY-4.0**；脚本 **Apache-2.0** | 复制 SKILL.md 目录即可；有纯 ffmpeg 路径 | 免费；Vidmoat 编辑器闭源且非必需 |
| FFmpeg 8.1.1（本机已装） | ffmpeg / ffprobe / ffplay；NVENC、libass、libvmaf 等已编译 | 本机构建为 **GPL v3**（`--enable-gpl --enable-version3`） | 已可执行文件，无需安装 | 免费 |

## 关键取舍

1. **不重复安装**：FFmpeg、Blender 5.2.2、ComfyUI、blender-mcp 2.0.0 均已在本机，直接复用。
2. **不启用收费路径**：comfy-mcp 的 `partner_generate`、Blender MCP 的 AI 生成器、Remotion 商用授权、SkillPay 一律不启用。
3. **首选确定性管线**：FFmpeg + vidmoat 剪辑工艺 + 现有 QC 脚本，可在无付费 API 情况下产出可验收成片。
4. **浏览器自动化**：本次安装 `@playwright/mcp` 到独立目录；握手结果见 `reports/VERIFICATION.md`。
