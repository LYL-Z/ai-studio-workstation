---
name: deterministic-video-pipeline
description: 当高质量视频技能依赖的 skill-auto-router、ppt-narrated-video、deai-promax 或 infimind-video-generation 不存在时，改用本机 FFmpeg、Blender 和已验证的 ComfyUI 工作流。不调用付费生成接口。
---

# 本地确定性视频管线

这条管线替代缺失的外部技能，不假装那些技能已经安装。

## 可用命令

```bat
D:\AI-Studio\studio.cmd gpu-status
D:\AI-Studio\scripts\qc_film.py
```

已验证的成片和质检留在：

- `test-video\output\workbuddy\trailer-final.mp4`
- `projects\test-trailer\04-render\ai-studio-teaser-v0.1.mp4`
- `projects\trailer-tech-sample\deliverables\ai-studio-signal-tech-sample.mp4`

Wan 2.1 只在 `D:\AI_Models` 的权重齐全、ComfyUI 本地端口可用、并且 `locks\gpu.lock` 由当前 Agent 持有时提交。提交脚本是 `scripts\comfy_generate.py`。

## 禁止

- 不调用 skill-auto-router、SkillPay、即梦、剪映积分或 Comfy partner API。
- 不把正弦波低频写成原创音乐验收。
- 不把静态图缩放写成视频模型结果。
