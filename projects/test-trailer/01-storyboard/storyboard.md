# AI-STUDIO / TEASER 001 — 分镜与制作单

## 目标
用完全本地的工具链，验证“分镜 → 关键帧生成 → 字幕 → 配乐 → 剪辑 → 渲染 → 质检”的完整电影级预告片流程。成片 22 秒，1920×1080，24fps，H.264 + AAC。

## 约束
- 图像生成：本地 ComfyUI 0.30.1 + SDXL 1.0（`image_sdxl_simple` 模板），RTX 5090 Laptop 24GB，30 steps，dpmpp_2m / karras。
- 不调用任何付费 API，不消耗云端生成额度。
- 剪辑与声音：FFmpeg 8.1.1，本地合成。
- 所有素材、脚本、质检记录保存在本目录，可复现。

## 镜头表

| # | 时间 | 画面 | 运镜 | 屏幕文字 | 声音 |
|---|---|---|---|---|---|
| 1 | 0.0–8.0s | 深夜高科技工作室，弧形多屏亮起节点图，机箱透出青绿与琥珀光 | 缓慢推近 | “四套 AGENT / 一个共享工作站” | 低频 drone 渐入 |
| 2 | 8.0–16.0s | 旗舰显卡微距，三风扇、金属装甲、青绿与琥珀轮廓光 | 轻微横移 + 推近 | “RTX 5090 · 24GB / LOCAL-FIRST PIPELINE” | drone 持续，轻微脉冲 |
| 3 | 16.0–22.0s | 抽象 Agent 网络，发光节点与半透明技能卡悬浮 | 缓慢拉远 | “SKILLS · MCP · CLI” → “AI-STUDIO” | 收束、3 秒淡出 |

转场：1 秒交叉溶解；整体加轻微暗角与对比度，保持干净的电影感。

## 生成提示词（已实际执行）
1. `cinematic wide shot of a dark high-tech studio at night, a curved ultrawide monitor glowing with a holographic node graph, an open computer case with a massive graphics card emitting teal and amber light, volumetric haze, reflective desk, film still, anamorphic lens, ultra detailed, moody, 35mm, high contrast`
2. `extreme macro close-up of a flagship graphics card inside a dark computer case, three large fans with subtle teal LED glow, brushed metal shroud, amber rim light, shallow depth of field, dust particles in volumetric light, cinematic product photography, ultra detailed, 35mm, high contrast`
3. `abstract cinematic visualization of a distributed AI agent network, glowing teal and amber nodes connected by thin light lines, floating translucent skill cards in dark space, depth of field, volumetric fog, elegant minimal composition, high-end motion design still, 35mm, ultra detailed`

负向提示词：`text, watermark, logo, lowres, blurry, deformed, extra limbs, people, cartoon, oversaturated`

## 声音设计
- 55 Hz 低频底噪 + 110 Hz 轻微颤动 + 棕噪声低通气声。
- 2 秒淡入、19 秒开始 3 秒淡出，alimiter 限制峰值。

## 质检标准
- 容器/编码：MP4 / H.264 / AAC。
- 分辨率 1920×1080，帧率 24fps，时长 22.0s ±0.2s。
- 响度：峰值 ≤ -1 dBFS；无削波。
- 画面：3 个镜头均无闪烁、无字幕遮挡主体；转场无黑帧。
- 字幕：简体中文可读，底部安全区内。

## 复现
```powershell
cd D:\AI-Studio\projects\test-trailer
powershell -ExecutionPolicy Bypass -File .\render.ps1
```
