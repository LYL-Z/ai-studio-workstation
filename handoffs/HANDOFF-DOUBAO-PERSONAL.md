# HANDOFF：豆包个人工作环境

把这份文件交给个人版豆包。不要打开或导出它的 User Data，不要替它改登录态。

## 当前环境与能力

- 卸载信息：豆包 2.37.18，发布者 Beijing Chuntian Zhiyun Technology Co., Ltd.
- 早期进程镜像：`C:\Users\Lenovo\AppData\Local\Doubao\Application\app\Doubao.exe`。
- 稍后的 GPU 进程列表里出现：`D:\电脑管家迁移文件\Doubao\application\app\Doubao.exe`。两处路径都观察到了，本次没有判断哪一个是唯一安装目录。
- 个人版的插件开关无法在不打开浏览器配置的前提下核验。因此不能声称即梦或剪映已经在个人账号里开通。
- 本机另有豆包工作 2.39.21。个人环境不要读取企业客户端的数据。

公开报道在 2026 年 11 月末到 12 月描述了豆包侧的即梦和剪映插件。那是报道，不是这台机器上的开通证明。

## 已有共享工具

`D:\AI-Studio` 已包含可复用的探测命令、科学计算运行时、Blender 到 FFmpeg 的样片链路和任务协议。

样片路径：

`D:\AI-Studio\projects\trailer-tech-sample\deliverables\ai-studio-signal-tech-sample.mp4`

这是本地三维和编码测试，不是即梦成片。可以拿它做剪辑工具的离线验收，但不要把它重新上传到会消耗积分的生成服务。

## 专属待安装工具

由个人版豆包自己在界面中确认，本次没有代装：

- 创意设计相关插件
- 即梦
- 即梦短剧创作
- 剪映
- 本地文件夹或 MCP 类插件，如果个人版界面确实提供

准备好的技能目录，尚未在豆包里上传：

`D:\AI-Studio\adapters\doubao-personal\skill`

## 官方市场搜索名称

在个人版的插件或技能入口搜索：

- 即梦
- 即梦短剧创作
- 剪映
- 创意设计
- 创意视频

如果界面没有插件市场，回传「个人版当前界面没有该入口」，不要改用企业版的后台代替。

## 真实来源链接

- https://www.doubao.com/work/docs/zh-cn/articles/351270622204-manage-custom-plugins
- https://www.feishu.cn/hc/zh-CN/articles/446245180262

上面两篇主要描述豆包工作和 AI 同事。个人版是否使用同一套入口，必须由个人版自己看界面。新闻报道不能当作安装说明：

- https://www.itbear.com.cn/html/2026-12/1606211.html

## 接入配置

```bat
D:\AI-Studio\studio.cmd diagnose
D:\AI-Studio\studio.cmd gpu-status
```

没有需要填写的 Key。不要把豆包登录态写进命令或回传文件。

## 安装方式

1. 在个人版界面查看插件与技能的真实入口。
2. 若支持上传包含 `SKILL.md` 的技能包，上传 `adapters\doubao-personal\skill`。
3. 搜索上一节的名称，只记录看到的按钮状态：未找到、未连接、已连接。
4. 不要点击会消耗积分的生成按钮。

## 验证指令

```bat
D:\AI-Studio\studio.cmd diagnose
D:\AI-Studio\studio.cmd task-create --id doubao-personal-acceptance --title "Doubao personal acceptance"
D:\AI-Studio\studio.cmd task-claim --id doubao-personal-acceptance
D:\AI-Studio\studio.cmd task-complete --id doubao-personal-acceptance --result-json "{\"client\":\"doubao-personal\",\"paid_calls\":0}"
```

另外用播放器打开样片，确认能看到宽银幕黑边和结尾「技术样片」。这一步只读文件。

## 安全与费用边界

- 即梦、Seedream、Seedance、剪映积分都可能扣费或要求会员。用户没有授权消耗。
- 不读取 `C:\Users\Lenovo\AppData\Local\Doubao\User Data`。
- 不把个人聊天记录写入 `D:\AI-Studio`。
- 本地 JianyingHubMCP 目录里有密钥文件。不要读取或复制。

## 已知兼容性问题

- 个人版和企业版是两个程序。个人版看不到企业管理员配置的插件是正常情况。
- 剪映主程序没有在约定路径找到。即使插件页面有剪映，本地专业版客户端仍可能缺失。
- AI-Studio 的 MCP 不监听网络，豆包如果只支持远程 HTTPS MCP，就继续使用 `studio.cmd`，不要把服务公布到公网。

## 独立验收标准

- 回传里区分「界面上看到」「已经连接」「只是文档里写过」。
- `doubao-personal-acceptance` 任务状态为 done。
- 付费调用次数为 0。
- 没有修改企业版数据。

## 结果回传协议

`D:\AI-Studio\handoffs\inbox\doubao-personal-result.json`

```json
{
  "agent": "doubao-personal",
  "status": "submitted",
  "summary": "界面里实际看到的插件，命令退出码，没有调用的付费项",
  "artifacts": ["D:\\AI-Studio\\projects\\trailer-tech-sample\\qc-report.json"],
  "submitted_at": "ISO-8601"
}
```

## Phase II 补充

个人端技能目录现有 94 项，其中 69 个 junction 指向 `C:\Users\Lenovo\.agents\skills`。目录存在不等于技能已调用。

不要把 `projects\phase2-signal\narration.wav` 送去即梦或剪映。那只是本机语音合成。第二代运动镜头还没有生成。共享锁使用 `scripts\studio-lock.ps1`。审计入口：`reports\PHASE-II-MASTER-REPORT.md`。
