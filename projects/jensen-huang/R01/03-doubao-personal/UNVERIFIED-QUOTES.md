# UNVERIFIED-QUOTES — JH-R01-03-RC2 / P3

日期：2026-12-06  
用途：隔离无法证实的网络名言、转述、缺失原文和过期链接。**本文件中的句子不得直接进入成片引语。**

## 已验证库的使用口径

`quotes.csv` 共 **50 条**候选：24 条 CHM 原话已对本地官方 PDF 做逐段文本匹配，其余来自 Stanford、CBS、OSU、NPR、SEC、NVIDIA 官方员工信或委员会正式逐字稿。

- `SPOKEN_INTERVIEW`：采访中的口述，定位用页码/问答段落，不伪造视频时间码。
- `SPOKEN_UNDER_OATH_TRANSCRIPT`：宣誓访谈的文字记录；图像页按 PDF 页面视觉核验，不伪造音视频时间码。
- `WRITTEN_STATEMENT`：新闻稿或 SEC 附件中的书面声明，不称作现场原声。
- `WRITTEN_EMPLOYEE_EMAIL`：官方公开的员工邮件，不与现场讲话或辞职公告混称。
- 他者评价（Malachowsky、Kress、Jones）明确标 speaker，不放到 Jensen 名下。
- `said_date` 是说话日期，`subject_period` 是内容所指年代；回顾性表述不能倒写成当时已知。

## A. 当前无法取得的 2026 个人文本

### U01 — 2026-11-08 个人声明

- 状态：`RESOLVED_OFFICIAL_HTML_AND_PDF`，不再是 BLOCKED。
- 官方 HTML：`https://nvidianews.nvidia.com/news/a-message-to-our-company`
- 官方 PDF：`https://nvidianews.nvidia.com/_gallery/download_pdf/6af0e34b3d63329de545324b/`
- 本地 PDF：`sources/recovery/personal-statement/nvidia-a-message-to-our-company.pdf`，1 页，SHA-256 `0E95AD6C4830A897B3BC6C00D81D9F342B580CA9B0CAFD01518290987E6A0C69`。
- 旧 Bloomberg 地址直接 HTTP 请求为 404；搜索摘要和截图不再是主证据。
- 处理：这是发给员工的书面邮件，包含道歉、承担责任、配合调查和隐私请求；不得称作现场原声或“本人辞职声明”。HTML canonical 错指董事会声明页的异常已登记。
- 已核引语：Q045–Q048；完整恢复记录见 `RECOVERED-PRIMARY-SOURCES.md`。

### U02 — 2026-11-12 CEO transition 中的 Jensen 辞职原话

- 已读 SEC Exhibit 99.1：文件包含 Harvey Jones 与 Colette Kress 的引语，以及对 Jensen 贡献的董事会致谢，**没有 Jensen 个人引语**。
- 状态：`CONFIRMED_ABSENCE_IN_THIS_DOCUMENT`
- 处理：可以把 Kress/Jones 的话列入他者声音，不能写“Jensen 在辞职公告中说”。  
  来源：`https://www.sec.gov/Archives/edgar/data/1045810/000104581026000082/nvidiaannouncesceotransiti.htm`

### U03 — 2026 Senate / House 听证问答

- Senate “Strengthening U.S. Leadership in the Era of AI” 与 House “Engine of Empire” 的任务书 URL 当前均为 404；这两个标题继续保持 `BLOCKED`，不得生成对应问答。
- 另已恢复 **2026-12-01 两个众议院委员会联合宣誓访谈**：众议院官网 2026-12-04 发布页链接 Scribd `1104073157`，同 ID PDF 共 253 页，已保存并校验 SHA-256。
- 官方发布页：`https://foreignaffairs.house.gov/news/press-releases/chairmen-mast-and-moolenaar-release-complete-transcript-of-jensen-huang-transcribed-interview`
- 正式托管件：`https://www.scribd.com/document/1104073157/Jensen-Huang-Full-Transcribed-Interview-Redacted`
- 处理：实际联合访谈可按 PDF 页码引用；不能把它冒充上述两个仍 404 的任务标题。部分页面只有图像，新闻稿高亮页码与 PDF 有差异，必须回到 PDF 核文。
- 已核引语：Q049–Q050；完整证据链见 `RECOVERED-PRIMARY-SOURCES.md`。

## B. 常见网络句：当前证据包不足以确认

以下不是判定“他从未说过”，而是**本轮没有取得可定位的一手出处**。如总导演坚持使用，需另找原始视频/演讲全文并记录定位。

| 编号 | 网络常见表述或近似说法 | 当前问题 | 可替代的真实原话 |
|---|---|---|---|
| U10 | “AI 不会取代人，会使用 AI 的人会取代不会使用 AI 的人。” | 流传版本多、措辞不一，本轮未定位到 Jensen 原始讲话 | CHM 的 AI 三层变化与安全表述，见 Q019–Q020 所在主题（以 CSV 实际 ID 为准） |
| U11 | “The more you buy, the more you save.” | 可能是发布会惯用语，但本轮没有原始 keynote 定位 | 不使用；不能凭记忆配画面 |
| U12 | “我是父母梦想的产物 / I am a product of my parents’ dreams.” | 当前一手材料中未核到准确原文 | NPR 的 Oneida 与 Malachowsky 评价 |
| U13 | “I never give up / 我从不放弃。” | 过度概括，未定位原句 | Stanford CUDA 段的 “we were relentless” |
| U14 | “Failure is not an option.” | 常见泛用名言，未见于当前 Jensen 证据包 | CHM “We got it exactly wrong.” 与 Sega 决策段 |
| U15 | “Greatness comes from suffering.” 被单独写成“受苦就会成功” | 原话存在，但网络用法常删掉 character 与语境 | `quotes.csv` 中完整三句及“ample doses”寄语，必须合读 |
| U16 | “我不戴表，因为我从不赶时间。” | 与原意不同，容易变成懒散或傲慢人设 | CHM 原文是当下所做的事最重要 |
| U17 | “CEO 独自制定公司战略。” | 把“最终责任”误写成“独自创造” | CHM：CEO singularly responsible，但战略并非只由 CEO 一人提出 |
| U18 | “DGX-1 创造了 ChatGPT。” | 把回溯性因果压缩成单一直接因果 | Stanford “from it came ChatGPT”，必须加当事人口吻和限制说明 |
| U19 | “董事会在 2026 年证明 Jensen 完全无罪/无风险。” | 董事会声明被误作司法结论 | 复职公告只说明董事会判断，独立调查仍继续 |
| U20 | “听证会被内定成批判大会。” | 对主持人意图的推断，不是听证事实 | 12月1日联合访谈只按正式逐字稿引用；仍404的两个任务标题继续等待正式记录 |

## C. 引语编辑禁区

1. 不把书面声明配成现场讲话，除非有对应音视频。
2. 不把翻译稿当中文原声；中文只能标“译文”。
3. 不把多年后总结放到早年人物口中，例如让 1995 年的 Jensen 说出 2024 年的 CUDA/AI 结论。
4. 不用省略号改变立场。尤其是 CUDA 的“不是好主意”、DGX 的 ChatGPT 因果、复职公告的“无国家安全风险”。
5. 不用“据知情人士”替代一手出处；无法核实的私人对白、心理和秘密动机一律不进入候选库。
6. AMD 年份、Oneida 县名、Sega 金额继续保留冲突；引语不能用来“抹平”事实争议。
