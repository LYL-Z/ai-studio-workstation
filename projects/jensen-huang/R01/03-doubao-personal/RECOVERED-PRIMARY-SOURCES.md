# RECOVERED-PRIMARY-SOURCES — JH-R01-03-RC3

日期：2026-12-06
范围：个人声明、正式宣誓访谈逐字稿、Sega 原始文件。只登记实际取得的原件与可复核定位，不用媒体转述代替。

## 总结

| 用户要求 | 本轮结果 | 仍缺内容 |
|---|---|---|
| 2026 年 Jensen 个人声明 | **已取得 NVIDIA 官方 HTML 与官方 1 页 PDF**，旧 BLOCKED 状态解除 | 无原始音频；该文件本身是书面员工邮件 |
| 听证/宣誓访谈逐字稿 | **已取得 2026-12-01 两委员会联合宣誓访谈的 253 页删节逐字稿** | 任务书中的 Senate 与 “Engine of Empire” 两个具体标题仍 404，不能混称 |
| Sega 原件 | **已取得 1997-08-19 投资者权利协议**，并扫描 NVIDIA 全部 9 份 S-1 链文件 | 开发合同、终止协议、付款金额及付款凭证仍未取得 |

## A. 个人书面声明

### A1. 官方原件

- 标题：*A Message to Our Company*
- 日期：2026-11-08
- 作者/说话形式：Jensen Huang 发给 NVIDIA 员工的书面邮件，**不是现场原声，也不是辞职公告**。
- 官方 HTML：https://nvidianews.nvidia.com/news/a-message-to-our-company
- 官方 PDF：https://nvidianews.nvidia.com/_gallery/download_pdf/6af0e34b3d63329de545324b/
- 本地 HTML：`sources/recovery/personal-statement/nvidia-a-message-to-our-company.html`
- 本地 PDF：`sources/recovery/personal-statement/nvidia-a-message-to-our-company.pdf`
- 本地文本提取：`sources/recovery/personal-statement/nvidia-a-message-to-our-company.txt`
- PDF：1 页，14,223 bytes
- PDF SHA-256：`0E95AD6C4830A897B3BC6C00D81D9F342B580CA9B0CAFD01518290987E6A0C69`
- HTML SHA-256：`DD8CEFB1CA2B334DA2B80C3FAECC399C59EB288921E5A44691E81A5D551646E1`

HTML 与 PDF 的正文一致。PDF 首页正文从 “Team, I owe my family and all of you an apology.” 开始，到 “Sincerely, Jensen” 结束。旧 Bloomberg 地址仍直接返回 404，但不再构成证据恢复障碍；原任务中的旧状态已被官方原件取代。

### A2. 可核短摘

以下均为**书面原文**，定位均为官方 PDF p.1 / 官方 HTML 对应段落：

- “I owe my family and all of you an apology.”
- “I take full responsibility for what I did and the hurt I caused, and I accept the criticism that comes with it.”
- “I support the investigation and will cooperate fully.”
- “My family bears no responsibility for my choices. I do. Please give them privacy.”

准确译文与用途已进入 `quotes.csv` Q045–Q048。不得把这些句子配成现场讲话音频，不得从道歉文字推导未公开的调查结论或私人心理。

### A3. 档案异常

员工信 HTML 的正文确为上述员工邮件，但页面的 canonical 元数据指向：

`https://nvidianews.nvidia.com/news/statement-from-nvidia-board-of-directors`

该 canonical 与实际正文不一致，已保留记录，不静默改写。引用时以实际页面标题、正文和官方 PDF 为准，并同时保留这一异常。

## B. 联合宣誓访谈逐字稿

### B1. 证据链

1. 众议院外交事务委员会 2026-12-04 官方发布页：
   https://foreignaffairs.house.gov/news/press-releases/chairmen-mast-and-moolenaar-release-complete-transcript-of-jensen-huang-transcribed-interview
