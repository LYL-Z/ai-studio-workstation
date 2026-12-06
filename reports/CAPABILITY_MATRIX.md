# 工具能力矩阵（2026-12-05 实测）

图例：**已验证**＝本机命令或握手有真实返回；**已安装未验证**＝文件存在但未做端到端调用；**未验证**＝仅文档或观察，不做可用性承诺；**缺失**＝实测不存在。

| 能力域 | 工具 / 技能 | 状态 | 证据 |
|---|---|---|---|
| 影视制作 · 渲染 | FFmpeg 8.1.1 full build | **已验证** | `ffmpeg -version`；NVENC/libx264/libass/libvmaf 编码器与滤镜实测存在 |
| 影视制作 · 3D | Blender 5.2.2 LTS | **已安装未验证** | `blender.exe --version` |
| 影视制作 · 3D 控制 | mcp-for-blender 2.0.0 | **已安装未验证** | 进程 PID 8036 运行中；`D:\The Memory\_uv-tools` 包元数据 |
| 影视制作 · 扩散生成 | ComfyUI v0.28.0 / Desktop v0.29.0-env1 | **已安装未验证** | `manifest.json`；`.venv` 中 torch 2.12.1+cu130，`cuda=True`；8188 端口未监听 |
| 影视制作 · Comfy MCP | comfy-mcp 0.11.0 | **握手已验证 / 工具调用失败** | initialize 成功，41 工具；`which` 调用因缺 comfy-cli 失败 |
| 影视制作 · HTML→MP4 | hyperframes | **源码已克隆未验证** | `skill-src/hyperframes`，commit 0403f28；另一进程仍在 clone |
| 影视制作 · 视频技能 | vidmoat/skills | **未安装（待决策）** | 官方 README 已抓取；CC-BY-4.0 / Apache-2.0 |
| 视觉设计 | WorkBuddy canvas-design / Apple流体界面设计 / Ardot 海报 | **已安装未验证** | 技能目录枚举 |
| 声音处理 | FFmpeg aevalsrc + loudnorm + alimiter | **已验证** | 本次预告片音频管线 |
| 代码研发 | superpowers（MIT） | **源码已克隆未验证** | `skill-src/superpowers`，commit 22f0b46 |
| 代码研发 · 技能安装 | `npx skills` CLI | **已验证可用版本** | Node 22.23.4 ≥ 22.20 要求；未执行 add |
| 浏览器自动化 | Playwright MCP 0.0.86 | **握手已验证** | initialize 成功，`serverInfo=Playwright 1.66.0-alpha`，25 个工具 |
| 电脑操作 | WorkBuddy computer-use MCP | **工具可见，未调用** | 当前会话 deferred 工具列表 |
| 知识管理 | WorkBuddy library / ima MCP | **连接器已连接，未调用** | `list_installed_plugins`：ima connected |
| 数据分析 | WorkBuddy xlsx / editaplot | **已安装未验证** | 用户级技能列表 |
| 数学建模 | math-modeling / axiom-math / mcp-mathematics | **已配置未验证** | `~/.workbuddy/mcp.json`；当前会话未暴露工具 |
| 质量审查 | `qc_check.py` + ffprobe | **待本次成片验证** | 脚本存在，零第三方依赖 |
| MCP 参考服务 | modelcontextprotocol/servers v2.7.0 | **源码已克隆未验证** | `skill-src/servers`，commit e849e7c |
| 剪映 MCP | `@capcut/jianying-mcp@0.8.96` | **进程已观测** | 豆包个人端与豆包工作端各一组进程；本工作站未接入 |
| Grok Build CLI | — | **缺失** | `command -v grok` 无结果 |
| jq / wget / make / ImageMagick | — | **缺失** | `command -v` 均无结果 |

## 新增安装（本次）

| 项目 | 版本 | 安装位置 | 缓存位置 |
|---|---|---|---|
| `@playwright/mcp` | 0.0.86 | `D:\AI-Studio\tools\playwright-mcp-local` | `D:\AI-Studio\.cache\npm` |
| `comfy-mcp` | 0.11.0 | `D:\AI-Studio\tools\py-mcp` | `D:\AI-Studio\.cache\pip` |
| `mcp` (Python SDK) | 2.3.0 | 同上 | 同上 |
| FFmpeg视频剪辑 / Playwright MCP / MCP Server 手把手自建器 | 市场版本 | `C:\Users\Lenovo\.workbuddy\skills\` | 小体积文本技能 |

**未重复安装**：FFmpeg、Blender、ComfyUI、blender-mcp、Git、Node、Python、Java、Rust 均复用本机已有版本。
