# HANDOFF：豆包企业工作环境（Jiu'Xiao / 豆包工作）

把这份文件交给豆包工作。遵守企业管理员的可见范围。不要把企业材料写进共享目录，也不要读取个人版豆包的用户数据。

## 当前环境与能力

- 卸载信息：豆包工作 2.39.21。
- 运行镜像：`C:\Users\Lenovo\AppData\Local\DoubaoWork\Application\app\DoubaoWork.exe`。
- 本次没有打开企业管理后台，所以不知道本组织已经批准了哪些插件、技能和 AI 同事。
- 飞书帮助中心说明：插件连接外部系统，技能封装方法；上传技能需要带 YAML 名称和描述的 `SKILL.md`。管理员可以限制可用成员。AI 同事的插件可由推荐插件、企业自建插件、API Key、OAuth 或 CLI 方式接入。
- 2026 年 11 月的豆包工作更新说明写了剪映官方插件、即梦和即梦短剧创作。那是产品公告，不是本企业已经授权的证据。

## 已有共享工具

与个人版相同，使用 `D:\AI-Studio` 里已经测量过的本地工具和 SIGNAL 样片。企业生产若要引用样片，只能引用这条不含客户数据的技术样片。

探针矩阵：`D:\AI-Studio\reports\capability-matrix.md`。

## 专属待安装工具

在企业权限允许时，由豆包工作自己搜索并决定是否连接：

- 剪映
- 即梦
- 即梦短剧创作
- 企业自建插件
- AI 同事技能

已准备、尚未上传的技能：

`D:\AI-Studio\adapters\doubao-enterprise\skill`

不要在未获管理员同意时创建企业级连接器，也不要替组织保存 OAuth 令牌。

## 官方市场搜索名称

- 剪映
- 即梦
- 即梦短剧创作
- 插件
- 技能
- AI 同事

界面入口在公告中的写法是「插件 · 技能 · 伙伴」。若当前版本文案不同，以界面为准。

## 真实来源链接

- https://www.doubao.com/work/docs/zh-cn/articles/351270622204-manage-custom-plugins
- https://www.feishu.cn/hc/zh-CN/articles/446245180262
- https://bytedance.feishuapp.com/app/app_17bcpgp1v96/updates

第三份是豆包工作灵感库的功能更新页，用于核对 2026 年 11 月剪映插件说明。页面内容可能变化。

## 接入配置

```bat
D:\AI-Studio\studio.cmd diagnose
D:\AI-Studio\studio.cmd gpu-status
```

企业插件自己的 Key 或 OAuth 留在豆包工作的管理界面。不要抄到 `D:\AI-Studio`。

## 安装方式

1. 用有权限的账号查看「插件 · 技能 · 伙伴」或管理后台的插件管理。
2. 只连接管理员允许、且不会自动扣费的项。
3. 若允许上传技能，上传 `adapters\doubao-enterprise\skill`。
4. 剪映或即梦显示需要登录或积分时，停下来写进回传，等待人工批准。

## 验证指令

```bat
D:\AI-Studio\studio.cmd diagnose
D:\AI-Studio\studio.cmd task-create --id doubao-enterprise-acceptance --title "Doubao enterprise acceptance"
D:\AI-Studio\studio.cmd task-claim --id doubao-enterprise-acceptance
D:\AI-Studio\studio.cmd task-complete --id doubao-enterprise-acceptance --result-json "{\"client\":\"doubao-enterprise\",\"enterprise_data_copied\":false,\"paid_calls\":0}"
```

## 安全与费用边界

- 企业文档、客户数据、飞书知识库内容不进入共享目录。
- 不导出个人版豆包的聊天或 Cookie。
- 即梦和剪映的积分、会员和赠送额度都不在本次授权内。公告里的赠送积分也不要主动去用。
- 自建插件若能访问外部系统，先确认可用成员范围。
- 不读取 `JianyingHubMCP\browser-entry.key`。

## 已知兼容性问题

- 企业插件可见性由管理员控制。成员账号搜索不到，不等于产品不存在。
- 帮助中心写了 CLI 类插件要管理员执行命令。AI-Studio 的 `studio.cmd` 不需要管理员令牌，但企业客户端未必把任意本地命令当成插件。命令行验收和插件安装是两件事。
- 本地没有找到剪映主程序。官方插件可能仍要求安装或更新客户端。
- 不要把企业 MCP 暴露到公网来迁就 AI-Studio。AI-Studio 保持 stdio。

## 独立验收标准

- 回传明确写出：当前账号看到的插件、被管理员隐藏的项、拒绝执行的付费步骤。
- 验收任务状态为 done。
- `enterprise_data_copied` 为 false，`paid_calls` 为 0。
- 没有修改个人版豆包的配置库。

## 结果回传协议

`D:\AI-Studio\handoffs\inbox\doubao-enterprise-result.json`

```json
{
  "agent": "doubao-enterprise",
  "status": "submitted",
  "summary": "企业账号实际可见的插件和技能，未执行的扣费步骤，命令结果",
  "artifacts": ["D:\\AI-Studio\\reports\\verification.json"],
  "submitted_at": "ISO-8601"
}
```

## Phase II 补充

Qwen Image 2512 已被本机 ComfyUI 列出来，Lightning LoRA 仍然没有。不要为了补 LoRA 或为了剪映成片去消耗企业积分。

ComfyUI 目前由本轮留在 `127.0.0.1:8188`。使用前先申请 `locks\gpu.lock`。企业材料仍然不要写入 `D:\AI-Studio`。审计入口：`reports\PHASE-II-MASTER-REPORT.md`。