2. 发布页明确链接 Scribd 文档 `1104073157`，上传账号为 `brianmastforeignaffairs`：
   https://www.scribd.com/document/1104073157/Jensen-Huang-Full-Transcribed-Interview-Redacted
3. 同文档 ID 的公开 PDF：
   https://prod-i.a.dj.com/public/resources/documents/1104073157-Jensen-Huang-Full-Transcribed-Interview-Redacted.pdf
4. 本地原件：`sources/recovery/house-interview/jensen-huang-full-transcribed-interview-redacted.pdf`

本地保存：

- 委员会发布页 HTML：`sources/recovery/house-interview/press-release.html`
- Scribd 托管页 HTML：`sources/recovery/house-interview/scribd-document-1104073157.html`
- 253 页 PDF：26,953,608 bytes
- PDF SHA-256：`2AC3B229D369875E938B4E3CED074E36AD006CFCE8083C8B6E0E7A4A83930818`
- Scribd HTML：1,344,149 bytes
- Scribd HTML SHA-256：`AD1F21FC08CCD6519CBCA36DBED3580368B5DE2103EA905413C17C5CFF8FB60B`

### B2. 访谈身份

PDF p.1 载明：

- House of Representatives
- Committee on Foreign Affairs
- Select Committee on the Strategic Competition Between the United States and the Chinese Communist Party
- Washington, D.C.
- Tuesday, December 1, 2026
- Room 2172, Rayburn House Office Building
- 8:59 a.m.
- 出席代表：Mast、Moolenaar、Meeks、Khanna

因此，准确名称是 **2026-12-01 两委员会联合宣誓访谈的删节逐字稿**，发布日为 2026-12-04。不能把它写成 Senate “Strengthening U.S. Leadership in the Era of AI” 或 House “Engine of Empire” 的逐字稿。

### B3. 文本层与页码限制

- `.full.txt` 是从 253 页 PDF 提取的文本层；部分页面只有图像，文本提取为空不代表整页没有内容。
- `.selected.txt` 是 21 个定向页面的文本提取，不是独立原件。
- `house-term-index.json` 和 `house-term-contexts.txt` 是检索辅助，不替代逐页核文。
- p.17、p.19 的关键引语已通过 PDF 页面图像逐字核对。
- 委员会新闻稿的部分高亮页码与当前 PDF 不一致。例如 p.238 实际讨论投资流程，而不是新闻稿所称 Blackwell 内容。所有研究引语按 PDF 实际页面定位。
- p.253 的 Certificate of Deponent/Interviewee 页数与签名栏为空白。当前只能称“委员会发布的删节逐字稿”，不能声称取得签署完成的认证证书。

### B4. 已核引语与严格语境

**PDF p.17, lines 1–2**：主席 Mast 追问是否相信 NVIDIA 芯片被走私到中国，Jensen 回答：

> “I believe that I -- I see reports of it. I see reports of it. And I'm not denying it.”

只表示“看到相关报道且不否认”，不得升级为承认所有指控或独立证明走私事实。已进入 `quotes.csv` Q049。

**PDF p.19, lines 21–24**：在 “And so the buck stops with you?” 之后，Jensen 回答：

> “I guess so. Yes, sir.”

必须与提问同段使用。已进入 `quotes.csv` Q050。

### B5. 仍未取得的其他听证记录

以下任务书 URL 本轮直接请求仍为 HTTP 404：

- https://www.commerce.senate.gov/2026/12/strengthening-u-s-leadership-in-the-era-of-ai
- https://selectcommitteeontheccp.house.gov/media/hearings/engine-empire-nvidia-global-operations-chinese-government-and-us-national

扩展站点检索没有取得这两个标题的正式逐字稿。继续保留 BLOCKED；不得拿 12 月 1 日联合访谈替代。CRS IF13460 仍受 robots.txt 限制，本轮没有绕过。

## C. Sega 原始文件

### C1. 已取得的原件

NVIDIA 1998-03-06 原始 S-1：

https://www.sec.gov/Archives/edgar/data/1045810/000101287098000618/0001012870-98-000618.txt

