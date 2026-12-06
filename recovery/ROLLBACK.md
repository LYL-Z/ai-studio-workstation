# 恢复

工作站的可删除部分由 `scripts\rollback.ps1` 处理。先运行不带 `-Apply` 的干跑。

样片可以再生成：帧脚本在 `projects\trailer-tech-sample\blender\render_signal.py`，合成入口是 `studio.cmd render-sample`。重跑会占用 GPU 数分钟以内，具体取决于当时的显存占用。

以下内容不在回滚范围内，因为它们在建站前就已经存在：

- `D:\Ollama`
- `D:\视频大模型`
- `D:\ComfyUI`
- `D:\LM`
- Blender 5.2 安装目录
- 四个 Agent 自己的用户目录

如果只是探针结果过期，运行 `studio.cmd diagnose`，不要删除工作站。
