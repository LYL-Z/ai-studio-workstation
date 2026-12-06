# COMMONS-AV02-MAP（JH-R01-04-RC3）

对 AV-02（Wikimedia Commons，参院银行委员会 2026-12-03 听证全网播）所做的**真实帧级核验**记录。
核验日期 2026-12-06。对象：`sources/commons-hearing-av02.webm`。

## 1. 原件核验（硬证据）

| 项 | 结果 |
|---|---|
| 官方体积 | 2,265,951,809 B（Commons API `imageinfo.size`） |
| 本地体积 | 2,265,951,809 B（逐字节一致） |
| 官方 SHA1 | `6f5af8a4cc301745b67acc5000ae57bf226b6093` |
| 本地 SHA1 | **`6F5AF8A4CC301745B67ACC5000AE57BF226B6093`（一致）** |
| 容器 | 12442.333 s；1280×720；AV1 视频 + Opus 48 kHz 立体声；1,456,930 bps |
| 字幕流 | **无**（仅 2 条流；Commons 亦无 TimedText 页 `en.srt/en.vtt`，已查证 missing） |
| 许可模板 | `{{PD-USGov-Congress}}`；来源字段为参院银行委员会听证页（SenateGov），作者为该委员会 |
| 与 AV-01 关系 | C-SPAN 版容器 14389 s，差 1946.667 s；**非同一剪辑**，时码不可互转 |

下载过程如实登记：单线程 curl 中途两次断流（剩余 48.6 MB、11.9 MB），以 `-C -` 续传补齐；最终哈希与官方一致，故断流不影响完整性。

## 2. 帧级抽样（104 帧接触表）

方法：每 120 s 取 1 帧（`-ss` 精确快速定位，0.16 s/帧），6×6 拼版并烧录时间码，共 3 张接触表（`sources/av02-sheets/`），已逐张目视。另对 6 个关键时点抽 1100 px 单帧（`sources/av02-keys/`）核对铭牌。

| 时段 | 画面主体（铭牌可读） | 说明 |
|---|---|---|
| 0:00:00–0:17 | “UNITED STATES SENATE COMMITTEE HEARING CHANNELS” 标题卡 | 写明 “Coverage begins at 10:00 a.m.”；正式画面自 0:18 起 |
| 0:18–0:23 | MR. SCOTT（CHAIRMAN） | 主席开场 |
| 0:24–0:27 | MS. WARREN | 议员开场陈述轮 |
| 0:30–1:10 | MR. MORAN／MR. TILLIS／MR. SCOTT／MR. WARNER／MS. WARREN／MR. REED／MR. KENNEDY／MR. HAGERTY／MR. ROUNDS 等 | 开场陈述依序进行，单机位双人镜头为主 |
| 1:11:24.6–1:18:09.0 | MR. WARNER + 证人席 | **Warner 办公室 Clip1 在 AV-02 中的精确位置（互相关核验，见 §3）** |
| 1:19–1:22 | 一位自称曾在 Wang Laboratories 任职的议员 | 谈及“家人是附带损害”，发言人身份本轮未定 |
| 1:22–1:34 | MR. TILLIS／MR. WARNER／MR. KENNEDY | 交替提问 |
| 1:36–2:00 | MR. HAGERTY／一名女性议员／MR. WARNOCK | 交替提问；女性议员铭牌低分辨率不可读 |
| 3:03:00 | MR. McCORMICK（深发、红领带，铭牌清晰） | 闪电轮开始：Blackwell 芯片外流、上海数据中心 72 颗 |
| 3:08:33–3:16:19 | **身份待定**（3:13 帧为灰发蓝领带者，与 3:03 的 McCormick 非同一人；其前方铭牌仍为 MR. McCORMICK） | 实体清单终端用户、Singapore/Malaysia 云、Alice Huang 求职 — **归因冲突，本轮不批准署名** |
| 3:16:19 | MR. SCOTT（CHAIRMAN） | “This portion of the hearing is complete…”交棒排名成员 |
| 3:16:30–3:22:14 | **MS. WARREN**（3:18:30 帧正面可辨，紫外套） | **Warren 收尾提问（S16）**：DOJ 问询、11-23 总统帖、Alibaba |
| 3:22:14–3:24:50 | MR. TILLIS 动议、MS. WARREN 异议 | Lutnick 传票动议 |
| 3:24–3:26 | MR. SCOTT | 收束 |

**镜头语言结论（可直接用于剪辑设计）**：全场为委员会固定机位 + 双人/三人中景，**无推拉、无切换特写**；黄仁勋始终在证人席远景/中景内，没有单独特写镜头。任何“黄仁勋面部特写”都必须由其他素材提供或明确标为重构。

## 3. Clip1 定位：音频包络互相关

