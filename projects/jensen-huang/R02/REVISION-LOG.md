# R02 Revision Log

## 恢复原则

- 本地 R02 为唯一生产主基线；未使用 GitHub 旧快照覆盖。
- 原 07:08 无字幕画面 `JENSEN-HUANG-R02-CLEAN-V1.mp4` 保留，SHA-256：`59A943FCCFC23874F311E3B6A86A40AB645C3D1140115E69AA4EBCB6A42209B0`。
- 恢复前工程、脚本、ASR 和表格快照：`qc/recovery-snapshot-20261206-073022/`。
- 旧 TIMING-R1 声音归档：`deliverables/audio/archive/TIMING-R1/`。

## 继承的 TIMING-R1

- 38 镜头，170 秒，24fps，4080 帧。
- 开场责任问答保持完整 12.08 秒画面/声音窗口。
- 第二章延长至 46.00 秒；第三章从 46.00 秒开始，总时长不变。
- 结尾完整问答 19.98 秒；规则责任段画面至 163.48 秒，其后 6.52 秒静默。
- 不使用机械加速维持时长。

## 本轮 TIMING-R2 实质修订

### 1. 共同创业句尾补齐

- 发现：`early-cofounding.wav` 旧窗口在 “33 years ago” 后截断，并碰入下一个词的起始。
- 证据：扩展窗逐词结果为 “here in the United States.”；既有 `HEARING-EXCHANGES.md` 亦保留完整句。
- 修订：DX06 从 5.80 秒扩至 6.90 秒；38.20 秒起播，45.10 秒结束，仍在 S008 的 46.00 秒边界内。
- 结果：重新离线 ASR 回读为 “and I studied electrical engineering in school before co-founding NVIDIA 33 years ago here in the United States.”
- 章节、镜头和总帧数不变。

### 2. 结尾下一句污染移除

- 发现：DX10 旧 13.43 秒窗口在完整句 “when things go wrong.” 后包含下一句的 `The`。
- 修订：最终 DX 事件在 13.13 秒结束；S035 的 13.48 秒画面不变，163.48 秒后的静默不变。
- 目的：保留完整规则责任陈述，不带入下一句，不新增声音加速。

### 3. 字幕与事实校正

- 新建 22 组英文字幕与 22 组中文字幕；SRT、ASS、`SUBTITLE-EVIDENCE.csv` 均由主时间线中的同组 cue 生成。
- 开场按官方 Warner 逐字稿恢复 `many people` 和 `yes`。
- 结尾按官方 Warren 逐字稿确认 `you or Donald Trump?`；回答为 `In a statement made by them, it is their assessment.`。
- 议员语言保留说话人标签；疑问、观点和指控不转写为司法结论。
- AlexNet 保持 120 万训练图像、6000 万参数；GeForce 256 保持硬件 Transform & Lighting。

### 4. 文档同步

- 主时间线、OTIO、EDIT-SCRIPT、SHOT-LIST、QUOTE-AND-CLAIM-MAP、TRAILER-BEATS 和字幕统一至 TIMING-R2。
- 修正逐秒台本及视觉母题文档遗留的 42 秒旧章节边界：第二章现为 18–46 秒，第三章现为 46–69 秒。
- 38 镜头故事板重新生成，旧 S016 可编程管线文字不再作为最新审查依据。

### 5. 渲染与合成

- 旧 MP4 不覆盖；新画面输出为 `JENSEN-HUANG-R02-CLEAN-TIMING-R2.mp4`。
- 新成片、无硬字幕版、中文字幕审查版及低码率代理均由该画面与 TIMING-R2 混音生成。
- 最终数值以编码后 `TECHNICAL-QC.json` 为准，不继承旧版测量结果。

## TIMING-R3：最终艺术复核后的一次针对性修订

- 发现：S008 使用 287×382 的低分辨率人物裁切，放大至 1920×804 后细节明显劣化，与前后镜头画质不匹配。
- 修订：改用同一听证会、同一资产来源链中已有的 1280×720 原始照片，以 1.35→1.45 的克制运动和新的焦点形成中近景；保留 `FOUNDED BY` 及三位共同创始人文字。
- 范围：只重渲染 S008 的 192 帧，再替换 38–46 秒区间；其余 37 个镜头、全部声音、22 组字幕和 4080 帧总长度不变。
- 版本保留：TIMING-R2 四个候选 MP4 与 QC 归档于 `deliverables/archive/TIMING-R2-PRE-VISUAL-FIX/`；R2 clean 画面亦保留。最终画面为 `JENSEN-HUANG-R02-CLEAN-TIMING-R3.mp4`。
- 资产变化：原低分辨率派生裁切不再用于成片，同场高清原图同时供 S001/S008 使用，因此最终实际使用资产为 44 项；不是新增或生成媒体。

## 工具异常与恢复

- 初次调用声音脚本命中不含 NumPy 的沙箱 Python 3.13；没有重建环境或重新安装模型。
- 改用原工程 `D:\AI-Studio\r02-venv\Scripts\python.exe` 后，依赖测试、混音、ASR 和 OTIO 生成全部通过。

## 保留边界

本轮没有重新设计影片，没有生成黄仁勋虚构肖像或合成声音，没有使用《奥本海默》音乐，没有公开发布或推送 GitHub。最终艺术自审与编码后实测记录见相应 QC 文件。
