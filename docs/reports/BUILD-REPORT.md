# AI-STUDIO 全能力 Agent 工具生态建设 — 建设报告

日期：2026-12-06 · 主机：老黄之友（Windows 11 Build 26300）· 验收标准：可复现的工程成果

---

## 一、一页结论

**已经跑通的（全部可复现）**

| # | 成果 | 硬证据 |
| --- | --- | --- |
| 1 | 统一技能库 **173 项**，五个 Agent 目录用 Junction 直连 | `doctor.ps1` 报 `skills:grok 100 entries, 99 junctioned` 等 |
| 2 | 三套 MCP 完成真实握手 | Playwright **25** 工具、Filesystem **16**、ComfyUI **41**，协议 `2025-06-18` |
| 3 | 第三方客户端复核 | Claude Code `mcp list` 三个 server 全部 `√ Connected` |
| 4 | 本地 GPU 生成电影镜头 | Wan 2.1 T2V 1.3B，49 帧 832×480，**102.4 s**，零付费 |
| 5 | 12.416 s / 1080p24 成片 | NVENC 编码，**13.59 MB**，字幕烧录，配乐 −16.1 LUFS |
| 6 | 客观质检 **10/10 通过** | `qc-report.json` 记录每项实测值与目标 |
| 7 | 跨 Agent 资源租约与任务队列 | 两 Agent 争 `gpu` 时第二个被拒（exit 2），续约需持有者身份 |

**没有做的（明确列出，不掩饰）**

- 没有为 WorkBuddy / 豆包安装 `skillhub` CLI（与官方 `skills` CLI 能力重叠，会抢写同一批目录）
- 没有整仓安装 `awesome-video-skills`（它是索引，不是技能包，且无 LICENSE）
- 没有用 Remotion 做本次渲染（授权非标准开源，商用需确认）
- 没有调用任何付费生成接口（即梦 / 剪映云端 / `comfy partner_generate` 一次都没触发）
- 没有验证豆包侧能否自我注册任意 stdio MCP（本会话未见入口）

---

## 二、环境与能力普查

### 2.1 硬件

| 项 | 实测 |
| --- | --- |
| CPU | Intel Core Ultra 9 290HX Plus，24 核 24 线程，2.7 GHz 基频 |
| 内存 | 63.7 GB |
| GPU | RTX 5090 Laptop，**24 463 MiB** 显存，驱动 617.42，compute capability **12.0**（Blackwell sm_120） |
| 存储 | C: 400 GB / 余 **10.7 GB**；D: 1505 GB / 余 **252.6 GB** |

判断：D 盘是唯一可写工作区；C 盘已接近临界，任何缓存都不能落默认位置。

### 2.2 工具链

| 类别 | 版本 |
| --- | --- |
| 版本控制 | Git 2.56.0.4、git-lfs 3.8.1、GitHub CLI 2.96.0（已登录 `LYL-Z`） |
| 运行时 | Node 24.16.0 / npm 11.13.0、Python 3.11.9 / 3.12.10、uv 0.11.32、Docker 29.9.3、WSL 2.7.14 |
| 编译 | VS Build Tools 2022 + 2026、.NET SDK 8.0.422、JDK 21.0.12、CMake 4.4.3 |
| 媒体 | **FFmpeg 8.1.1-full**（`--enable-gpl --enable-libass --enable-libfreetype --enable-ebur128 --enable-nvenc --enable-vulkan --enable-libplacebo`） |
| 科学计算 | MATLAB R2026a、GNU Octave 11.3.0、WolframScript 15.0.1、Origin 2026b |
| 3D / 生成 | Blender 5.2.2、ComfyUI 0.30.1（torch 2.12.1+cu130）、Comfy Desktop 1.0.35 |
| 本地推理 | Ollama 0.40.19（`127.0.0.1:11434` 监听中）、LM Studio 0.4.16 |

**关键技术事实（决定了后面所有 GPU 路径）**：系统 Python 3.12 装的是 `torch 2.6.0+cu124`，
其编译目标最高 `sm_90`，**不支持 sm_120**，运行时会告警并可能静默退化。
ComfyUI 自带 venv 是 `torch 2.12.1+cu130`，可用。因此 GPU 任务一律走
`D:\ComfyUI\ComfyUI\.venv` 或 `mcp\servers\comfy\.venv`。

### 2.3 四套 Agent（+2 套旁证）

