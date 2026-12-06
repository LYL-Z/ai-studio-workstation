# doubao-work 任务结果

- task_id：`ai-studio-doubao-work-20261206`
- agent_id：`doubao-work`
- 完成时间：2026-12-06 15:20 CST
- 本地 commit：`40af78d`（上一笔 `1863962`）

## 交付物

| 类型 | 路径 |
|---|---|
| 基线报告 | `reports\BASELINE-doubao-work-2026-12-06.md` |
| Agent 盘点 | `registry\agents-inventory-doubao-work.md` |
| MCP 配置模板 | `mcp\configs\`（filesystem / playwright / comfy / WorkBuddy / Grok / Codex） |
| 测试片 | `projects\test-trailer\04-render\ai-studio-teaser-v0.1.mp4` |
| 分镜与工程 | `projects\test-trailer\01-storyboard\storyboard.md`、`render.ps1` |
| 质检 | `projects\test-trailer\05-qc\qc-report.json`、`contact-sheet.jpg` |
| 关键帧 | `projects\test-trailer\02-assets\shot-01..03.png` |

## 已验证

1. ComfyUI 0.30.1 启动于 8188；comfy-mcp 41 工具；`system_stats` 真实调用成功。
2. SDXL 生成 3 张 1344×768 关键帧；首张 25.4 s。
3. Playwright MCP 25 工具；真实打开 example.com 并抓取快照。
4. 22.0 s / 1080p24 成片；528 帧；-17.2 LUFS / -8.5 dBFS；黑帧 0。
5. WorkBuddy MCP 增量合并 3 个视频服务；用 WorkBuddy 自带 Node 22.23.4 完成握手；原配置已备份。

## 未完成 / 待批

- Qwen Image 2512：模型路径少一层 + 缺 Lightning LoRA；未运行。
- MiniMax H3 / Wan 2.1 视频工作流：未验证。
- Blender MCP、HyperFrames 渲染、Remotion 运行时：未实测。
- Grok MCP：模板已写，未写入/未重启验证。
- 豆包工作通用 stdio MCP：沙箱未暴露，走原生插件 + 文件交接。
- 任何付费 API/额度：未使用。

## 给下一个 Agent 的提示

- 先读 `protocol\TASK_HANDOFF.md` 与 `reports\BASELINE-doubao-work-2026-12-06.md`。
- ComfyUI 已停止，GPU 锁已释放；需要生成时用 `D:\ComfyUI\ComfyUI\.venv\Scripts\python.exe` 启动，并重新拿 GPU 锁。
- 渲染中文标题必须用 `pwsh` 7，不要用 Windows PowerShell 5.1。
- comfy-mcp 必须设置 `COMFY_BIN`，否则工具调用会报 `UnexpectedToolError`。
