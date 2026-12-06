# 跨 Agent 任务交接与冲突治理协议 v1

## 1. 身份

每个写入方必须声明唯一 `agent_id`，建议格式：

```
workbuddy | grok-build | doubao-personal | doubao-work | <其他>
```

## 2. 任务认领

写入 `D:\AI-Studio\.claims\<task-id>.json`：

```json
{
  "task_id": "trailer-001-storyboard",
  "agent_id": "workbuddy",
  "claimed_at": "2026-12-05T22:50:00Z",
  "expires_at": "2026-12-06T00:50:00Z",
  "scope": ["test-video/storyboard.json"],
  "status": "in_progress"
}
```

规则：

1. 认领文件不存在或已过期，才可认领。
2. 完成后把 `status` 改为 `done`，并写入 `result_path`。
3. 禁止删除他人的认领文件；过期认领由 `scripts/claim.py` 自动判定。

## 3. 文件锁

唯一实现是 `scripts/studio-lock.ps1`，锁文件在 `D:\AI-Studio\locks\<resource>.lock`。

GPU 资源名固定为 `gpu`。`.locks\`、`coordination\locks\` 和 `core` 里的另一套 GPU 锁不再作为权威；Grok 的 `gpu_queue.py` 已改为调用这个脚本。

进程退出不会释放租约。非持有者调用 `release` 会被拒绝。过期后其他 Agent 才能 `acquire`。紧急情况才使用 `force-release`。

写入共享产物前调用 `Test-StudioLockHeld -Resource gpu -Agent <自己的 id>`。过期持有者不得继续写。

## 4. 输出隔离

固定模板：

```
test-video/output/<agent_id>/<task-id>/
```

任何 Agent 不得写入 `test-video/output/<其他 agent_id>/`。

## 5. GPU 仲裁

本机只有一块 RTX 5090（24 GB）。规则：

1. 显存占用超过 18 GB 时，新任务禁止启动扩散模型推理。
2. ComfyUI 推理与本地 LLM 不得同时满载；由持有 GPU 锁的一方独占。
3. FFmpeg 使用 NVENC 编码不申请 GPU 锁（显存占用低），但需记录到日志。
4. GPU 锁文件：`locks/gpu.lock`。用 `scripts/studio-lock.ps1 -Resource gpu` 申请、续约和释放。

## 6. Git 纪律

- 每完成一个可验证阶段提交一次本地 commit。
- commit message 前缀：`[ai-studio] <agent_id>: <动作>`。
- **不自动 push 远端**。
- 大模型权重、缓存、日志不入库。

## 7. 违规处理

发现越界写入：保留原文件，另存 `reports/CONFLICT_<timestamp>.md` 记录路径、时间与 agent_id，不静默覆盖。