本地：`sources/recovery/sega-sec/1998-s1.txt`

SHA-256：`767CBF9FA9C80A1B57CC4D3D5820F2BF4F8C0251FA870E182619B610E15BE09F`

其中 Exhibit 4.3 为 **Second Amended and Restated Investors' Rights Agreement，日期 1997-08-19**。该协议明确列出 Sega Enterprises, Ltd.，并在 §§2.1–2.2 规定财务信息交付与检查权；签字栏和通知地址也出现 Sega。

这可以证明 Sega 的**投资者关系与协议权利**，但不能证明 NV2/Dreamcast 开发合同条款、终止金额或实际付款。

### C2. 9 份 S-1 链文件扫描

`notes/scan_all_nvidia_s1.py` 对 NVIDIA CIK `0001045810` 的 9 份 S-1/S-1A/S-1MEF 做统一定向扫描。结果保存在 `sources/recovery/sega-sec/s1-sega-scan.json`。

| 日期 / 类型 | Accession | Sega 命中 |
|---|---|---:|
| 1998-03-06 S-1 | 0001012870-98-000618 | 4 |
| 1998-04-24 S-1/A | 0001012870-98-001089 | 0 |
| 1998-06-08 S-1/A | 0001012870-98-001519 | 0 |
| 1998-07-27 S-1/A | 0000929624-98-001285 | 0 |
| 1998-11-20 S-1/A | 0001012870-98-003021 | 4 |
| 1998-12-23 S-1/A | 0001012870-98-003234 | 0 |
| 1999-01-13 S-1/A | 0001012870-99-000100 | 0 |
| 1999-01-20 S-1/A | 0000898430-99-000180 | 0 |
| 1999-01-22 S-1MEF | 0001012870-99-000186 | 0 |

8 次命中全部属于同一投资者权利协议的财务信息权、检查权、签字栏和地址。其余文件中的 “development agreement” 通用短语不能当作 Sega 开发合同。

### C3. 明确排除与未解决金额

- `https://www.sec.gov/Archives/edgar/data/1010026/0000891618-97-001792.txt` 是 **3dfx（CIK 1010026）与 Sega 的技术开发协议**，不是 NVIDIA 文件，已排除。
- 当前 NVIDIA SEC 链没有取得 NV2/Dreamcast 开发合同、终止协议、付款金额或付款凭证。
- 媒体中的 500 万/700 万美元说法没有被原始付款文件证明，继续保留金额冲突。
- “这 9 份文件没有发现”只描述当前检查范围，不等于证明合同从不存在。

后续有效路径是向 NVIDIA 与 Sega 公司/法律档案请求开发合同、终止协议、付款凭证、董事会批准和双方通信，不再无边界重复扫 SEC。

## D. 同步状态

- `source_index.csv`：新增 RC3-S01–S03，合计 33 项。
- `claim_ledger.csv`：新增 C035–C039，合计 39 条。
- `quotes.csv`：新增 Q045–Q050，合计 50 条。
- `ARCHIVAL-LEADS.csv`：更新 A14/A21/A25/A26，新增 A28/A29，合计 29 条。
- `SCENE-EVIDENCE-CARDS.md`：更新 SC-09/SC-16/SC-18，新增 SC-19，合计 19 张。
- `UNVERIFIED-QUOTES.md`：个人声明不再是 BLOCKED；两个仍 404 的听证标题继续隔离。

两个打开的 CSV 通过 Canvas 写入。GitHub 快照由本轮成功写入载荷重建，不覆盖用户正在编辑的真实本地文件。

## E. 冲突保留

- AMD 入职年份：1983 / 1984 继续并列。
- Oneida 地点：Clark County / Clay County 继续并列。
- Sega 金额：继续未定。
- 参考片哈希：仍由 Grok 统一复核，本任务没有重复检查或修改参考片。
- 公开可下载不等于商业成片可自由使用；权利状态仍须逐项审核。
