# 影视生产基准

## 保留的第一轮成片

| 成片 | 来源 | 本轮 |
| --- | --- | --- |
| `test-video\output\workbuddy\trailer-final.mp4` | WorkBuddy，程序化画面 | 文件保留，质检未重跑 |
| `projects\test-trailer\04-render\ai-studio-teaser-v0.1.mp4` | doubao-work，SDXL 静帧加推拉 | 文件保留。它不是视频模型运动镜头 |
| `projects\trailer-tech-sample\deliverables\ai-studio-signal-tech-sample.mp4` | Grok，Blender Workbench | 文件保留 |

## 本轮新增

只有旁白，没有新成片。

- 文件：`projects\phase2-signal\narration.wav`
- 大小：275,350 字节
- 引擎：Windows `System.Speech`
- 文本：`雨还在下。她没有回头。信号已经亮起。`
- 这证明本机中文 TTS 能出 WAV。它不是电影混音，也没有响度终检。

## 未完成的第二代样片

Wan 2.1 1.3B 已在 UNET 列表中，ComfyUI 已在本机端口监听，提交脚本是 `scripts\comfy_generate.py`。本轮没有提交采样，所以不能交付含真实运动镜头的 20–40 秒新片。

音乐模型（ACE-Step、Kokoro）没有安装。不能把第一轮的低频合成写成原创音乐验收。

HyperFrames 渲染、Blender MCP 控制、补帧和超分没有新的运行证据。
