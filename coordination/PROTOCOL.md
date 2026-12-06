# 多 Agent 协作协议

四个 Agent 不需要互相调用。协作单位是 `D:\AI-Studio\coordination` 里的任务文件和锁。

## 角色

| Agent | 默认职责 | 不是能力上限 |
| --- | --- | --- |
| grok-build | 架构、工具、集成、交叉审查 | 也可以做研究、写作和视觉验证 |
| workbuddy | 技能、连接器、桌面侧执行 | 也可以调用共享 CLI |
| doubao-personal | 创意探索和视觉方案 | 也可以做本地验收 |
| doubao-enterprise | 企业权限内的内容生产 | 不能带出企业私有数据 |

默认职责用来避免重复劳动，不表示其他 Agent 缺少基础能力。

## 任务文件

路径：`coordination\tasks\<id>.json`

状态只有 `open`、`claimed`、`done`、`failed`。

认领时会创建 `coordination\locks\task-<id>.lock`。锁有过期时间。过期后另一个 Agent 可以接上。未过期且所有者不同，认领会失败。

依赖未完成时不能认领。完成任务的 Agent 必须是当前所有者。

## GPU

同一时刻只允许一个 AI-Studio GPU 租约，记录在 `coordination\locks\gpu.lock`。

租约不能取消别人的进程。空闲显存低于申请值时，命令直接拒绝。桌面、浏览器和壁纸引擎已经占用的显存要算进去。

19 GB 以上的本地权重，在空闲显存没有达到 `scripts\ollama_smoke.py` 要求的 20000 MB 之前不要加载。

## 交接

每个 Agent 把结果写到：

`handoffs\inbox\<agent>-result.json`

```json
{
  "agent": "workbuddy",
  "status": "submitted",
  "summary": "做了什么，哪一项被验证，哪一项被阻塞",
  "artifacts": ["D:\\AI-Studio\\reports\\verification.json"],
  "submitted_at": "ISO-8601"
}
```

摘要里不要放密钥、Cookie、对话记忆或企业文档摘录。

## 冲突

- 同一个产物路径只能有一个认领者。
- 不要为了同一段样片重复调用生成服务。
- 审查者只读产物和报告，不在审查期间覆盖渲染帧。
- 失败后把任务标成 `failed`，写明日志路径，再决定是否重试。

## 已经验证的部分

2026-12-06 的本机探针验证了任务创建、认领、完成和锁释放。GPU 状态读取也通过了 stdio MCP。这不表示另外三个客户端已经执行过协议。
