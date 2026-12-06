# AI-STUDIO 基线报告 — doubao-work 分支

- 报告时间：2026-12-06 15:10 CST（用户本地时区）。本机 Windows 时钟为 **Pacific Standard Time (UTC-8)**，文件时间戳显示 2026-12-05 23:xx，与用户本地时间相差 16 小时；本报告统一用 CST。
- 执行 Agent：`doubao-work`
- 任务认领：`.claims/ai-studio-doubao-work-20261206.json`
- 说明：工作站骨架、`protocol/TASK_HANDOFF.md`、WorkBuddy 的程序化测试片由并行 Agent 完成。本报告只记录 **doubao-work 分支的增量验证**，不覆盖、不重写既有报告；两份测试片互为交叉验证。

## 0. 结论

本轮把“能装”推进到“能跑、能出片”：

1. **ComfyUI 真正跑通**：定位到含 PyTorch 的 `D:\ComfyUI\ComfyUI\.venv`，启动 8188 端口，`comfy-mcp` 41 个工具完成握手与真实 `system_stats` 调用。
2. **本地 GPU 真生成**：SDXL 1.0 生成 3 张 1344×768 电影感关键帧，首张 25.4 秒；全程未调用付费 API。
3. **浏览器自动化真调用**：Playwright MCP 驱动本机 Chrome 打开 `example.com` 并抓取快照，25 个工具可用。
4. **完成第二支测试预告片**：22.0 秒 / 1920×1080 / 24fps / 528 帧，AI 关键帧 + 推拉运镜 + 中文标题/字幕 + 合成低频配乐；质检通过。
5. **四套 Agent 的技能层已共享**：视频 profile 的 50 个技能已链接到 WorkBuddy / Grok / Claude / Codex；实测技能目录数为 92 / 100 / 101 / 115。
6. **补上 comfy-mcp 的关键缺口**：不是“握手成功”，而是 `COMFY_BIN` 未设置导致工具调用失败；修正后 `server_info`、`system_stats` 均成功。

## 1. 环境基线

| 项 | 实测 |
|---|---|
| 主机 | LENOVO 83EY，Windows 11 家庭版中文版 Build 26300 |
| CPU | Intel Core Ultra 9 290HX Plus，24C/24T |
| 内存 | 63.68 GB（ComfyUI 运行时可用约 18.4 GB） |
| GPU | NVIDIA RTX 5090 Laptop，24,463 MiB，驱动 617.42 |
| 磁盘 | C: 约 10.8 GB 可用；D: 约 275.9 GB 可用 |
| 系统时区 | Pacific Standard Time (UTC-8)；用户本地 Asia/Shanghai (UTC+8) |
| Python | 3.11.9（共享 venv）、3.13.12（ComfyUI 内置） |
| Node / npm | Node 24.16.0 / npm 10.9.9（系统）；豆包沙箱另有 Node 22.23.2 |
| Git | 2.56.0.windows.4 |
| FFmpeg | 8.1.1-full_build（Gyan，GPLv3 构建，含 libass/NVENC） |
| ComfyUI | 0.30.1，PyTorch 2.12.1+cu130，`cuda=True`，8188 端口 |
| Blender | 5.2.2 LTS |
| Docker / Ollama | Docker 29.9.3 / Ollama 0.40.19（Ollama 未启动） |

## 2. 四套 Agent 现状（本机可核验部分）

| Agent | 版本 | 配置/技能根 | 技能数 | MCP 现状 | 结论 |
|---|---|---|---:|---|---|
| 豆包工作 | 2.39.21 | 平台托管；当前会话 | — | 原生插件/连接器；沙箱未暴露通用 stdio MCP | 原生能力最全，MCP 需走文件/CLI 桥接 |
| 豆包个人端 | 2.37.18 | `~\.doubao\skills` | 94 | 与工作端各自独立沙箱 | 已装，未在本会话直接驱动 |
| WorkBuddy | 5.12.2 / WorkBuddy AI 5.11.7 | `~\.workbuddy` | 92 | 11 个：math-modeling、axiom-math、mcp-mathematics、lighthouse-ops、cloudflare、supabase、armorbreak、haloflux-status，以及新增的 ai-studio-filesystem / ai-studio-playwright / ai-studio-comfy | 配置已合并，命令已验证；需重启客户端确认命名空间 |
| Grok Build | 3.33.23 | `~\.grok` | 100 | `config.toml` 未发现 `[mcp_servers]` | 技能已补齐；MCP 待写入并重启验证 |
| Codex CLI | 0.154.0 | `~\.codex` | 115 | 约 19 个服务 + `.env` 段：含 playwright、ai-studio-fs、comfyui、blender-mcp、wolfram-cloud、supabase 等 | 当前最完整的 MCP 宿主 |
| Claude Code | 2.1.299 | `~\.claude` | 101 | 未逐项核验 | 技能已补齐 |
| Cursor | 3.33.23 | `~\.cursor` | 0（用户级） | 未逐项核验 | 用户级技能为空；项目级未知 |
| 通用技能库 | — | `~\.agents\skills` | 173 | — | 共享技能的真正源头 |

