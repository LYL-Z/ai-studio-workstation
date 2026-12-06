# HANDOFF：WorkBuddy

把这份文件交给本机正在运行的 WorkBuddy 5.12.3。不要修改它的内部数据库。先读技能和命令，再在界面里自行安装。

## 当前环境与能力

- 安装记录：WorkBuddy 5.12.2，以及 WorkBuddy AI 5.11.7。正在运行的主程序是 `C:\Users\Lenovo\AppData\Local\Programs\WorkBuddy\versions\5.12.3\WorkBuddy-app.exe`。
- 用户目录：`C:\Users\Lenovo\.workbuddy`。其中有 `skills`、`mcp`、`connectors`、`plugins`、`memory`。
- 已看到的本地技能目录包括：`high-quality-video-generation`、`chinese-novelist`、`webnovel-writer-methodology`、`canvas-design（视觉设计）`、`cloudflare`、`editaplot`、`prompt-alchemist`。完整目录以该文件夹当时的列表为准。
- `claude-ban-clean` 也在技能目录中。AI-Studio 没有读取或启用它。接入共享工作站之前先审源码。
- 电脑操作插件进程曾在运行：`workbuddy-computer-use` 1.2.381.cc2019c1。本次没有驱动桌面。
- 本地 MCP 脚本存在：`mcp\engineering_desktop_server.py`、`mcp\math_modeling_server.py`。本次没有代为启动。
- 官方界面入口是「专家·技能·连接器」。技能页有推荐、SkillHub、套件，也支持上传和创建。连接器有官方服务和自定义 MCP。一个连接器在官方开放平台形态里不要把 MCP 和 CLI 混成一个包。

这些是磁盘和进程观察，加上官方文档。不是 WorkBuddy 已经成功调用 AI-Studio 的证据。

## 已有共享工具

工作站根目录：`D:\AI-Studio`。

已在本机探针中标成 VERIFIED 的包括 FFmpeg、Blender 5.2.2、Ollama API 列表、Git、GitHub CLI、Node、npm、uv、Rust、Docker、NVIDIA 驱动查询、科学计算运行时、任务锁和 stdio MCP。细节见 `D:\AI-Studio\reports\capability-matrix.md`。

20 秒样片：

`D:\AI-Studio\projects\trailer-tech-sample\deliverables\ai-studio-signal-tech-sample.mp4`

## 专属待安装工具

1. 上传 `D:\AI-Studio\adapters\workbuddy\skill`。这是准备好的技能目录，还没有在 WorkBuddy 界面里点过安装。
2. 连接器草稿在 `D:\AI-Studio\adapters\workbuddy\connector`。它没有经过官方校验器，不要直接上架。
3. 市场里可自行寻找、但本次没有代装的名称：视频制作、内容创作、桌面自动化。安装前读权限和脚本。
4. 不要为了这条链路再装一套 FFmpeg 或 Python 到 C 盘。

## 官方市场搜索名称

- AI-Studio 共享工作站
- 视频制作
- 高质量视频生成
- SkillHub
- 连接器
- MCP

## 真实来源链接

- https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market
- https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Connector
- https://open.workbuddy.cn/docs/connector
- https://skillhub.cn
- https://skillhub.cn/skills/indiv-captain/build-workbuddy-connector

第三方 SkillHub 页面是社区说明，不是腾讯官方保证。

## 接入配置

命令行直接调用，不需要 API Key：

```bat
D:\AI-Studio\studio.cmd diagnose
D:\AI-Studio\studio.cmd gpu-status
```

技能正文：`D:\AI-Studio\adapters\workbuddy\skill\SKILL.md`。

协作规则：`D:\AI-Studio\coordination\PROTOCOL.md`。

## 安装方式

1. 打开「专家·技能·连接器」，进入技能。
2. 选择上传技能，指定 `D:\AI-Studio\adapters\workbuddy\skill`。
3. 用下面的验证命令在 WorkBuddy 终端里运行。
4. 连接器先阅读草稿 README。只有官方校验器报告 0 个失败后，才考虑安装。

## 验证指令

```bat
D:\AI-Studio\studio.cmd diagnose
D:\AI-Studio\studio.cmd task-create --id workbuddy-acceptance --title "WorkBuddy acceptance"
D:\AI-Studio\studio.cmd task-claim --id workbuddy-acceptance
D:\AI-Studio\studio.cmd task-complete --id workbuddy-acceptance --result-json "{\"client\":\"workbuddy\",\"diagnose\":true}"
```

通过标准：`diagnose` 退出码为 0，并且 `coordination\tasks\workbuddy-acceptance.json` 的状态变成 `done`。

## 安全与费用边界

- 不把 `.workbuddy\memory`、连接器令牌或账号目录复制到 `D:\AI-Studio`。
- 不调用会扣积分或自动续费的生成接口。
- 第三方技能可能收集输入并外传。官方文档要求安装前检查来源和权限。
- 电脑操作插件已经存在。没有明确任务时不要用它点击其他客户端的设置库。

## 已知兼容性问题

- WorkBuddy 的 Skill、连接器和 MCP 包格式与 Cursor MCP 的 `mcp.json` 不相同。不要把 `D:\AI-Studio\.cursor\mcp.json` 原样当成 WorkBuddy 连接器。
- 连接器文档要求远程 MCP 使用 HTTPS。AI-Studio 的 MCP 是本机 stdio，适合由 CLI 调用，不适合暴露到公网。
- 注册表里同时能看到 5.11 和 5.12 安装项。以正在运行的 5.12.3 为准。

## 独立验收标准

- 技能能在已安装列表里看到。
- 三条验证命令由 WorkBuddy 自己的终端跑通，而不是复述本文。
- 回传文件存在，且不含密钥。
- 若界面拒绝上传，回传里写明界面原文，不要改 AI-Studio 之外的数据库来绕过。

## 结果回传协议

写入 `D:\AI-Studio\handoffs\inbox\workbuddy-result.json`：

```json
{
  "agent": "workbuddy",
  "status": "submitted",
  "summary": "技能是否上传成功，三条命令的退出码，被拒绝的步骤",
  "artifacts": ["D:\\AI-Studio\\reports\\verification.json"],
  "submitted_at": "ISO-8601"
}
```

## Phase II 补充

权威 GPU 锁改为 `D:\AI-Studio\locks\gpu.lock`，命令是 `scripts\studio-lock.ps1`。不要再写 `.locks\__gpu__.lock`。

本轮没有重启 WorkBuddy，因此不能声称新的 MCP 命名空间已经出现。若要挡住合作方扣费工具，把 comfy 启动命令改成 `python D:\AI-Studio\mcp-servers\comfy_guard.py` 之前，先备份现有 `mcp.json`。

审计入口：`reports\PHASE-II-MASTER-REPORT.md`。
