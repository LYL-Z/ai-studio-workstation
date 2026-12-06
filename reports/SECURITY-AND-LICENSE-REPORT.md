# 安全与许可证

本轮没有付费 API 调用，没有下载新权重，没有读取凭证，没有把 MCP 绑到公网。

## 许可证

| 对象 | 结论 |
| --- | --- |
| caption-styling、audio-ducking、pacing | 技能正文自述 CC-BY-4.0，脚本 Apache-2.0。已在共享源里 |
| comfy-mcp 0.11.0 | 既有安装。AGPL-3.0-or-later 或商业许可。本轮只加了本地拒绝代理，没有再分发 |
| filesystem server | 本轮握手报告的服务器版本 2.4.2，包路径在 `D:\AI-Studio\mcp\node_modules` |
| FFmpeg / Blender | 仍是原先的 GPL 构建，没有更换 |
| Qwen、Wan、SDXL、FLUX 权重 | 只在本机推理路径上登记。商业使用前要单独看各模型许可证。本轮没有再分发 |

## 控制

- Filesystem 的允许目录由启动参数限定，调用结果与参数一致。
- `comfy_guard.py` 拒绝 `partner_generate`、`emit_partner_workflow`、`list_partner_models`、`partner_model_schema`、`download`、`download_model`、`auth_login`。
- `run_workflow` 仍会转发。本地图如果被人改成合作方节点，守卫挡不住。这是剩余缺口。
- 技能源里上述三串风险检索为 0。不把这个结果写成“173 个技能已安全”。

## 隔离

没有打开豆包 User Data、WorkBuddy memory 或 JianyingHub 的密钥文件。WorkBuddy 的 `mcp.json` 没有改。高质量视频技能是 WorkBuddy 目录里的普通文件夹，本轮只在文末追加降级说明。
