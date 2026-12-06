# 磁盘

| 盘 | 本轮实测可用 |
| --- | ---: |
| C: | 12.0 GB |
| D: | 271.8 GB |

C 盘仍然不能再放大缓存。本轮新文件写在 `D:\AI-Studio`。ComfyUI 日志在 `D:\AI-Studio\logs\comfy-phase2.err`。模型仍在 `D:\AI_Models` 与 `D:\Jiuxiao-Lab\Models`，没有复制。

没有清理个人目录、系统目录或正在使用的 junction。`extra_model_paths.yaml` 的修改可回滚：把 `registry\backups\extra_model_paths.yaml.before-phase2` 拷回 `D:\ComfyUI\ComfyUI\extra_model_paths.yaml` 后重启 ComfyUI。

npm 的 filesystem 包已经在 `D:\AI-Studio\mcp\node_modules`。没有新的 Playwright 浏览器下载。
