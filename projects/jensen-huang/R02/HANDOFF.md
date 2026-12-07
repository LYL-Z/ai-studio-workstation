# HANDOFF — JENSEN HUANG / 黄仁勋 R02

## 当前交付状态

**TIMING-R3 本地导演粗剪已完成。** 最终主时间线为 `timeline/r02-timeline.json`，四个审查/交付 MP4、无硬字幕版、低码率代理、五条 WAV、双语字幕、OTIO、QC 与审查包均由该版本产出。

- 170.000 秒；24fps；4080 帧；38 镜头；七章。
- 1920×1080 容器，1920×804 有效画面；H.264 High / yuv420p。
- 主成片、中文版、无硬字幕版：AAC-LC、48kHz、双声道；代理为 960×540。
- 22 组英文和中文字幕；OTIO 为 38 个视频 clip、3 条音频轨、22 条字幕 metadata cue。
- 最终英文主成片实测约 −16.18 LUFS、−0.96 dBTP、LRA 8.30；双声道 AAC 解码样本峰值约 −0.993 dBFS，满幅样本数为 0。
- `TECHNICAL-QC.json` 状态为 `PASS_LOCAL_DIRECTOR_ASSEMBLY_TECHNICAL_QC`；没有非计划黑场或冻结候选。
- 实际资产 44 项，事实/权利自动核验 18 项均通过；**全部权利仍为 PENDING，仅限本地导演审查，不得公开发布。**

## 首先打开

1. 快速观看：`deliverables/JENSEN-HUANG-R02-REVIEW-PROXY-V1.mp4`。
2. 英文导演粗剪：`deliverables/JENSEN-HUANG-R02-DIRECTORS-ASSEMBLY-V1.mp4`。
3. 中文字幕审查：`deliverables/JENSEN-HUANG-R02-ZH-REVIEW-V1.mp4`。
4. 无硬字幕、带最终混音：`deliverables/JENSEN-HUANG-R02-NO-SUBS-V1.mp4`。
5. 纯画面、无声音：`deliverables/JENSEN-HUANG-R02-CLEAN-TIMING-R3.mp4`。
6. 总导演轻量审查包：`CHATGPT-R02-REVIEW-PACK.zip`；完整文件哈希见 `MANIFEST.sha256`。

“无硬字幕”仅表示没有烧录 DX 对白字幕；画面内既有档案文字、日期卡、产品标签和片名仍保留。

## 可编辑工程与声音

- 主时间线：`timeline/r02-timeline.json`。
- OTIO：`timeline.otio`。
- 剪辑脚本与镜头表：`EDIT-SCRIPT.csv`、`SHOT-LIST.csv`。
- 逐秒台本：`TRAILER-BEATS-170S.md`。
- 字幕证据：`SUBTITLE-EVIDENCE.csv`；字幕位于 `subtitles/`。
- DX/FX/MX：`deliverables/audio/DX.wav`、`FX.wav`、`MX.wav`。
- 预母带和最终 WAV：`deliverables/audio/JENSEN-HUANG-R02-PREMASTER-V1.wav`、`JENSEN-HUANG-R02-MIX-V1.wav`。
- 资产、引文和权利：`ASSET-MANIFEST.csv`、`QUOTE-AND-CLAIM-MAP.csv`、`RIGHTS-CLEARANCE.csv`。

## 断点恢复与版本边界

恢复前文件保存在 `qc/recovery-snapshot-20261206-073022/`，恢复分类见 `R02-RECOVERY-STATE.md`。旧 TIMING-R1 分轨位于 `deliverables/audio/archive/TIMING-R1/`。R2 四个候选 MP4 及其 QC 位于 `deliverables/archive/TIMING-R2-PRE-VISUAL-FIX/`；R2 clean 画面也保留。它们都不是最终交付版。

R3 只将 S008 的 192 帧替换为同场 1280×720 高清原照片，并重新构图；其余 37 个镜头、全部声音、22 组字幕和总长度不变。具体差异见 `REVISION-LOG.md` 与 `ARTISTIC-SELF-REVIEW.md`。

## 环境与复现命令

使用原工程 Python：`D:\AI-Studio\r02-venv\Scripts\python.exe`。不要使用缺少 NumPy 的默认沙箱 Python。FFmpeg/FFprobe 使用本机 PATH 中已有版本；无需重新下载模型或素材。

在 PowerShell 中，从当前已保存工程重新生成文档、画面和交付版的顺序如下。**这些命令会覆盖生成物；执行前先复制整个 R02 或至少归档 `deliverables/`，日常审查无需重跑。**

```powershell
$r = 'D:\AI-Studio\projects\jensen-huang\R02'
$py = 'D:\AI-Studio\r02-venv\Scripts\python.exe'
& $py "$r\scripts\prepare_master_media.py"
& $py "$r\scripts\build_sound.py"
& $py "$r\scripts\generate_subtitles.py"
& $py "$r\scripts\generate_timeline_documents.py"
& $py "$r\scripts\render_master.py" --render --out "$r\deliverables\JENSEN-HUANG-R02-CLEAN-TIMING-R3.mp4"
& $py "$r\scripts\assemble_deliverables.py" --overwrite
& $py "$r\scripts\qc_master.py"
& $py "$r\scripts\analyze_final_audio.py"
& $py "$r\scripts\verify_factual_rights.py"
```

重新编码后必须实际查看 `qc/FINAL-SHOT-CONTACT-SHEET.jpg`、双语字幕联系表和任何新增检测候选。只有确认黑场/冻结仍全部属于计划内卡片、文件页、停顿或片名后，才运行：

```powershell
& $py "$r\scripts\finalize_qc.py"
& $py "$r\scripts\package_review.py"
```

`finalize_qc.py` 的人工分类只适用于当前 TIMING-R3 结构；若改动镜头类型、时间或声音，必须重新审查，不可直接继承通过状态。`revise_timing_v1.py` 是本次 R3 修订的历史入口，保留用于审计，不是日常重建命令。

只重渲染一个镜头的现有能力示例：

```powershell
& $py "$r\scripts\render_master.py" --render --shot-id S008 --out "$r\qc\S008-REBUILD.mp4"
```

单镜头 MP4 不会自动替换全片；后续替换必须保持相同帧数、时间范围和编码规格，并重新执行完整 QC。

## 验收范围与未完成边界

已完成：完整解码和实际帧计数、流参数、音视频起点、最终编码响度/真峰值、满幅样本、黑场/冻结、计划静默、OTIO/字幕映射、38 镜头中点、22 英文及 22 中文字幕帧、关键 DX 回读和事实/权利自动核验。

未完成或不得推定：连续影院式实时观看、连续主观音乐试听和完整主观唇形同步审查；商业级电影完成度；任何第三方素材的发布授权。详细限制见 `ARTISTIC-SELF-REVIEW.md`。

`CHATGPT-R02-REVIEW-PACK.zip` 只包含剧本、台本、时间线、字幕、证据/权利表、QC、复现脚本和低分辨率联系表；不包含第三方原始媒体、听证全片、参考电影、WAV、MP4、私人资料或凭证。

未经用户额外授权，不公开发布、不上传成片、不推送 GitHub。后续 Agent 先读 `R02-CHECKPOINT.json`、`TECHNICAL-QC.json` 和本文件，不要从头重复 R01 研究或全片制作。
