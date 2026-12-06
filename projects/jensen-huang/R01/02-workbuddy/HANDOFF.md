# HANDOFF — R01/02 / RC2 素材实际获取与制片验收

**任务**：JH-R01-02-RC2｜影视档案实际获取与制片素材验收  
**版本**：V3.0 / 2026-12-06  
**状态**：W3/W4 已补全；未制作预告片；未提交 git；未 push；未发送许可申请；未购买授权。

---

## 1. 结论

索引不等同于可剪辑媒体库。本轮把媒体真正落到本地：新增 2 段已下载并解码的视频、2 段明确许可音乐床，并对长视频做了抽帧核验。所有统计可由 `originals/` 内实际文件或索引计算，网址不计为视频文件。

## 2. 实际素材盘点（由本地文件与索引计算）

| 指标 | 数值 | 计算依据 |
|---|---:|---|
| 候选素材总数 | 229 | `asset_index.csv` 行数 |
| 去重后数量 | 228 | 按 URL 去重；无 URL 行以 asset_id 单独计 |
| 实际下载视频数 | 2 | `download_manifest.csv` 中 VIDEO 且本地文件存在 |
| 实际下载图片数 | 6 | PHOTO/BITMAP 且本地文件存在 |
| 实际下载音频数 | 7 | AUDIO 且本地文件存在（5 环境音 + 2 音乐床） |
| 已解码视频总时长 | 12,546.121 秒（03:29:06.121） | 两段已下载视频 ffprobe 之和 |
| 含本地参考片的已解码总时长 | 12,845.606 秒（03:34:05.606） | 再加 REF-A 183.220 s + REF-B 116.265 s |
| 已确认可用于本项目的索引条目 | 214 | `rights_status` 为 VERIFIED_LICENSED / VERIFIED_PUBLIC_DOMAIN 且 `release_allowed != NO` |
| 本地已保存且权利已核验的文件 | 18 | 上述集合中 `download_status=SAVED` |
| 仅允许研究的素材 | 2 | REF-A / REF-B，`RESEARCH_ONLY` |
| 需要进一步许可或核验 | 13 | RIGHTS_PENDING 9 + UNVERIFIED 1 + UNVERIFIED_RIGHTS 2 + BLOCKED 1 |
| 不可用于成片 | 15 | `release_allowed=NO` |

## 3. 本轮新增实际媒体

| 文件 | 类型 | 时长 | 权利 | 核验 |
|---|---|---:|---|---|
| `originals/2026-12-03_senate-hearing_240p-vp9.webm` | VP9 426×240 / Opus | 12,442.333 s | Public domain（Commons 原始 webm 的发布者转码） | 444,819,214 B；SHA256 `da7775dff644cc9084aa2a8c1079fe808121c9e3d683f3e71d4b58c66bbbb29f`；11 个时间点抽帧 |
| `originals/2024-09-23_pm-modi-jensen-huang_ccby3.webm` | VP9 1920×1080 / Opus | 103.788 s | CC BY 3.0 | 17,422,137 B；4 个时间点抽帧；音频 mean -19.4 dB，非静音 |
| `originals/music-ambient-yamaha-ck61-cc0.flac` | FLAC | 197.754 s | CC0 | 10,185,435 B；ffprobe 实测 |
| `originals/music-drone-antti-luode-ccby3.mp3` | MP3 | 184.648 s | CC BY 3.0 | 3,694,373 B；ffprobe 实测 |

未下载：Commons 原始 webm（2,265,951,809 B）、C-SPAN 视频、AP 图片、NVIDIA B-Roll、Stanford/CHM 访谈。原因均为许可或体量/来源口径，不是找不到入口。

## 4. 时间码版本校正（重要）

1. **C-SPAN YouTube**：媒体总时长 `14389 s = 03:59:49`；发布者描述中会议结束位置 `03:10:58 = 11458 s`；两者相差 `2931 s = 48:51`。总秒数与结束位置不是同一数值。
2. **C-SPAN 章节**：11:50 / 28:30 / 1:16:38 / 1:58:30 / 3:00:27 / 3:10:58；均来自发布者页面，视频未下载、未逐帧观看。
3. **任务书早期提示**（1:11:30 / 1:28:18 / 2:16:19 / 2:58:11）与 C-SPAN 前四章相差约 59 分 40 秒；本轮只记录差异，不推断原因。
4. **Commons 240p 版本**：总时长 `12442.333 s = 03:27:22.333`。抽帧显示：16:00 仍是片头卡，17:00 已是 Chairman Scott 现场画面；28:30/30:00 为黄仁勋证人席；1:16:38 为 MR. WARNER（非 C-SPAN 所述 Kennedy）；1:58:30 为 MR. BANKS（非 Britt）；3:10:58 为 MR. HAGERTY（非本版本结束）；3:27:10 为会场广角。
5. 因此：**不同源版本时间码不可互换**；长视频未连续观看，不填写虚构的精确剪辑入出点。详见 `MEDIA-READINESS.json` 与 `MASTER-SELECTS-V2.csv`。

## 5. 新增/更新交付

- `source_index.csv`：57 条（新增 NARA、Internet Archive、Commons derivatives、Tech Policy Press）。
- `rights_matrix.csv`：8 类权利口径。
- `download_manifest.csv`：20 条（含 2 段本轮视频与 2 段已有参考片）。
- `SOUND-ASSET-INDEX.csv`：19 条。
- `MASTER-SELECTS-V2.csv`：48 条，按 8 类分组，含来源版本、采样时间点、画面观察、音轨状态与权利状态。
- `MEDIA-READINESS.json`：机器可读盘点、时间码对账与媒体版本登记。
- `ARCHIVE-GAPS.md` / `PRACTICAL-SHOOT-LIST.md` / `rights_evidence/RIGHTS-NOTES.md`：已补 RC2 发现。
- `rights_evidence/LICENSE-REQUEST-DRAFTS.md`：C-SPAN、AP、NVIDIA、Stanford/CHM 许可申请草案，**均未发送**。
- `rights_evidence/commons_music_candidates.json`、`nara_search.html`：新增权利证据。
- `MANIFEST.sha256`：全部交付文件校验。

## 6. 模型、成本与边界

- 指定模型：Hy4 flash。宿主未提供同任务模型切换接口，实际运行模型为 Tencent Hunyuan Hy；未伪造切换、未伪造子代理。
- 零额外付费：无购买授权、无付费 API、无积分消耗、无云端生成；许可申请未发送。
- 参考片仅研究，未复制画面/音乐/台词；未制作正式预告片；未上传或公开分享任何素材。

## 7. 待导演决策

1. C-SPAN 许可是否申请；若不申请，使用 Commons PD 版本并接受机位/时间码差异。
2. Commons 听证影像含其他可识别人物，是否做肖像模糊或名单核对。
3. CC BY-SA 素材的同许可共享义务是否接受。
4. 11-17 声明是否必须取得 X 原件逐字稿后才上片文字。
5. 自制意象镜头是否进入拍摄预算。

## 8. Git

未提交、未 push。按工作站协议本轮认领 `jh-r01-02-rc2` 将在交付完成后释放。