补充：

- Codex 配置显式 `model = "gpt-6.2-sol"`、`approval_policy = "never"`、`sandbox_mode = "danger-full-access"`。
- WorkBuddy `models.json` 为空；Grok `config.toml` 未显式写模型；豆包模型由平台托管。没有读取任何账号凭证或邮箱。
- `scripts/link-store-skills.ps1 -Profile video` 已把 50 个视频技能链接到上述四个 Agent；实测计数与链接结果一致。

## 3. 指定仓库研究结论

| 项目 | 真实用途 | 许可证（原文） | 本轮决策 |
|---|---|---|---|
| skillhub.cn | 国内技能市场 + CLI + SkillPay | 站点称 GitHub MIT；SkillPay 按次计费 | 研究，不启用付费；安装脚本为 Bash，Windows 需 Git Bash |
| skills.sh | 技能目录 + `npx skills` CLI | MIT | 可用；本机 `gh skill` 与 `npx skills` 均可用 |
| awesome-video-skills | 视频技能索引，不是运行时 | 未列许可证 | 只做索引参考，不复制内容 |
| anthropics/skills | Agent Skills 规范与示例 | 仓库根无 LICENSE；README 称多数技能 Apache-2.0 | 按子目录许可证使用；不整体再分发 |
| obra/superpowers | 编码 Agent 方法论技能 | MIT | 已克隆；偏研发流程，不进入视频主链 |
| microsoft/playwright-mcp | 可访问性快照驱动的浏览器 MCP | Apache-2.0 | **已装 0.0.86，真实调用成功** |
| modelcontextprotocol/servers | MCP 参考服务集 | 新贡献 Apache-2.0，旧代码 MIT | **filesystem 已装并真实调用** |
| ComfyUI | 本地扩散推理引擎 | GPL-3.0 | **已装 0.30.1，真实出图** |
| comfy-mcp | `comfy-cli` 的 stdio 封装 | AGPL-3.0-or-later 或商业许可 | **已装 0.11.0，真实调用成功**；注意 AGPL |
| heygen-com/hyperframes | HTML/CSS → 确定性 MP4 | Apache-2.0 | 仓库已克隆；`npx hyperframes` 0.10.15 可用，未做渲染验证 |
| remotion-dev/skills | Remotion 官方技能集 | 仓库根未明示；运行时为商业许可 | 只用技能文档，不装运行时 |
| ahujasid/mcp-for-blender | Blender 插件 + MCP | GPL-3.0-or-later（v2.4.0+） | 本机已有 blender-mcp 2.0.0，未重复安装、未实测控制 |
| vidmoat/skills | 剪辑工艺技能（字幕/混音/节奏/调色） | 技能文本 CC-BY-4.0；脚本 Apache-2.0 | 已进入共享技能库（50 个视频技能） |
| FFmpeg | 剪辑/转码/合成 | 本机构建 GPLv3 | **已用于成片** |
| ComfyUI 模型权重 | SDXL / Qwen Image / MiniMax H3 / Wan 2.1 / FLUX.2 | 各自模型许可证，需单独复核 | 仅本地推理；未再分发、未商用 |

## 4. 安装与版本记录

| 组件 | 版本 | 位置 | 状态 |
|---|---|---|---|
| `@playwright/mcp` | 0.0.86 | `D:\AI-Studio\mcp\node_modules`；另有 `tools\playwright-mcp-local` | 已装，真实调用 |
| `@modelcontextprotocol/server-filesystem` | 2026.8.31 | `D:\AI-Studio\mcp\node_modules` | 已装，真实调用 |
| Python `mcp` | 2.3.0 | `D:\AI-Studio\tools\venv`、`tools\py-mcp` | 已装 |
| `comfy-mcp` | 0.11.0 | 同上 | 已装，41 工具 |
| `comfy-cli` | 1.29.0 | `tools\venv`、`tools\py-mcp` | 已补装；`COMFY_BIN` 指向它 |
| ComfyUI | 0.30.1 | `D:\ComfyUI\ComfyUI` | 已启动，8188 |
| PyTorch | 2.12.1+cu130 | `D:\ComfyUI\ComfyUI\.venv` | CUDA 可用 |
| FFmpeg | 8.1.1 | PATH | 已用于渲染 |
| 共享技能 | 50 个视频 profile | `C:\Users\Lenovo\.agents\skills` | 已链接到四个 Agent |

