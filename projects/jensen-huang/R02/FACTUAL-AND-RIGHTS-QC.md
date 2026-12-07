# R02 Factual and Rights QC

核验对象：TIMING-R3 主时间线、22 组字幕、44 项实际使用资产及其哈希。机器可读结果见 `research/factual-rights-verification.json`。

## 事实与语境：通过本地组装核验

- **对白来源**：10 条 DX 均来自同一 AV-02 原始听证版本及其派生代理；没有把众议院闭门逐字稿回答映射到 Warner Clip 1。
- **开场责任问答**：官方 Warner 逐字稿支持 “I have the guidance and I rely on many people, but ultimately, yes.”；字幕未沿用旧 ASR 的漏词。
- **结尾问答**：官方 Warren 逐字稿支持 “So who's telling the truth – you or Donald Trump?”；未采用 “You are Donald Trump”。回答保留 “In a statement made by them, it is their assessment.” 的结构。
- **早年自述**：DX06 已补回 “here in the United States.”；DX03/04、DX05/06 以连续句组呈现，不用句号制造虚假独立句。
- **人物观点边界**：Warner/Warren 的提问、判断和规则主张保留说话人标签，不作为导演已经证明的事实或司法结论。
- **AlexNet**：画面为两块 GTX 580、120 万训练图像、6000 万参数、五至六天；研究归属 Krizhevsky、Sutskever、Hinton，没有转成黄仁勋个人实验。
- **GeForce 256**：使用硬件 Transform & Lighting，没有把后来的可编程能力提前归属。
- **设备标识**：DGX B200、GB200 NVL72 和 Datarmor 分列；无 DGX Spark 冒充 GB200 机架。
- **治理文件**：员工信、辞职 8-K、个人书面声明、复职 8-K/公告分别呈现；复职后明确保留 “THE INDEPENDENT INVESTIGATION CONTINUES”。
- **Sega**：只保留书面口述史中的合同终止说法，不断言未核实的付款金额或谈判过程。
- **象征画面**：水、餐厅、椅子和机器均按资产表区分于人物同期历史档案；没有生成虚构黄仁勋肖像或合成声音。

结构化核验的 18 项检查全部为 `true`；44 项资产均存在，文件字节数、SHA-256 和 WAV 时长与最新清单一致，无哈希异常。

## 权利：未完成发布清权

**当前结论：可供本地内部导演审阅，不具备公开发布授权。** 这一状态不是技术失败，而是明确的发布边界。

44 项资产在 `RIGHTS-CLEARANCE.csv` 中均为 `PENDING / LOCAL DIRECTOR ASSEMBLY ONLY`，包括真实听证媒体、授权摄影、文件页、技术图片、FX、MX 及派生分轨。公开可下载不等于电影使用已经许可。

发布前必须完成：

1. 对 CC BY、CC BY-SA 素材补齐作者、作品名、来源、许可证及所需修改说明。
2. 评估 CC BY-SA 改编与最终发行方式的相同方式共享义务。
3. 逐项核查 SenateGov、NVIDIA、SEC、论文页面、肖像和页面嵌入内容的实际使用条件。
4. 回到 R01 原始记录确认每一条 FX 与 MX 的来源和许可，不能只凭本地代理文件名推断。
5. 完成导演/法务的肖像、版权、商标、文件引用及音乐审查，并保存最终署名和授权证据。

## 分享边界

- 成片和分轨保留在本地 `deliverables/`。
- ChatGPT 审查包只含剧本、表格、时间线、字幕、QC 和低分辨率审查拼图，不含原始 AV-02、参考片、完整第三方媒体、WAV 或凭证。
- 未经额外授权，不公开发布、不上传成片、不推送 GitHub。
