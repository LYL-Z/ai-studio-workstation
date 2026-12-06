# MCP 审计

## 数量差

| 来源 | filesystem | playwright | comfy-mcp | 合计 |
| --- | ---: | ---: | ---: | ---: |
| doubao-work 基线报告 | 14 | 25 | 41 | 80 |
| 本轮重新握手 | 16 | 未重测 | 未重测 | — |
| 已保存的工具表长度 | — | 25 | 41 | 若加上本轮的 16，为 82 |

16 与 14 的差来自当前 filesystem 服务器 2.4.2 列出的 `read_text_file`、`read_media_file`、`append_file`、`copy_file` 等条目。不能把 80 或 82 说成“全部工具都调用成功”。

## 本轮状态

| 服务 | 握手 | tools/list | 真实调用 | GUI 加载 |
| --- | --- | --- | --- | --- |
| filesystem | 成功，协议 2025-06-18 | 16 | `list_allowed_directories` 返回两个授权目录 | 未在四个客户端里确认 |
| ai-studio stdio | 第一轮子进程握手成功 | 5 | `studio_gpu_status` 第一轮成功 | 当前 Grok 会话的工具列表没有出现该命名空间 |
| playwright | 未重测 | 保存的列表长度为 25 | 未重测 | 未确认 |
| comfy-mcp | 未重测 | 保存的列表长度为 41 | 未重测 | 未确认 |
| Blender MCP | 未启动 | — | — | — |

Filesystem 只接受命令行传入的 `D:\AI-Studio` 和 `D:\Jensenhuang`。服务是 stdio，没有监听端口。

## 收费工具

`reports\mcp-comfy.json` 里有 `partner_generate`、`emit_partner_workflow`、`download_model`、`auth_login`。本轮增加 `mcp-servers\comfy_guard.py`。向它发送 `partner_generate` 时，返回：

```json
{"code": -32010, "message": "AI-Studio refused partner_generate: paid, partner, or weight-download tool"}
```

拒绝发生在转发给 `comfy-mcp.exe` 之前。现有客户端配置仍指向原来的 exe。要让守卫生效，需把启动命令改成这个代理并重启客户端。本轮没有改 WorkBuddy 或 Codex 的配置文件。
