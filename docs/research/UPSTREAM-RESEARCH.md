# 上游仓库研究结论

原则：不看项目名判断功能，逐个读官方 README、许可证、依赖与安装要求。以下每条都注明**读到了什么**
和**据此得出的结论**，并标出真正会绊人的限制。

## 技能市场

### skills.sh
`https://skills.sh` 可访问（HTTP 200）。它不只是目录，还是 `skills` CLI 的注册表与安全审计后端：
CLI 安装时会拉取 Gen / Socket / Snyk 三方扫描结果。实测一条回执：

```
caption-styling  Gen: safe   Socket: 0 alerts   Snyk: Low Risk
sound-designer   Gen: safe   Socket: 0 alerts   Snyk: Medium (flagged)
```

**结论**：这是目前唯一有"安装前审计"的渠道，应作为默认安装源。
`--bypass-audit` 存在但不要用于批量安装。

### skillhub.cn
`https://skillhub.cn` 可访问（HTTP 200，腾讯云 CDN 承载）。其 `install.sh` 安装 `skillhub` CLI，
`skillhub search / install <name> --dir <skills目录>`。文档明确列出各 Agent 的 skills 目录
（workbuddy / CodeBuddy / Claude Code / Cursor / Codex / Antigravity / Gemini …）。

**局限**：文中列出的目录**不含豆包**；也没有跨 Agent 联动的 Junction 机制。
本次未安装其 CLI —— 因为在已有官方 `skills` CLI（自带审计）的前提下它是重复能力，
且引入第二个会写同一批目录的安装器，会增加互相覆盖的风险。**记录为暂缓，不是失败。**

### awesome-video-skills（ella-wang-opus）
17 stars，**无 LICENSE 文件**。读了 README 后确认：它是**索引**，不是技能包本体。
正文是一张表，指向 vox-director、vibe-creating-skill、coflow、video-shotcraft、video-talkcraft 等
独立仓库。`skills` CLI 无法从索引直接安装。

**结论**：不能整仓安装。需要按其表格逐个挑仓库、逐个读许可证。
本次替代方案：直接接入 vidmoat/skills（Apache-2.0，同属视频剪辑工艺且可整仓安装），
索引类仓库留作后续按需挑选。

## 影视与设计

### Comfy-Org/ComfyUI — GPL-3.0
150k stars。本机已装 **v0.30.1**（commit `0764232`，2026-08-03），运行于 `127.0.0.1:8188`，
`torch 2.12.1+cu130`。`object_info` 实测存在 `WanImageToVideo`、`WAN2_1` 合并节点、`SaveVideo`。

**限制**：GPL-3.0，二次分发/闭源集成需评估；仅本地使用无额外义务。

### Comfy-Org/comfy-mcp — AGPL-3.0-or-later **或** 商业授权
391 stars。README 顶部有 MCP Registry 的 `mcp-name` 所有权令牌，说明是官方发布。
架构：**所有工具都 shell out 到 `comfy` CLI 的 `--where local --json`，解析 `envelope/1`**。
因此它依赖 comfy-cli，而不是直连 HTTP。

**限制**：AGPL 是强 copyleft，若要对外提供服务需注意；`partner_generate` 会**消耗云端额度**，
默认不得调用。已在本机 venv 内安装并实测 41 个工具握手成功。

### heygen-com/hyperframes — Apache-2.0，Node ≥ 22.19
96k stars。核心是「写 HTML/CSS/JS → 渲染确定性 MP4」，附 Studio 桌面 app（免费档）。
技能 9 个已装入规范库。

**限制**：渲染依赖 Node 与浏览器栈；免费档与 Pro 档能力不同，本机只用开源 CLI 路径。

### remotion-dev/skills — 仓库本身无 LICENSE 文件
8.8k stars。README 指向 `npx remotion skills add` / `npx skills add remotion-dev/skills`。
14 个技能已装入。

**限制（重要）**：Remotion **本体**不是标准开源许可，按公司规模分级授权。
技能可以免费用，但**真正用 Remotion 渲染商用片前必须核对 `remotion-license` 技能内的条款**。
本次成片故意**不依赖 Remotion**，改用 FFmpeg 直出，规避授权不确定性。

### vidmoat/skills — Apache-2.0
4 stars，但内容是**成体系的剪辑工艺**：60 个 SKILL.md（core + vidmoat 官方 + 社区），
每个带 `Gotchas` 与 `evals/` 评测。工具无关，且每条都给了「只靠 ffmpeg」的实现路径。

**结论**：星数低但质量与可移植性高，是本工作站影视能力的主干。精选 18 个装入。

### ahujasid/mcp-for-blender — GPL-3.0
37k stars。社区插件，通过 Blender 内 addon 暴露能力给任意 LLM。
**本机状态**：Codex 与 Claude Code 配置里已有 `blender-mcp`（`D:\The Memory\_uv-bin\blender-mcp.exe`），
`claude mcp list` 实测 `√ Connected`。**未重复安装。**

## 研发与自动化

### obra/superpowers — MIT
333k stars。不是"一个技能"，是一套开发方法论：brainstorm → spec → plan → subagent-driven development
→ TDD → review。README 给出十余个 harness 的安装方式，**明确包含 Grok Build CLI 与 Hermes Agent**。
15 个技能已装入。

**结论**：四套 Agent 都能吃到同一套工程纪律，这是"多 Agent 协同生产"最实际的抓手。

### anthropics/skills — 逐技能 Apache-2.0
204k stars。仓库根目录**没有** LICENSE，但 `docx/pdf/pptx/xlsx/mcp-builder` 各自带 `LICENSE.txt`（Apache-2.0），
README 也声明文档类技能为 Apache-2.0。共装入 14 个（含 mcp-builder、skill-creator、canvas-design）。

**限制**：根目录缺统一 LICENSE，逐技能核对是必须动作；不能笼统说"整仓 Apache-2.0"。

### microsoft/playwright-mcp — Apache-2.0
40k stars。README 明确写了一个反直觉的判断：**编码型 Agent 更适合 Playwright CLI + Skills**
（token 更省），MCP 适合需要持久浏览器状态的长流程。已装 0.0.86，实测 25 工具。

### modelcontextprotocol/servers — NOASSERTION（逐 server 不同）
92k stars。根仓库没有统一 SPDX，各 server 单独授权。本次只取 `server-filesystem`，
实测 16 工具，限定根目录 `D:\AI-Studio`。

### ffmpeg.org — LGPL-2.1+ / GPL 视构建选项
本机为 **8.1.1-full_build (gyan.dev)**，配置含 `--enable-gpl --enable-libass --enable-freetype
--enable-ebur128(内置) --enable-nvenc --enable-libplacebo`。
因此 **libass 字幕烧录、drawtext 中文排版、NVENC 硬件编码、EBU R128 响度测量**全部可用。
注意：`--enable-gpl` 使整体按 GPL 分发，若对外分发二进制需遵守 GPL。

## 未采用的候选（及原因）

| 项 | 原因 |
| --- | --- |
| skillhub CLI | 与官方 skills CLI 能力重叠，且会写同一批目录，增加覆盖风险 |
| awesome-video-skills 整仓安装 | 是索引不是包，需逐仓库评估 |
| Remotion 作为本次渲染后端 | 授权条款非标准开源，商用前需确认 |
| comfy-mcp `partner_generate` | 消耗云端额度，未获授权 |
| Comfy Cloud MCP | 远程付费服务，非本地优先目标 |
