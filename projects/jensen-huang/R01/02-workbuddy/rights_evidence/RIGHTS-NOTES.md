# RIGHTS-NOTES — 权利证据摘要

**核验日期**：2026-12-06  
**方法**：逐页打开官方页面；Commons 通过 MediaWiki API 读取每文件 `extmetadata`（LicenseShortName / LicenseUrl / Artist / UsageTerms / Restrictions）；下载文件用 SHA256 校验，音视频另用 ffprobe 实测。  
**原则**：链接可访问 ≠ 下载成功 ≠ 可用许可；公开可观看 ≠ 可用于独立电影。

## 1. 美国政府文件与国会记录

- SEC 8-K、12b-25、NVIDIA 作为附件提交的新闻稿：已在 `source_index.csv` 逐项记录 URL、事件日期与查验段落。SEC 文件通常不受版权保护，仍建议注明出处。
- DOE 2022 声明、Senate 1959 历史页、House 媒体公告与 12-04 逐字稿发布页：已打开核验。
- Library of Congress 明确说明：国会听证与出版物属联邦政府出版物、通常公有领域，但**视频与音频录音另有使用限制**；需分别参见 Congress.gov 与 C-SPAN 政策。不得笼统称为“公有领域视频”。
- Congress.gov 限制：不得用于政治目的；不得带商业赞助传播（ bona fide 新闻/公共事务纪录片例外）；不得用于商业广告；再传播须附同样通知。独立电影预告片不在明确豁免内。

## 2. C-SPAN

- `https://www.c-span.org/about/copyrightsAndLicensing/` 已通过 curl 实际读取。
- 原文要点：纪录片、影片、电视节目或播客使用 C-SPAN 音视频**需要许可**；即使素材覆盖联邦政府事件也是如此；未经许可不得商业使用。
- 本组因此**未下载** C-SPAN 12-03 听证视频，只记录页面实测时间码（oath/opening 11:50、Warren 28:30、Kennedy 1:16:38、Britt 1:58:30、Warren 3:00:27、ends 3:10:58）与 lengthSeconds=14389。

## 3. Wikimedia Commons（已逐文件核验）

- `commons_candidates.json`：142 项人物相关候选，递归枚举 `Category:Jen-Hsun Huang` 及其子类别；每项保存 license、license_url、artist、date、description、尺寸、大小与 source URL。
- `commons_search_candidates.json`：95 项技术关键词候选（GeForce/DGX/CUDA/AlexNet/NVIDIA/服务器等），含许可元数据。示意图与现代设备不得冒充历史图像。
- `commons_audio_candidates.json`：6 项环境音候选的许可与时长；其中 5 项下载成功并用 ffprobe 实测。
- 肖像权独立于版权：Commons 文件页明确给出 Personality rights 警告。所有含可识别人物的素材，即使 CC/PD，仍需导演的权利审查。
- 已下载素材的逐文件许可页可通过 `asset_index.csv` 的 `url` 字段回溯。

## 4. NVIDIA / 大学 / 博物馆 / 通讯社

- NVIDIA Newsroom 人物页、multimedia/corporate、online press kit、GTC DC 2026 kit、corporate timeline：均已打开；页面未见明确的独立电影使用许可。联系入口：press@nvidia.com。
- Stanford GSB 与 Computer History Museum 视频：仅通过页面元数据核验时长、日期、频道；未下载。CHM 描述含 © Computer History Museum。
- AP 图片：图注含 “Copyright 2026 The Associated Press. All rights reserved.” / “License this photo”；未下载。
- 中央社 CNA：页面明确“本网站之文字、图片及影音，非经授权，不得转载、公开播送或公开传输及利用”；未下载。
- The New Yorker：付费墙；未绕过。

## 5. 参考片

- REF-A / REF-B 仅在本地用于视听语言研究。SHA256 与 ffprobe 参数记录在 `source_index.csv` / `asset_index.csv`。
- 两片中的音乐、台词、画面、字幕样式均不得复用到成片或另行公开上传。
- 若公开仓库中存在未经授权的参考片，应向用户报告并建议限制公开访问；本组不删除、不改写历史。

## 6. 阻断与失败记录

- Bloomberg 托管的 11-17 个人声明 PDF：WebFetch 失败，未取得原件；用 CNA 全文翻译替代，但标注 REPORTED。
- Commons “Server Room (Antti Luode).mp3”：API 元数据存在（CC BY 3.0，170.81 s），但下载返回 HTML 而非音频，ffprobe 解码失败；已删除坏文件并在索引中标记 BLOCKED。
- Scribd 逐字稿：本轮未打开；使用 Commons 的公共领域 PDF 副本。

## 7. RC2 补充

- Commons `videoinfo` 提供的 240p VP9 / 360p MOV 转码均来自同一公共领域原始 webm；本轮下载并保存 240p 版本，原始 2.1 GiB 文件仍未下载。下载版本保留发布者原始文件，不做重编码；仅接触表/抽帧图放入 `contact_sheets/`。
- 新增明确许可音乐床：`commons_music_candidates.json`。已下载 CC0 `Ambient music test, Yamaha CK61.flac`（197.754 s）与 CC BY 3.0 `Drone (Antti Luode).mp3`（184.648 s），并 ffprobe 实测。未使用《奥本海默》原声配乐。
- 许可申请草案见 `LICENSE-REQUEST-DRAFTS.md`：C-SPAN、AP、NVIDIA、Stanford GSB / CHM。**均未发送**。
- NARA 与 Internet Archive 检索结果见 `ARCHIVE-GAPS.md` 第四节；未发现可直接下载且许可清晰的核心影像。
