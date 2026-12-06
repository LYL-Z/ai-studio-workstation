---
name: ai-studio-shared-workstation
description: 使用本机 D:\AI-Studio 共享工作站，并在不消耗即梦或剪映积分的前提下核验本机工具。用户提到 AI-Studio、共享生产环境、工具验收或四端交接时使用。
---

# AI-Studio 接入（豆包个人环境）

共享目录：`D:\AI-Studio`。

先运行：

```bat
D:\AI-Studio\studio.cmd diagnose
D:\AI-Studio\studio.cmd gpu-status
```

然后只汇报你自己界面里真实能看到的插件和技能。不要假设企业环境的插件在个人环境里已经开通。

## 费用

即梦、剪映、Seedance、Seedream 以及其他按积分或会员计费的生成，在用户明确同意之前不要调用。

## 回传

写入 `D:\AI-Studio\handoffs\inbox\doubao-personal-result.json`。不要把个人账号令牌写进这个文件。