| Agent | 版本 | 技能条目 / Junction | 扩展机制 |
| --- | --- | --- | --- |
| Grok Build | 3.33.23（`D:\cursor`，Anysphere） | 100 / 99 | Cursor 内核 → `~/.cursor/mcp.json` |
| WorkBuddy | 5.12.2（另有 AI 5.11.7） | 92 / 69 |  Marketplace + 用户级 MCP 列表 |
| 豆包 | 2.37.18 | 94 / 69 | 原生插件 + 用户技能目录 |
| 豆包工作 | 2.39.21 | 94 / 69 | 平台 connector（CLI / MCP）+ 内建技能 |
| Claude Code（旁证） | 2.1.299 | 101 / 100 | `claude mcp add` |
| Codex CLI（旁证） | 0.154.0 | 114 / 41 | `~/.codex/config.toml` |

Grok Build 的发行商是 Anysphere、安装目录是 `D:\cursor` —— 这解释了为什么它读 Cursor 的配置，
而不是 `~/.grok/config.toml` 里的 marketplace 段。**这条判断是本报告里最容易搞错、也最值钱的一条。**

---

## 三、上游研究与选型

逐仓读了 README，核对许可证、依赖与真实限制。完整结论见 `docs\research\UPSTREAM-RESEARCH.md`。

| 仓库 | 许可证 | 结论 |
| --- | --- | --- |
| Comfy-Org/ComfyUI | GPL-3.0 | 本机已有 v0.30.1，直接复用，不重装 |
| Comfy-Org/comfy-mcp | AGPL-3.0-or-later **或** 商业 | **不直连 HTTP，全靠 shell out 到 `comfy` CLI**；`partner_generate` 会扣额度 |
| heygen-com/hyperframes | Apache-2.0 | HTML→MP4 渲染器，9 技能已装 |
| vidmoat/skills | Apache-2.0 | 60 个剪辑工艺技能，工具无关，**影视能力主干**，精选 18 装 |
| obra/superpowers | MIT | 开发方法论，README 明列支持 Grok Build CLI / Hermes |
| anthropics/skills | 逐技能 Apache-2.0（根目录无 LICENSE） | 14 技能已装；**不能笼统说整仓开源** |
| microsoft/playwright-mcp | Apache-2.0 | README 自己说编码 Agent 更适合 CLI+Skills；MCP 适合长流程 |
| modelcontextprotocol/servers | NOASSERTION（逐 server） | 只取 filesystem，根目录限定 `D:\AI-Studio` |
| ahujasid/mcp-for-blender | GPL-3.0 | 本机 Codex/Claude 已有 `blender-mcp`，实测 Connected，**未重装** |
| remotion-dev/skills | 仓库无 LICENSE | Remotion 本体按公司规模授权，**本次故意不用它渲染** |
| ella-wang-opus/awesome-video-skills | **无 LICENSE** | 是**索引**不是包，17 stars，需逐仓库评估 |
| ffmpeg.org | LGPL/GPL 视构建 | 本机 GPL 构建，libass/freetype/ebur128/nvenc 全可用 |

两个市场：`skills.sh` 可访问且是官方 CLI 的审计后端（Gen/Socket/Snyk）；
`skillhub.cn` 可访问但未装其 CLI —— 理由见第一节"没做的"。

---

## 四、共享工作站

路径 `D:\AI-Studio`（用户指定，D 盘可用，C 盘不可用）。

### 4.1 目录