没有安装任何来源不明的可执行文件；没有关闭 Defender/防火墙；没有把缓存写入 C 盘（npm/pip 缓存均指向 `D:\AI-Studio\.cache`）。

## 5. MCP 真实验证

| 服务 | 启动命令（已验证） | 工具数 | 真实调用 | 证据 |
|---|---|---:|---|---|
| filesystem | `node mcp\node_modules\@modelcontextprotocol\server-filesystem\dist\index.js D:\AI-Studio D:\Jensenhuang` | 14 | `list_allowed_directories` 成功返回两个目录 | `logs\mcp-filesystem.json`、`logs\mcp-call-filesystem.json` |
| playwright | `node tools\playwright-mcp-local\node_modules\@playwright\mcp\cli.js --headless --browser chrome` | 25 | `browser_navigate` 打开 example.com，`browser_snapshot` 返回 “Example Domain” | `logs\mcp-playwright.json`、`logs\mcp-call-playwright.json` |
| comfy | `tools\py-mcp\Scripts\comfy-mcp.exe`，环境变量 `COMFY_BIN=tools\py-mcp\Scripts\comfy.exe` | 41 | `server_info`、`system_stats` 成功；返回 ComfyUI 0.30.1 / RTX 5090 / 24 GB | `logs\mcp-comfy.json`、`logs\mcp-call-comfy.json`、`logs\mcp-call-comfy-py.json` |

关键坑：`comfy-mcp` 不是直接调用 HTTP，而是调用 `comfy` CLI。只装 `comfy-mcp` 不装 `comfy-cli`，或 `comfy` 不在 PATH，工具调用会报 `UnexpectedToolError`。修正方式是显式设置 `COMFY_BIN`，并把 comfy-cli 的默认工作区指向 `D:\ComfyUI\ComfyUI`。

## 6. 本地 AI 生成证据

- 模板：`image_sdxl_simple`（SDXL 1.0 Text to Image）
- 模型：`sd_xl_base_1.0.safetensors`
- 参数：1344×768，30 steps，dpmpp_2m / karras，cfg 7
- 设备：RTX 5090 Laptop 24 GB
- 首张耗时：**25.384 秒**（含模型加载）

| 镜头 | 提示词主题 | prompt_id | 输出 |
|---|---|---|---|
| 01 | 深夜高科技工作室、多屏节点图、青绿/琥珀光 | `2595527b-8d44-4d21-af53-ab2d56b64db7` | `D:\ComfyUI\ComfyUI\output\ai-studio-shot-01_00001_.png` |
| 02 | 旗舰显卡微距、三风扇、金属装甲 | `0c915d88-7265-4d67-83f8-f22f516bb55f` | `...\ai-studio-shot-02_00001_.png` |
| 03 | 分布式 Agent 网络、发光节点 | `5f1c0998-ff26-4f25-8c46-07deccbb8462` | `...\ai-studio-shot-03_00001_.png` |

模型盘点（未全部运行）：

- Qwen Image 2512（19 GB）与 Qwen Image Edit 2511（19 GB）权重在 `D:\Jiuxiao-Lab\Models\ComfyUI`；但 `extra_model_paths.yaml` 指向的是上一级目录，ComfyUI API 未列出这些模型；且模板依赖的 Lightning 4-step LoRA 不存在。**未运行，未下载。**
- FLUX.2 Klein 4B FP8（约 3.8 GB）、MiniMax H3（19.5 GB + 14.6 GB 文本编码器 + VAE）、Wan 2.1 T2V 1.3B（约 2.8 GB）均已在本机；视频工作流未验证。
- SDXL 1.0（6.5 GB）路径正确，是本次唯一实际出图的模型。

## 7. 测试片与质检

产物：`D:\AI-Studio\projects\test-trailer\04-render\ai-studio-teaser-v0.1.mp4`

| 指标 | 结果 |
|---|---|
| 时长 | 22.000 s（视频/音频均为 22.000 s） |
| 分辨率 / 帧率 | 1920×1080 / 24 fps |
| 帧数 | 528 |
| 编码 | H.264 / AAC 48 kHz 单声道 |
| 体积 / 码率 | 8,719,527 bytes / 3.17 Mbps |
| 综合响度 | -17.2 LUFS |
| 真峰值 | -8.5 dBFS |
| 黑帧 | 0（blackdetect d=0.1） |
| 字幕 | 4 条简体中文，libass 烧录，底部安全区 |
| 质检帧 | `05-qc\frame-2.png`、`frame-10.png`、`frame-18.png`、`frame-21.png` |

流程：ComfyUI SDXL 生成 3 张关键帧 → FFmpeg `zoompan` 推拉 → `xfade` 两次 1 秒交叉溶解 → `drawtext` 标题 → `subtitles` 烧录 → `sine/anoisesrc` 合成 55/110 Hz drone + 棕噪声 → `alimiter` → H.264/AAC。

