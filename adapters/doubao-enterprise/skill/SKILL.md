---
name: ai-studio-shared-workstation
description: 在企业权限允许时连接 D:\AI-Studio 共享工作站。用于工具验收、任务交接和本地样片检查。不导出企业数据，不消耗即梦或剪映积分，除非管理员已经批准。
---

# AI-Studio 接入（豆包企业环境）

共享目录只接收明确允许公开到这台电脑四个 Agent 之间的工程文件。企业文档、客户数据、飞书私有知识和账号凭证不要复制进去。

## 命令

```bat
D:\AI-Studio\studio.cmd diagnose
D:\AI-Studio\studio.cmd gpu-status
```

插件和技能是否可见，以你当前企业管理员配置为准。搜索「剪映」「即梦」「即梦短剧创作」后，把看到的状态写进回传文件，不要把帮助中心的介绍写成已经开通。

## 回传

`D:\AI-Studio\handoffs\inbox\doubao-enterprise-result.json`

回传里只写能力状态、产物路径和阻塞原因。