- 方法：Clip1 音轨（404.4 s，8 kHz 单声道，10 ms 能量包络）与 AV-02 的 1:10:00–1:30:00 窗口做归一化互相关。
- 结果：单峰位于 AV-02 **4284.64 s＝1:11:24.64**；峰值 1.0586，次峰 0.0723，**峰／次峰＝14.6**（同源判据 >3 即为同一录音）。
- 结论：**Warner 办公室 Clip1 是 AV-02 的连续片段，剪辑点为 1:11:24.6，终点 1:18:09.0**（404.304 s）。二者可互为校验，且 Clip1 的时间码可无损换算到 AV-02。
- 换算表（Clip1 章节时码 + 4284.64 s）：

| 条目 | Clip1 相对时码 | AV-02 绝对时码 |
|---|---|---|
| S-08 | 00:59–01:48 | 1:12:23.6–1:13:12.6 |
| S-09 | 01:48–05:39 | 1:13:12.6–1:17:03.6 |
| S-12 | 04:40–05:39 | 1:16:04.6–1:17:03.6 |
| S-13 | 05:39–06:44 | 1:17:03.6–1:18:09.0 |

## 4. 逐字核验（两段，ASR + 官方稿比对）

对两段各导出 16 kHz 单声道音轨、上传解析并导出 `note +transcript` 逐字稿（带说话人与相对时间码）：

1. Warner 轮：AV-02 1:14:00 起 434 s（`sources/av02-warner-turn.wav`），纪要 `WJ2adOr4pobCI2xdGYWcny5vnwz`，逐字稿 `notes/7716170668959075341/unified_transcript.md`。
2. Warren 轮：AV-02 3:12:00 起 780 s（`sources/av02-warren-turn.wav`），纪要 `EHOGddR12odaWDxq7QCcsnj1nsb`，逐字稿 `notes/7716170171619527622/unified_transcript.md`。

与官方稿（S-15/S-16/S-17 新闻稿转录）比对后，**语义与问句顺序一致**，可作为 AV_VERIFIED 依据；但 ASR 存在系统性专名错误，逐条登记于 §5，字幕必须以官方稿文字为准、以 ASR 只作定位。

## 5. ASR 误识登记（不得进入字幕）

| ASR 输出 | 应为 | 依据 |
|---|---|---|
| Alice Wong／Miss Wong | **Alice Huang** | House 记录 p.117 作 “Alice Huang”；Clip1 ASR 同误 |
| Tim Teeter／Mr Teeter | **Tim Teter**（NVIDIA 总法律顾问） | 上下文“your counsel”；拼写待官方稿确认 |
| Mr Wang | **Mr. Huang** | 全场称呼；ASR 系统性替换 |
| Secretary Letnick／Ludnick | **Lutnick** | S-14/S-17 官方稿 |
| Senator Rickets | **Ricketts** | 委员会成员名单 |
| Mega Speed／megas meet | **Megaspeed** | 公司名 |
| Ali Baba | **Alibaba** | 同上 |

另：说话人标签不可信——Warren 轮中提问者与回答者多次互换标签（如 01:03 的回答被标为提问者）。字幕人名必须依官方稿，不依 diarization。

## 6. 帧级可用的新增问答（已写入 VERIFIED-EXCHANGES.csv）

| ID | 主题 | AV-02 时码 | 核验级 |
|---|---|---|---|
| AV2-01 | DOJ 是否约谈／是否保全记录 + 11-23 总统帖“谁在说真话” | 3:16:40–3:19:40 | AV_VERIFIED（Warren 帧确认＋S16 官方稿逐句一致） |
| AV2-02 | Alibaba“delighted”与五角大楼清单、NYT 报道 | 3:20:39–3:21:47 | AV_VERIFIED |
| AV2-03 | “Congress is going to stop your company…”收束三句 | 3:21:47–3:22:14 | AV_VERIFIED |

时码为**秒级**（ASR 时间戳 ±1 s）；上片前须做一次 ±2 s 的画面贴片确认。

### 归因待定（本轮不批准上片署名）

| 候选段 | AV-02 时码 | 内容 | 状态 |
|---|---|---|---|
| 实体清单终端用户 | 3:12:00–3:13:30 | “Knowing the end users is a very complicated problem. We don't have a system that enables that to happen.” | PENDING_ATTRIBUTION（帧证据冲突：3:03 与 3:13 两位议员外形不同） |
| Alice Huang 求职 | 3:14:38–3:16:19 | “She asked my team to host a meeting… We decided not to.” | PENDING_ATTRIBUTION（同上） |
| Warren 主问轮（S15） | 未定位 | 彭博社“无芯片转运证据”、“我数过每一颗芯片”、出口许可申请表、“应被依法追诉” | **OPEN**：本轮三个窗口（1:14、3:04、3:12）均未覆盖，需按 S15 文本做定向窗口搜索后再核 |

## 7. 仍未取得

- 3:22:14 之后的 Tillis 动议与 Warren 异议：仅逐字稿，未做二次画面贴片（低优先级）。
- 2:30–2:52 女性议员身份：低分辨率铭牌无法署名，须高分辨率复核。
- 1:19–1:22 “Wang Laboratories”议员身份：未定。
- AV-01（C-SPAN 版）仍未取得、未核验；按政策影片使用须许可（见 `CSPAN-LICENSE-REQUEST.md`）。
