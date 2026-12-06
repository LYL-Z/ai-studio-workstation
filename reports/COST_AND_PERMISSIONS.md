# 费用与权限边界清单

## 已发生的费用

**无。** 本次未调用任何收费 API、未消耗生成额度、未购买服务。所有下载均为公开免费开源仓库或 PyPI/npm 包。

## 已使用但无需授权的本地资源

- RTX 5090 GPU（本地推理/编码）
- FFmpeg 8.1.1（GPLv3 构建，可执行NVENC）
- 本机字体 Noto Sans SC
- Git / Node / Python / npm / pip

## 明确未启用（需用户单独决策）

| 项目 | 性质 | 风险/成本 | 当前状态 |
|---|---|---|---|
| `comfy-mcp` 的 `partner_generate` / `run_workflow` 付费模板 | Comfy credits 按调用扣费 | 真实扣费 | 未调用 |
| Blender MCP 的 Meshy / Tripo / Hyper3D / World Labs / fal.ai 生成器 | 收费 API，需 API Key | 真实扣费 + 凭证 | 未配置 |
| 即梦 / 即梦短剧 / 剪映云端生成 | 订阅额度或按次 | 消耗账号额度 | 未调用 |
| infimind-video-generation | 积分扣费 | 需 `dryRun` + 单独授权 | 未安装/未调用 |
| Remotion 商用许可 | 许可授权 | 法律合规 | 未使用 |
| SkillHub SkillPay | 按调用计费 | 真实扣费 | 未启用 |
| Supabase / CloudBase 云服务 | 可能有免费额度 | 账号授权 | 已有连接器但未用于本任务 |
| GitHub 连接器 | auth-required | 需用户授权 | 未重连 |

## 建议的授权流程（若后续需要）

1. 先展示 `dryRun` / 预估额度 / 模型版本。
2. 由林哥在**当前对话**明确给出对该次扣费的肯定答复。
3. 参数变更（模型、时长、数量、素材）必须重新预检与重新授权。
4. 凭证不进对话、不写工作站文件、不进 Git。

## 安全边界

- 未关闭系统安全机制（Defender / Smart App Control / 防火墙）。
- 未安装来源不明的可执行文件；所有安装来自 npm 官方源、PyPI、GitHub 公开仓库。
- 未修改 `D:\The Memory`、`D:\HALOFLUX`、`D:\ArmorBreak*` 等既有重要项目。
- 未向任何远端 push Git。
