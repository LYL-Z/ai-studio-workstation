# AI-STUDIO / TEASER 001

首支由 **本地 ComfyUI + FFmpeg** 完成的测试预告片。用于验证“分镜 → AI 关键帧 → 字幕 → 配乐 → 剪辑 → 渲染 → 质检”的完整链路。

## 成片

`04-render\ai-studio-teaser-v0.1.mp4`

- 22.0 s / 1920×1080 / 24 fps / 528 帧
- H.264 + AAC 48 kHz，8.72 MB，3.17 Mbps
- -17.2 LUFS，真峰值 -8.5 dBFS，黑帧 0
- 4 条简体中文硬字幕

## 结构

| 目录/文件 | 内容 |
|---|---|
| `01-storyboard\storyboard.md` | 分镜、提示词、声音设计、质检标准 |
| `02-assets\shot-01..03.png` | ComfyUI SDXL 生成的 1344×768 关键帧 |
| `02-assets\subs.srt` | 中文字幕 |
| `02-assets\sdxl_simple.json` | 实际使用的 ComfyUI 工作流 |
| `03-audio\` | 声音设计说明（当前由 FFmpeg 合成，无外部音乐） |
| `04-render\ai-studio-teaser-v0.1.mp4` | 成片 |
| `05-qc\frame-*.png` | 2s / 10s / 18s / 21s 质检帧 |
| `05-qc\contact-sheet.jpg` | 四帧接触表 |
| `05-qc\qc-report.json` | 机器可读质检结果 |
| `render.ps1` | 可复现渲染脚本 |
| `README.md` | 本文件 |

## 生成参数

- ComfyUI 0.30.1，PyTorch 2.12.1+cu130，RTX 5090 Laptop 24 GB
- 模板 `image_sdxl_simple`，模型 `sd_xl_base_1.0.safetensors`
- 1344×768，30 steps，dpmpp_2m / karras，cfg 7
- 首张 25.4 s；三张均成功

prompt_id：

- shot 01：`2595527b-8d44-4d21-af53-ab2d56b64db7`
- shot 02：`0c915d88-7265-4d67-83f8-f22f516bb55f`
- shot 03：`5f1c0998-ff26-4f25-8c46-07deccbb8462`

## 复现

```powershell
# 1. 启动 ComfyUI（如果未启动）
D:\ComfyUI\ComfyUI\.venv\Scripts\python.exe D:\ComfyUI\ComfyUI\main.py --port 8188 --listen 127.0.0.1

# 2. 渲染（必须用 pwsh 7，Windows PowerShell 5.1 会把中文脚本按 ANSI 解码）
pwsh -NoProfile -File D:\AI-Studio\projects\test-trailer\render.ps1
```

## 已修问题

1. `xfade offset=15` 越界导致视频只有 15 s；改为 14，恢复 22 s。
2. 音频首版峰值 -23.6 dBFS；加 `volume=15dB`，到 -17.2 LUFS / -8.5 dBFS。
3. 中文标题乱码：`powershell.exe` 5.1 读取 UTF-8 脚本按 ANSI 解码；改用 `pwsh` 7。
4. ComfyUI `standalone-env` 缺 torch；改用 `ComfyUI\.venv`（torch 2.12.1+cu130）。
5. `comfy-mcp` 工具调用失败：`COMFY_BIN` 未设置；修正后成功。

## 边界

- 未调用付费 API；未使用即梦/剪映额度。
- 关键帧是 AI 生成，不是真实拍摄；运动由 `zoompan` 模拟，不是真视频生成。
- 下一步：用 Qwen Image 2512 或 MiniMax H3 替换 Ken Burns，做真正的运动镜头。
