# R02 Recovery State

恢复时间：2026-12-06 07:30（本地）  
生产基线：本地 `D:\AI-Studio\projects\jensen-huang\R02`，未使用 GitHub 旧快照覆盖。

## 实际中断位置

公开方式读取原会话链接返回 404，未尝试绕过访问控制。用户提供的会话截图与本地文件相互印证：最后一轮 `TIMING-R1` 已写入主时间线，扩展窗 ASR、10 条 DX、三分轨和混音已在 07:11–07:13 落盘；旧画面于 07:08 完成，早于上述修订。恢复点为：**最终时间线/声音已经初步同步，字幕、最新画面、合成成片与最终 QC 尚未完成。**

恢复前快照：`qc/recovery-snapshot-20261206-073022/`。未终止任何进程；核验时无 R02/FFmpeg 渲染进程运行。

## 状态分类

| 分类 | 实际成果 | 处置 |
|---|---|---|
| 已完成且可复用 | 38 镜头、七章结构；`r02-timeline.json` 为 170 秒、24fps、4080 帧；10 条同源 AV-02 选择及扩展窗 ASR；真实文件页、授权图片、四组母题 | 保留并继续作为创作基线 |
| 已完成且可复用 | `DX.wav`、`FX.wav`、`MX.wav`、预母带与混音均为 48kHz 双声道、170 秒；混音报告实测约 -16.18 LUFS、-0.99 dBTP | 仅对下述对白边界修复后重建；最终编码后重新测量 |
| 已完成但版本过旧 | `JENSEN-HUANG-R02-CLEAN-V1.mp4`：H.264、1920×1080、24fps、4080 帧、170 秒，无音轨；生成时间早于 TIMING-R1 音频/文档 | 保留作旧版，不冒充最终修订；另输出新文件 |
| 已完成但版本过旧 | 06:53 故事板；其中 S016 仍显示旧可编程管线表述，主时间线已改为 Hardware Transform & Lighting | 重新生成最新故事板 |
| 部分完成 | OTIO、EDIT-SCRIPT、SHOT-LIST、资产与权利表已于 07:13 生成 | 最后对白微调后重新生成并回读 |
| 尚未执行 | 根目录 `subtitles/` 为空；无英文/中文 SRT 或 ASS | 由最新主时间线生成 |
| 尚未执行 | 无带最终混音的导演粗剪 MP4、中文字幕审查版、低码率代理 | 最新画面渲染后合成 |
| 尚未执行 | 最终技术 QC、艺术自审、事实权利 QC、AI 使用报告、修订日志、交接与审查包 | 成片后实测填写 |

## 恢复复核发现的需要修复项

1. 官方 Warner 逐字稿确认开场为 “I have the guidance and I rely on many people, but ultimately, yes.”；旧 ASR 漏掉 `many` 和 `yes`，字幕不得照抄。
2. 官方 Warren 逐字稿确认结尾问句为 “So who's telling the truth – you or Donald Trump?”，回答为 “In a statement made by them, it is their assessment.”；不采用 ASR 的 “You are Donald Trump”。
3. `early-cofounding.wav` 在 “33 years ago” 后切断，实际原声及既有文字记录继续为 “here in the United States.”。将 DX06 从 5.80 秒扩至 6.90 秒；38.20 秒起播时仍在 S008 的 46.00 秒终点内，无需改变章节或总时长。
4. DX10 旧 13.43 秒窗口包含下一句的 `The`。最终混音在 13.13 秒处结束该事件，保留完整规则责任句，不带入下一句；S035 画面及 163.48 秒静默点不变。
5. AlexNet 主时间线已为 120 万训练图像、6000 万参数；GeForce 256 已为硬件 Transform & Lighting；DGX/GB200 资产标识保持分离。

## 环境

- GPU：NVIDIA GeForce RTX 5090 Laptop GPU；核验时显存约 9224/24463 MiB。
- D 盘剩余约 254 GiB，可继续渲染。
- 原链接不可读不影响本地恢复；本地实际文件优先于进度声明。
