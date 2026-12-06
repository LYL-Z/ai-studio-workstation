# AI-Studio

本机四个 Agent 的共享工作站在 `D:\AI-Studio`。选择 D 盘是因为建站时 C 盘大约只剩 11 GB，D 盘有 270 GB 以上可用空间。

模型权重仍留在原来的位置。这里保存索引、运行时、任务、报告和产物。

## 入口

```bat
D:\AI-Studio\studio.cmd diagnose
D:\AI-Studio\studio.cmd gpu-status
D:\AI-Studio\studio.cmd benchmark
D:\AI-Studio\studio.cmd render-sample
```

`diagnose` 会重写 `reports\verification.json` 和 `reports\capability-matrix.md`。工具状态以这两份测量结果为准。

## 目录

| 路径 | 内容 |
| --- | --- |
| `core` | 锁、任务、GPU 租约、探针、样片渲染 |
| `runtimes\py312` | 独立 Python 3.12 环境，缓存也在 D 盘 |
| `mcp-servers\studio_mcp.py` | 只使用标准输入输出的 MCP，不监听网络 |
| `skills` | 本工作站自己的技能 |
| `adapters` | 给另外三端的技能包和草稿配置 |
| `coordination` | 任务和锁 |
| `handoffs` | 三份交接文件和收件箱 |
| `projects\trailer-tech-sample` | 20 秒技术样片 |
| `reports` | 测量、安全、许可证和阶段状态 |

## 已验证样片

`projects\trailer-tech-sample\deliverables\ai-studio-signal-tech-sample.mp4`

20.0 秒，1920×1080，24 fps，H.264，AAC 48 kHz 立体声，画面内带 2.39:1 遮幅。画面来自 Blender 5.2 Workbench，声音是 FFmpeg 程序化低音，不是下载的配乐模型。

## 不要放入这里的内容

账号密钥、Cookie、WorkBuddy 记忆、豆包用户数据、企业文档，以及 `JianyingHubMCP` 里的 `browser-entry.key`。
