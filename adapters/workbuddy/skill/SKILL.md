---
name: ai-studio-shared-workstation
display_name: AI-Studio 共享工作站
description: 连接本机 D:\AI-Studio 共享工作站，查询已验证工具、认领任务、查看 GPU 租约并回传结果。用户提到 AI-Studio、共享工具、任务交接、GPU 队列或 SIGNAL 技术样片时使用。不调用付费生成，不读取其他账号凭证。
---

# AI-Studio 共享工作站

本技能只调用已经放在本机的命令，不改 WorkBuddy 内部数据库。

## 命令

在 Windows 上执行：

```bat
D:\AI-Studio\studio.cmd diagnose
D:\AI-Studio\studio.cmd gpu-status
D:\AI-Studio\studio.cmd task-create --id workbuddy-acceptance --title "WorkBuddy acceptance"
D:\AI-Studio\studio.cmd task-claim --id workbuddy-acceptance
```

完成后把摘要写入：

`D:\AI-Studio\handoffs\inbox\workbuddy-result.json`

## 不要做

- 不要把 `C:\Users\Lenovo\.workbuddy\memory`、账号目录或连接器凭证复制到 `D:\AI-Studio`。
- 不要为了完成样片去调用付费视频、音乐或配音 API。
- 技能市场里的第三方技能先读源码再启用。目录名不能当成安全结论。
