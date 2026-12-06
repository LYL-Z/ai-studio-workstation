# HANDOFF — JH-R01-04（doubao-work）→ 总导演 / 02 组 / 下一轮研究

认领 task_id：`jh-r01-04-doubao-work`（完成后 release）
提交前缀：`[ai-studio] doubao-work:`｜repo：D:\AI-Studio（master，不 push）
研究截止：2026-12-06（Asia/Shanghai）｜专属目录：`D:\AI-Studio\projects\jensen-huang\R01\04-doubao-work\`
**模型状态：宿主默认模型，未切换**（本宿主无法切换/披露模型；任务书之四端模型分配建议仅入导演创作库，不作为本轮执行事实）。

## 1. 交付清单（12+2）

1. CRISIS-CHRONOLOGY.md（D1 叙事，T001–T043）
2. crisis_timeline.csv（43 事件，事件日/公布日分列）
3. source_index.csv（86 来源 S01–S87，含 rights_status/locator/notes）
4. claim_ledger.csv（83 事实 C001–C083，含 status/confidence/screen_use/contrary_evidence）
5. HOUSE-INTERVIEW-MAP.md（D2：程序事实+13 摘录复核+计数复核+20 高价值单元+失败登记）
6. SENATE-HEARING-MAP.md（D3：官方/二级覆盖+时码纪律+书面 vs 口头）
7. hearing_exchanges.csv（35 单元，18 列 schema 逐字对齐任务书）
8. HEARING-LANGUAGE-ANALYSIS.md（可观察语义审查+回应分类+剪辑断点）
9. OPPENHEIMER-PARALLEL.md（D4：事实链+九维对照+八维矩阵+使用限制）
10. EXPORT-CONTROLS-AND-GOVERNANCE.md（制度链+治理+许可+调查状态+缺口）
11. DRAMATIC-TENSIONS.md（D5：12 矛盾单元+三组论证+编辑总风险）
12. DO-NOT-ASSERT.md（33 条禁令+BLOCKED/404 登记+立场纪律）
13. HANDOFF.md（本文件）
14. MANIFEST.sha256（排除自身）

## 2. 实际阅读量（诚实口径）

- **众院记录 253/253 页**：140 页原生文本层 + 113 页扫描页经本地 CPU OCR（rapidocr_onnxruntime，774.2s，无空页）补全；全文文本核读完成。**目视原页 0 页**（曾渲染 p.40/41 为 150dpi PNG 但未目视 Read）；OCR 连字伪影已知 → **所有拟上片引文须 02 组对 PDF 原页目视终核**。
- 印刷页码=PDF 页码（253/253 检出；仅 PDF p.7 误检为 1，OCR 瑕疵，已登记）。
- 参院：官方逐字稿 5 份全文（S14/S15/S16/S17/S57）+ 书面证词 3 页逐页 + 听证页元数据；**录像实测 0 分钟**（C-SPAN 仅元数据核验：12-03 直播、310,974 观看；章节时码 UNVERIFIED；Warner Clip1–4 仅官方时长 6:44/1:37/0:34/0:50）。
- 已核问答单元 **35**：官方逐字背书 29（S 系列 15 + H 系列 14），二级转引 6（S-15/16/17/18/20/23，须实测核对）。
- 其他原件全文：S01–S09、S18–S27、S62、S63、S82（DOE 命令 6 页）、S06/S13/S07 PDF 逐字；S81 摘要；S85/S86/S87 全文或快照。
- 计数独立复算：recall 族 139／know 族 106（规则与脚本见 `ocr_transcript.py`、`sources/ocr-stats.json`）；委员会 138/122 中 122 未复现。

## 3. 本轮关键升级（供导演决策）

- **C062**：25% 谈判由 Meeks 转述升级为 Huang 本人宣誓自述（p.234：50→15→25）。
- **C063**：Huang 宣誓承认与 DOJ/SEC 有沟通（范围未说明）→ SEC 调查叙述部分升级。
- **C061**：闭门墙钟 11h41m（8:59am–8:40pm），"12 小时"为媒体口径。
- **C074**：委员会 13 条摘录定位 9 条偏移 → 引用一律用复核定位。
- **C080**：visitthecapitol 页两处错误 → Strauss 日期/姓名以 senate.gov 为准。
- **H-04/p.198**：有利于主角之核心反证（Megaspeed 无已结论转移证据）已入库，剪掉即片面。

## 4. 仍争议 / 未决（不得写成结论）

C022 计数口径；C031 H200 停售（完整电话会记录缺）；C032 SEC 调查范围；C035 CCO 汇报线两稿；C037/C047 12-10 参院场（日历未列）；C042 Entity List 原件；C043 印尼搜查矛盾；C044 关系起点；C046 听证地点；C052 Trump 听证中帖原帖；C054 原始访谈；Alice 职务三说；Teter 完整逐字稿未公开；Banks 是否质询未确认；Kim "delighted" 原段未独立取得。

## 5. 素材线索与权利（交 02 组）

- C-SPAN 全场：https://www.youtube.com/watch?v=KHXsEA4Pg18（RIGHTS_PENDING；时码待实测回填 hearing_exchanges.csv）。
- Warner 办公室广播级：box.com Clip1–4（S17 内链接；办公室声明供广播使用；**条款待确认**）。
- House 闭门：**无录像**（程序禁止）；仅文件镜头+字幕卡。
- 书面证词/声明/8-K/NT 10-Q/DOE 命令：本地 PDF 已归档（SHA256 见 MANIFEST）。
- **参考片 REF-A/REF-B：本地存在、字节吻合，但 SHA256 未本地重算；公开仓库是否含未授权参考片未检查**——若存在须报告用户并建议限制访问，不自行删除。

## 6. 下一轮事实更新时间

- **2026-12-09/10**：HPSCI 保密听证（12-10 14:00，自 12-09 改期）；参院 12-10 场复核；NVIDIA 保全确认截止。
- 2026-12-10 后：Teter 完整记录是否公开；SEC/DOJ 进展；完整财报电话会记录（C031）。
- 2027-01-08：lead plaintiff 截止；2027-01：委员会接管。

## 7. 消耗与安全边界

- 计算：本地 CPU OCR 774.2s；**无 GPU 占用、无付费生成额度、无收费 API、无订阅消耗**。
- 下载：仅公开政府/公开托管文件（Scribd 未绕登录；采用同 ID 公开镜像）。
- 未关闭任何安全机制；未安装来源不明可执行文件；venv 仅 pip 安装 pymupdf/rapidocr_onnxruntime（开源）。
- 未修改他组目录；未 push；未公开任何凭证。
- 上一任务遗留待批项（Qwen 路径/LoRA、MiniMax H3、Grok MCP 写入、时区改 CST）**未擅自执行**。

## 8. 供导演决策的问题（不代答）

1. 三组论证（开放竞争力／出口管制／治理个人责任）是否同片共存，还是分版本？
2. "138/122" 委员会口径 vs 本地 139/106：上片采用哪一口径+规则声明？
3. 中心悬问收尾是否保留 12-10 SCHEDULED 字幕卡（不虚构结局）？
4. 奥本海默对照是否仅用结构类比（八维矩阵），不用"平反"叙事？
5. 二级转引单元（Kennedy/Britt/Rounds/Scott/Ricketts/decouple）实测不符时：降级为字幕卡还是弃用？

## 9. RC2 终审增补（2026-12-06，JH-R01-04-RC2）

### 9.1 新增交付（9 件）

1. DIRECTOR-EVIDENCE-SHORTLIST.md（12 组批准短名单+时长建议+待复核清单）
2. VERIFIED-EXCHANGES.csv（15 行＝12 短名单+3 条 Clip1 支撑段；19 列）
3. PAGE-VISUAL-VERIFICATION.csv（17 页目视记录：14/15/16/17/27/30/35/66/67/68/75/76/88/89/134/198/234）
4. HEARING-AV-STATUS.csv（AV-01..AV-10 版本/核验级/权利/批准状态）
5. DIRECTOR-TENSIONS.md（13 矛盾单元 T01–T13）
6. EVENT-UPDATE-LOG.md（T039–T043 跟踪+L001–L006 日志）
7. DO-NOT-ASSERT.md（增补 §6 禁令 34–44；§4 C-SPAN 行升级 DISPUTED）
8. HANDOFF.md（本节）
9. MANIFEST.sha256（全目录重算，排除自身）

### 9.2 核验口径升级（取代 §2 之"目视 0 页/录像 0 分钟"）

- **目视原页 17 页** @170dpi（sources/verify-pages/），逐页 Read 图像；印刷页=PDF 页复核成立。
- **真实声画核验 1 段**：Warner Clip1 下载 314,742,843 B（SHA256 7A899B48…AE35D），ffprobe 404.304367s=官方 6:44；8 帧目视（Warner 固定机位，**黄仁勋不在画面**）；音频 ASR 逐字稿＝智能纪要 doc `IINPd8RSHo1FCPxanQuchtqtnVd`（说话人标签有误、专名误识已登记）。
- **版本冲突实锤**：C-SPAN YouTube 容器 14389s vs Commons webm 12442.333s，差 1946.667s；任务书/WorkBuddy/容器三套时码互不一致 → 全部不采用。
- 定位修正：p.14 合规句 l.4–5（RC1 l.3–5）；p.88 l.1–2 为走私成因论另一出现处（RC1 仅 p.241）；p.89 l.1 保全承诺答语 "Yes, of course."；p.134 l.14–17 律师与成员就 auto-delete 作证记忆当场冲突。
- **并发事故登记**：本轮收尾期间他组 rebase 的瞬时 checkout 曾清空工作区；workbuddy 合并提交（f8096a2/2184ea4/7c1129c）保回 RC1+RC2 草稿；HANDOFF §9 与 MANIFEST 于恢复后重写重算。未做任何破坏性 git 操作。

### 9.3 真正可进入导演选材的证据数量

- **批准 12 组**：House 9（H-01/02/03/04/06/07/08/09/12，文本+目视）＋ Senate 3（S-08/09/13，AV）。
- 支撑段另 3 条（S-10/11/12）AV 核验通过，随主单元使用；S-12 in_tc 为章节内估计±20s，上片前帧级重核。
- **仍不可获取/未核验的影像与原声**：C-SPAN 全场（权利+版本冲突）、Commons 2.1GiB webm（未下载）、Warner Clip2–4（未下载）、House 闭门（程序禁止，永无）、Teter 闭门（未公开）、Warren/其他议员段声画（在 AV-01/02 内未核验）、12-09/10 预定场（未发生）。

### 9.4 需用户批准/额外权限项（本轮未执行）

1. Commons 2.1GiB PD webm 下载＋本地逐字/帧级核验（免费但占盘与时间）。
2. C-SPAN 影片许可申请（收费/授权流程）。
3. Warner Clip2–4 下载核验（免费、小体积）。
4. 未目视页 p.36/117/172/241/242/252 渲染目视（免费、本轮范围外）。

### 9.5 消耗与安全

- 本轮下载仅 Warner Clip1（公开分享、办公室广播授权声明）314.7MB；ffmpeg/ffprobe 复用已装 winget Gyan.FFmpeg，未新装。
- 音频解析使用会话内平台能力，未购买服务、未消耗付费生成额度；无 GPU 占用。
- 他组目录只读未改；未 push；Canvas 打开之 crisis_timeline.csv 仅重读未编辑。
- 模型状态沿用：宿主默认模型，未切换（RC2 之 Qwen 4 Max 建议仅入导演创作库口径）。

## 10. RC3 增补（2026-12-06 第二轮：四件批准事项执行完毕）

### 10.1 本轮做了什么（全部为真实执行，附校验）

1. **Commons 2.1 GiB 原件下载**：2,265,951,809 B，SHA1 与官方 `6f5af8a4…6093` 逐字符一致。断流两次（剩余 48.6 MB、11.9 MB）以 `curl -C -` 续传补齐，最终哈希一致，故完整性成立。容器 12442.333 s／1280×720／AV1+Opus／**无字幕流**。
2. **帧级核验**：每 120 s 一帧共 104 帧，拼 3 张 6×6 接触表逐张目视；另抽 6 个关键时点单帧核对铭牌。结论见 `COMMONS-AV02-MAP.md`：全场为委员会固定机位，**无推拉、无特写**，黄仁勋未被单独打特写。
3. **Clip1 定位（新方法）**：音频包络互相关（8 kHz／10 ms 帧）单峰落在 AV-02 **4284.64 s＝1:11:24.6**，峰/次峰＝**14.6**，判定为同一录音的连续片段。Clip1 全部章节时码由此可无损映射到 AV-02（换算表见 MAP §3）。
4. **Clip2–4 下载**：Clip2 924,525,345 B、Clip3 269,697,657 B，SHA1 与 Box 官方逐字符一致；**目视后改判**：三者均为 Warner 办公室 4K 单机位口播（97.097 s／34.910 s／50.092 s），**不是听证现场声画**，已改标 `OFFICE_STATEMENT`。Clip4 下载中断，仅完成约 93/387 MB，行内标 `CONTAINER_PARTIAL`。
5. **C-SPAN 许可**：取得政策原文（存档页逐字），确认「documentaries, films…」须许可、非商业转载豁免不适用影片；同时查清 Commons 版是 `{{PD-USGov-Congress}}`（来源为参院委员会听证页），**不受 C-SPAN 政策约束**。申请正文已写好待提交件：`CSPAN-LICENSE-REQUEST.md`（未提交，需申请人身份/邮箱/是否付费）。
6. **6 页目视**：p.36/117/172/241/242/252 已渲染 @170 dpi 并逐页读图，`PAGE-VISUAL-VERIFICATION.csv` 增至 **23 行**；新增禁令 45–54，原第 43 条标记闭合。
7. **新增 3 组帧级参院问答**：AV2-01（DOJ 问询＋11-23 总统帖“谁在说真话”）、AV2-02（Alibaba“delighted”与五角大楼清单）、AV2-03（“Congress is going to stop your company…”），均与 S16 官方稿逐句比对一致，写入 `VERIFIED-EXCHANGES.csv`（现 18 行）。

### 10.2 计数更新（取代 §9.3）

- **批准**：House 9 组（目视）＋ Senate 3 组（Clip1，AV）＋ **参院新增 3 组（AV2-01..03）** ＝ **15 组**。
- 支撑段 3 条（S-10/11/12）仍随主单元使用。
- **不批准**：3:12–3:16 的实体清单／终端用户与 Alice 求职问答（归因冲突：3:03 与 3:13 两位议员外形不同，铭牌不可靠）→ `PENDING_ATTRIBUTION`；Warren 主问轮 S15（彭博社“数过每一颗芯片”、出口许可申请表、“应被依法追诉”）**未定位** → OPEN。

### 10.3 新增结论（可写进创作库）

- 3:19:40 处当事人自述：「they provided my board assurances…」——与 House p.252 l.5–7 的「最高层保证」互为印证，**两个程序、两处记录指向同一说法**，这是目前最硬的“保证存在、但保证人未指名”的证据对。
- 「谁在说真话，你还是特朗普」与「那是他们的评估」构成本片天然结尾：不判真假，只留两种官方说法并列。
- 12-17 Lutnick 听证与传票动议进入事件日志（T044），与既有 12-10 说法冲突，**登记不合并**。

### 10.4 Git 与体积纪律

- 大体积媒体不入库：`commons-hearing-av02.webm`（2.1 GiB）、Clip2–4（合计 1.58 GB）与全部派生帧/音轨，均写入 `.gitignore` 并在 `MEDIA-LOCAL-ONLY.md` 登记体积与哈希；文本、逐字稿、时间码、帧索引、哈希清单全部入库。
- 逐字稿原始件在 `notes/7716170171619527622/`、`notes/7716170668959075341/`、`notes/7716171905036782583/`。
