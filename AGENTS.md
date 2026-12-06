# AGENTS.md — AI-STUDIO 入口规则

本文件是入口，不重复协议。权威协议：`protocol\TASK_HANDOFF.md`。任何 Agent（豆包工作、豆包个人端、WorkBuddy、Grok Build、Codex、Claude、Cursor）进入本目录，先读这三份：

1. `README.md`
2. `protocol\TASK_HANDOFF.md`
3. `registry\agents-inventory-doubao-work.md`

## 写入前

1. 用 `scripts\claim.py claim <task-id> <agent-id> <hours> <scope...>` 认领任务；不要手工编辑 `.claims`。
2. 用 `scripts\studio-lock.ps1 -Resource gpu -Agent <agent> -Action acquire -TtlMinutes <n> -Purpose "<purpose>"` 申请 GPU 锁；ComfyUI/Blender/扩散推理前必须持有。
3. 只写自己任务范围内的文件；输出隔离到 `test-video\output\<agent>\<task>\` 或任务目录的 `outbox\`。不覆盖他人产物。
4. 不修改其他 Agent 的配置、技能、会话、日志；需要变更时先写提案。

## 运行中

1. 先跑 `scripts\mcp_probe.py` 或 `scripts\studio.ps1` 的体检，确认端口、显存、MCP 状态。
2. 技能共享用 `scripts\link-store-skills.ps1 -Profile video -Agent workbuddy,grok,claude,codex`；不要手工复制分叉版本。
3. 大模型下载、付费 API、账号授权、云渲染：先写 `outbox\approval-request.md`，等用户明确同意。
4. 不读取、不输出 `.env`、auth、token、cookie、账号凭证；日志里出现密钥用 `***`。

## 完成后

1. 写 `outbox\result.md`：目标、输入、命令、产物、验证、失败原因、下一步。
2. 用 `scripts\claim.py release <task-id> <agent-id>` 释放认领。
3. 用 `scripts\studio-lock.ps1 -Resource gpu -Agent <agent> -Action release` 释放 GPU 锁。
4. 需要交接时写 `outbox\handoff.md`；不要只留口头说明。

## 真实性

- “已安装”只指文件存在；“已连接”只指完成握手 + `tools/list`；“可用”只指完成一次真实工具调用。
- 没有证据的结论标 `【未验证】`；推断标 `【推断】`。
- 不伪造安装、调用、生成、质检结果。