真实修复链：

1. 首次渲染视频只有 15 秒（第二段 `xfade offset=15` 越界），改为 `offset=14`，恢复 22 秒。
2. 首版音频峰值 -23.6 dBFS、过轻；增加 `volume=15dB`，到 -17.2 LUFS / -8.5 dBFS。
3. 中文标题首次乱码：用 `powershell.exe`（5.1）读取 UTF-8 脚本按 ANSI 解码；改用 `pwsh` 7 后正常。
4. ComfyUI 首次启动失败：`standalone-env` 缺 torch；改用 `D:\ComfyUI\ComfyUI\.venv`。
5. `comfy-mcp` 首次调用失败：`COMFY_BIN` 未设置；修正后成功。

## 8. 失败、风险与未完成项

| 项 | 状态 | 原因/下一步 |
|---|---|---|
| Qwen Image 2512 模板 | 未运行 | `extra_model_paths.yaml` 路径少一层；缺 Lightning LoRA；需修路径 + 下载 LoRA（需批准） |
| MiniMax H3 / Wan 视频 | 未运行 | 20–34 GB 权重、24 GB 显存偏紧；需专用工作流与更长超时 |
| Blender MCP 控制 | 未实测 | 本机已有 blender-mcp 2.0.0；需 Blender UI/addon 与 socket 9876 |
| HyperFrames 渲染 | 未实测 | `npx hyperframes` 0.10.15 可执行；首次渲染可能下载 Chromium |
| Remotion 运行时 | 未安装 | 商用许可不确定；只用技能文档 |
| WorkBuddy 视频 MCP | 配置已合并 | 已向 `~\.workbuddy\mcp.json` 增量加入 filesystem / playwright / comfy，原文件备份为 `mcp.json.bak-20261205231418`；命令已用 WorkBuddy 自带 Node 22.23.4 验证，需重启客户端确认命名空间 |
| Grok MCP | 未接入 | `config.toml` 无 `[mcp_servers]`；模板已写，需重启验证 |
| 豆包工作 MCP | 未接入 | 沙箱未暴露通用 stdio；用原生插件 + 文件交接 |
| Cursor 技能 | 0 | 用户级技能目录为空；可按 `link-store-skills.ps1` 增加 cursor 目标后链接 |
| 时区 | 风险 | Windows 为 PST，用户为 CST；定时任务/日志会偏 16 小时，建议确认是否改为 Asia/Shanghai |
| 付费额度 | 未使用 | 即梦/剪映/Comfy partner API/Blender AI/SkillPay 均未调用 |

## 9. 建议的下一步（按优先级）

1. **修 ComfyUI 模型路径**：在 `extra_model_paths.yaml` 追加 `D:/Jiuxiao-Lab/Models/ComfyUI` 的 diffusion_models/text_encoders/vae；先只读验证，不改用户既有段。
2. **跑通 Qwen Image 2512**：补 Lightning 4-step LoRA（需用户批准下载），用 4 步出 1920×1080 关键帧；比 SDXL 更接近成片质感。
3. **做一次 MiniMax H3 或 Wan 2.1 的 3 秒镜头**：验证图生视频/文生视频，不再用 Ken Burns 代替运动镜头。
4. **HyperFrames 3 秒测试**：用 `npx hyperframes init` + `render` 验证 HTML→MP4；若 Chromium 下载过大，改用系统 Chrome。
5. **接入 WorkBuddy/Grok MCP**：先用配置模板 + 备份，重启后做一次 `tools/list` 与真实调用；不声称“已连接”直到验证。
6. **把测试片交付到剪映**：用豆包工作的剪映插件导入 `04-render` 与 `02-assets/subs.srt`，验证“本地生成 → 剪映精剪”的混合流程。
7. **统一时区**：如用户同意，将 Windows 时区改为 Asia/Shanghai，避免定时任务与日志偏移。

## 10. 证据索引

- 环境/安装：`logs\clone.log`、`logs\comfyui-start2.log`、`logs\mcp-*.json`
- MCP 调用：`logs\mcp-call-filesystem.json`、`logs\mcp-call-playwright.json`、`logs\mcp-call-comfy.json`、`logs\mcp-call-comfy-py.json`
- 分镜：`projects\test-trailer\01-storyboard\storyboard.md`
- 素材：`projects\test-trailer\02-assets\shot-01..03.png`、`subs.srt`、`sdxl_simple.json`
- 工程：`projects\test-trailer\render.ps1`
- 成片：`projects\test-trailer\04-render\ai-studio-teaser-v0.1.mp4`
- 质检：`projects\test-trailer\05-qc\frame-*.png`
- 既有并行成果：`reports\VERIFICATION.md`、`test-video\output\workbuddy\trailer-final.mp4`