`registry\`（能力矩阵/安装清单/备份）、`scripts\`（8 个可执行脚本）、`mcp\servers\`（隔离 venv）、
`mcp\node_modules\`（Node 侧服务）、`adapters\`（四份适配配置）、`handoff\`（任务卡）、
`locks\`（租约）、`outputs\<agent>\`（独占输出）、`projects\`、`models\`（只做索引）、`logs\`、`docs\`。

**目录冲突已显式处理**：建设期间检测到另一 Agent 进程并行写入（22:38 起，git clone + npm 并行），
其用的是 `skills/` `skill-src/` `tools/` `research/` `reports/`。两套命名并存、互不覆盖，
权威范围写在 `README.md` 的表格里。

### 4.2 技能库的真实机制（设计假设被实测推翻并修正）

原以为"共享库 = 我在 D 盘建一个目录，再复制给各 Agent"。实测发现官方 `skills` CLI 已经提供
更好的机制：**规范库 `~/.agents/skills` + 各 Agent 目录 Junction**。安装回执显示 `mode: symlink`，
目标全部指向 `~/.agents/skills`。

因此改设计为：**D 盘存源码与登记，C 盘 `~/.agents/skills` 才是运行时唯一真身**，
改一处、五个 Agent 同时生效。CLI 不认识的 WorkBuddy / 豆包用 `link-store-skills.ps1` 补 Junction。

### 4.3 锁：一次真实失败换来的正确模型

第一版用"持有者进程已死 → 视为过期"判定。测试立刻暴露问题：

```
1) doubao acquires gpu      → LOCK ACQUIRED
2) grok tries to acquire    → LOCK ACQUIRED     ← 本该被拒！
```

根因：持锁脚本本身就是短命进程，脚本一退出 PID 就消失，于是第二个 Agent 认定锁已失效并抢走。
**这正是锁要防的竞态。**

修正为**纯租约模型**：锁只按 TTL 过期，或显式 `force-release`。长任务必须给足 `-TtlMinutes`
或定期 `-Action renew`（续约校验持有者身份）。修正后实测：

```
2) grok tries to acquire → LOCK BUSY: gpu held by doubao (... until 06:53:13)  exit=2
renew by owner           → LOCK RENEWED
renew by non-owner       → LOCK_NOT_OWNED  exit=2
```

### 4.4 任务交接

任务卡 JSON + **原子 rename** 领取：两个 Agent 不可能同时领到同一张卡。
`inbox → claimed → done`，`to:any` 或定向，`acceptance` 写验收条件，失败必须 `-Action fail` 写原因。

---

## 五、四套 Agent 适配

详见 `adapters\` 四份文件。要点：

| Agent | 技能 | MCP | 关键限制 |
| --- | --- | --- | --- |
| Grok Build | 99 Junction | `~/.cursor/mcp.json` 三套已写，握手 ✅ | `grok` CLI 不在 PATH；技能条目 100 偏多 |
| WorkBuddy | 69 Junction | 用户级 `~/.mcp.json` 三套已写 ✅；原有 `~/.workbuddy/mcp.json` 8 个未动 | 不在 CLI 合法 agent 列表；两个版本并存；两处 mcp 配置加载优先级【未验证】 |
| 豆包 | 69 Junction | 无自注册入口 → 用 `software\bin\` CLI 包装 | 即梦/剪映额度未触碰 |
| 豆包工作 | 69 Junction + 内建技能 | 平台 connector：即梦(CLI)、剪映(MCP)、飞书(CLI)、GitHub | 剪映 MCP 与个人端**各自沙箱缓存，互不共享** |

豆包工作的原生插件在当前会话**确实可见**（即梦 `dreamina-canvas`、剪映 `jianying-video-editor`、
创意设计、创意视频、飞书、GitHub）。这是"能加载"，不是"已消费"。

---

## 六、真实验证

### 6.1 MCP 握手（不是看配置，是发 JSON-RPC）

`mcp_probe.py` 用原始 stdio JSON-RPC 完成 `initialize → notifications/initialized → tools/list`，
不依赖 `mcp` Python 包，因此任何环境可复现。

| server | 版本 | 工具 | 协议 | 回执 |
| --- | --- | --- | --- | --- |
| Playwright | 1.66.0-alpha-2026-11-18 | 25 | 2025-06-18 | `logs\mcp-probe-playwright.json` |
| secure-filesystem-server | 2.4.2 | 16 | 2025-06-18 | `logs\mcp-probe-filesystem.json` |
| comfy-mcp | 0.11.0 | 41 | 2025-06-18 | `logs\mcp-probe-comfy.json` |

再用**写进配置文件的那一份命令**重跑一遍（`logs\mcp-config-verify-matrix.json`），三套仍为
`handshake=True / tools=25,16,41`。这一步很关键：证明"配置能启动"，而不只是"我在命令行能启动"。

第三方复核：`claude mcp list` →

```
playwright: ...  - √ Connected
ai-studio-fs: ... - √ Connected
comfyui: ...      - √ Connected
node_repl: ...    - × Failed to connect      ← 既有项，非本次引入
```

### 6.2 本地 GPU 出片

用 ComfyUI 的 `object_info` 反查真实节点，而不是凭记忆拼图。确认存在
`WanImageToVideo` / `WAN2_1` / `SaveVideo`，且 `UNETLoader` 只列出两个权重。

提交作业：Wan 2.1 T2V 1.3B · 832×480 · 49 帧 · 20 步 · cfg 6 · seed 20261206

```
elapsed_s: 102.4
file: wan_shot_ripple_00001_.mp4  (299,900 bytes, 49 frames, 16 fps)
```

抽帧目视：青绿水面、中心涟漪、琥珀色轮廓光，符合提示词。这是**本机生成**，未调用任何付费接口。

### 6.3 成片

时间线 4 段：标题板 3.20 s → 生成镜头 3.20 s → 工具链板 3.10 s → 端卡 2.90 s。
字幕走 ASS + libass 烧录（中文字形由 Microsoft YaHei 解析）；配乐由 `aevalsrc` 合成
（55/110 Hz 正弦 + 缓动包络 + echo），`loudnorm` 归一到 −16 LUFS；H.264 NVENC `p5 / cq 19`。

### 6.4 质检

`qc_film.py` 实测，不写断言：

| 检查 | 实测 | 目标 | 结果 |
| --- | --- | --- | --- |
| width / height | 1920 / 1080 | 1920×1080 | PASS |
| fps | 24.0 | 24 | PASS |
| codec | h264 (Main) / aac | h264/aac | PASS |
| pix_fmt | yuv420p | yuv420p | PASS |
| duration | 12.416 s | 11–14 s | PASS |
| integrated loudness | **−16.1 LUFS** | −16 ±2 | PASS |
| true peak | **−8.7 dBFS** | ≤ −1 | PASS |
| 非预期全黑区间 | **0** | 0 | PASS |

**质检真的抓到过问题**：第一版颗粒 `all_strength=5` 在 1080p 下读作"电视雪花"，不是胶片颗粒；
调至 1.5 后重渲。第一版最后一帧标题仍处 0.9 s 淡入中，被误判为"字号不对"，后经第二帧证伪。

---

## 七、安装清单

### 技能（全部经 skills.sh 审计后安装）

| 来源 | 装了几个 | 关键项 |
| --- | --- | --- |
| vidmoat/skills | 18 | trailer-editor、cinematic 工艺、colour-grade、beat-sync、audio-ducking、caption-styling |
| heygen-com/hyperframes | 9 | hyperframes、hyperframes-cli、hyperframes-registry |
| remotion-dev/skills | 14 | remotion-best-practices、render、captions、multimedia… |
| obra/superpowers | 15 | brainstorming、writing-plans、TDD、subagent-driven-development、verification-before-completion |
| anthropics/skills | 14 | mcp-builder、skill-creator、docx/pdf/pptx/xlsx、canvas-design、webapp-testing |
| 从 Codex 目录收编 | 13 | cinematic-shot-direction、storyboard-previsualization、video-generation-use、audio-mixing-mastering、generated-media-qa |

审计告警（如实记录）：`sound-designer` 触发 Snyk Medium（`skills.sh/vidmoat/skills/sound-designer/security/snyk`）。
其内容是文本 + 标准库脚本、无网络调用，保留但已登记。

### MCP / CLI

| 组件 | 版本 | 位置 |
| --- | --- | --- |
| @playwright/mcp | 0.0.86 | `mcp\node_modules` |
| @modelcontextprotocol/server-filesystem | 2.4.2 | 同上 |
| comfy-cli | 1.29.0 | `mcp\servers\comfy\.venv` |
| comfy-mcp | 0.11.0 | 同上 |

### 自建脚本（8 个，均可执行）

`studio.psm1`（库）、`studio-lock.ps1`、`studio-task.ps1`、`link-store-skills.ps1`、
`adopt-skill.ps1`、`install-mcp-configs.ps1`、`doctor.ps1`、`mcp_probe.py`、
`comfy_generate.py`、`qc_film.py` + `software\bin\` 六个 `.cmd` 包装。

---

## 八、失败与坑（全部真实发生过）

| # | 症状 | 根因 | 处理 |
| --- | --- | --- | --- |
| 1 | 锁没拦住第二个 Agent | 用"进程已死"判过期，而持锁脚本本身短命 | 改纯租约 + renew 校验身份 |
| 2 | `Invalid agents: grok,claude-code,codex` | PowerShell 把逗号当字符串，未拆成多参数 | `-a` / `-s` 必须重复写 |
| 3 | `--quiet must be used without --json` | CLI 互斥选项 | 只用 `--json`，结果落盘 |
| 4 | npm 装完两个目标目录仍是空的 | `D:\AI-Studio\mcp\package.json` 已存在，npm 上溯到该根 | 以 `mcp\node_modules` 为唯一权威，不重复装 |
| 5 | `No option name near '/Windows/Fonts'` | ffmpeg 滤镜以 `:` 分参数，Windows 盘符冲突 | 改用 cwd + 裸文件名 `subtitles=teaser.ass` |
| 6 | 1080p 颗粒像雪花 | `all_strength=5` 过强 | 降到 1.5 重渲 |
| 7 | 系统 Python 跑 torch 告警 | `cu124` 不支持 `sm_120` | 固定用 ComfyUI venv |
| 8 | git `index.lock` 冲突 | 另一 Agent 正在同一仓操作 | 不重试、等其完成；这正是要文件锁的原因 |

---

## 九、费用与安全边界

**已确认零支出**：本次所有生成（Wan 出片、配乐、字幕、编码）均在本机完成。

**待授权项（需你点头才动）**

| 项 | 风险 | 说明 |
| --- | --- | --- |
| `comfy partner_generate` | 扣云端 credits | 41 个工具里有 4 个属此类，默认禁用 |
| Comfy Cloud MCP（`cloud.comfy.org`） | 远程付费 | 非本地优先目标，未接 |
| 即梦 / 剪映云端生成 | 订阅/额度 | 只确认"可加载"，未触发 |
| Wolfram Cloud MCP | API Key | Codex 已配，未验证可用性 |
| Remotion 商用 | 公司规模授权 | 若要用，先读 `remotion-license` |
| 大模型权重下载 | 带宽 + 磁盘 | MiniMax H3 19.5 GB 已在本地；其余需下载 |

**安全**

- 未关闭任何系统安全机制；未安装来源不明的可执行文件
- 所有入库技能经 skills.sh 的 Gen/Socket/Snyk 扫描；一条 Medium 已登记
- 未读取、未回显任何 API Key / token / 凭证（`~/.workbuddy/mcp.json` 里的 project_ref 亦未复制）
- 修改配置前一律备份到 `registry\backups\`
- 未动 `D:\The Memory`、`D:\HALOFLUX`、`D:\ArmorBreak*`、`D:\九霄*`

---

## 十、后续建议（按性价比排序）

1. **重启四个 Agent 各跑一次 `doctor.ps1 -Deep`**，确认 MCP 在 GUI 进程里也加载
   （命令行能起 ≠ GUI 能起，这是唯一还没闭环的一环）
2. **把 100 个技能条目按需收缩**。Grok Build 侧偏多，建议只留 video + dev 两个 profile
3. **补一条真实的剪映往返**：本工作站出片 → 剪映插件精修 → 回工作站 `film-qc` 复检
4. **Wan 出片参数化**：把 `comfy_generate.py` 扩成从分镜 JSON 批量出多条镜头
5. **模型索引落地**：`models\` 目前只有说明，应生成 `D:\AI_Models` 的清单 JSON 供各 Agent 查询
6. **锁加心跳**：长任务目前靠人工 `renew`，可加一个后台 renew 进程
7. **`skillhub` 决策**：若确定要用其国内源，先做一次"两套安装器写同一目录"的冲突测试再启用

---

## 附：产物索引

| 类型 | 路径 |
| --- | --- |
| 成片 | `outputs\doubao\film\deliver\AI-STUDIO_teaser_1080p24.mp4` |
| 生成镜头 | `outputs\doubao\film\shots\wan_shot_ripple_00001_.mp4` |
| 质检报告 | `outputs\doubao\film\qc\qc-report.json` |
| 字幕源文件 | `outputs\doubao\film\build\teaser.ass` / `teaser.srt` |
| 渲染脚本 | `outputs\doubao\film\build_render.py` |
| 渲染日志（含每条命令） | `outputs\doubao\film\build\render-log.json` |
| MCP 握手原始回执 | `logs\mcp-probe-*.json`、`logs\mcp-config-verify-matrix.json` |
| 技能安装回执 | `logs\install-*.json` |
| 能力矩阵 / 清单 | `registry\inventory.json`、`registry\skill-profiles.json` |
| 协议 | `docs\protocols\WORKSTATION-PROTOCOL.md` |
| 研究结论 | `docs\research\UPSTREAM-RESEARCH.md` |
| 适配配置 | `adapters\*.md` |
