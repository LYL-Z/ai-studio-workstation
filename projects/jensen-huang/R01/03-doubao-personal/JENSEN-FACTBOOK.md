# JENSEN-FACTBOOK — R01 / 03-doubao-personal / P1

更新日期：2026-12-06  
范围：只建立事实链与证据索引，**不是传记成稿，不是分镜表，不是虚构场景**。  
配套表：`source_index.csv`（30 源）、`life_timeline.csv`（31 节点）、`claim_ledger.csv`（34 主张）。

## 0. 使用规则

- `VERIFIED`：已取得可定位的一手/权威文件，或有两个相符的可靠来源；不代表其中每一句企业自述都是独立评价。
- `REPORTED`：确有这样的本人/公司/学校表述，但尚缺独立旁证。
- `DISPUTED`：来源冲突，必须同时保留。
- `BLOCKED`：当前入口不可访问或尚未取得原文。
- `UNVERIFIED`：仅登记线索，禁止进入成片事实层。
- 本人回忆中的校园、家庭、对话和情绪，不等于独立档案；引用时保留“据其本人回忆”。
- 公司年表中的“首创”“销量”“影响力”是公司口径；技术史归属须列出共同创造者。
- Wikipedia 未作为事实依据。

## 1. 结论先行

1. **CHM 官方口述史已取得并全文读取。** `102809034` 是 16 页 PDF 文字稿，`102809035` 是 Moving Image/MOV 视频对象；两个编号对应不同资产，不应再写成“链接错误”。[S01][S02][S03]
2. 人生主链可以可靠搭起：台北出生 → 泰国童年 → 1973 年赴美 → Oneida → Oregon → OSU → AMD/LSI → Stanford → 1993 共同创立 NVIDIA → NV1 失败与 Sega 转折 → RIVA 128 → GeForce/CUDA → AI 系统。[S01][S04][S06][S07][S09][S12]
3. **AMD 起始年不能强行统一。** NVIDIA 当前董事页面写 1984–1985，2019 10-K 写 1983–1985；CHM 又说是毕业后首份工作、约一年后去 LSI。当前采用“1983/1984–1985，起始年有争议”。[S01][S04][S14]
4. **Oneida 县名存在口述稿错误。** CHM PDF 写 Clark County；NPR 和学校资料指向 Clay County。正文可用 Clay County，但必须在冲突表保留 CHM 原文。[S01][S11][S12]
5. NV1 的失败不是一句“芯片不好”：其二次曲面、前向纹理、无 Z-buffer 等路线与开发者需求及 DirectX 三角形生态错位；随后还有 Sega 合同、资金与工程方法的连续决策。[S01][S15][S16]
6. 2026 治理事件已有 SEC 主链，但**调查并未因此终结**；听证页面的任务书 URL 当前返回 404，不能根据导演截图编写问答或主持人意图。[S19]–[S25]

## 2. 核心一手来源与档案状态

| 来源 | 已核到什么 | 定位/限制 |
|---|---|---|
| [S01 CHM 口述史 PDF](https://www.computerhistory.org/collections/catalog/102809034) | 2024-08-09，Douglas Fairbairn、Hansen Hsu 采访，16 页，CHM Ref 2024.0118 | 本地保存 `sources/chm-oral-history/102809034-05-01.src.pdf`；SHA-256 `57C69F2925F1FDA10F85288E39A642E983B82B82E64AD8A216CD66861E7E359D` |
| [S02 CHM 视频](https://www.youtube.com/watch?v=0c8i4T9BSqY) | 视频标题、采访日期、采访者、馆藏说明 | 说明提示文字稿可能经受访者修改；公开 caption 端点返回空，未伪称取得逐字字幕 |
| [S03 CHM 目录](https://www.computerhistory.org/collections/catalog/102809034) | PDF 与视频对象的交叉链接 | `102809034=PDF`，`102809035=MOV`；目录 HTML 已保存 |
| [S04 NVIDIA 董事简历](https://www.nvidia.com/en-us/about-nvidia/board-of-directors/jensen-huang.md) | AMD 1984–1985、LSI 1985–1993、两校学位 | 与旧 10-K 的 AMD 起始年冲突 |
| [S06 NVIDIA 公司年表](https://www.nvidia.com/en-us/about-nvidia/corporate-timeline/) | 1993、1995 NV1、1997 RIVA 128、1999 GeForce 256、2006 CUDA、2016 DGX-1 | 企业自述，需与独立技术史搭配 |
| [S07 Stanford GSB 2024](https://www.gsb.stanford.edu/insights/jensen-huang-how-use-first-principles-thinking-drive-decisions) | 完整文字稿；MS'92、Denny's、Sega、CUDA、DGX-1 | 适合精确引用，不把第一人称回忆当独立档案 |
| [S09 OSU 2013](https://engineering.oregonstate.edu/all-stories/doing-important-hard-work-you-love) | BSEE 1984、Lori、AMD/LSI、校友采访 | 校方发布 |
| [S12 NPR 2012](https://www.npr.org/sections/alltechconsidered/2012/02/20/147162496/tech-pioneer-channels-hard-lessons-into-silicon-valley-success) | 1973 赴美、Oneida、校长与 Malachowsky 采访 | 独立旁证；明确 Clay County |
| [S13 CBS 2024 更正版](https://www.cbsnews.com/news/meet-nvida-ceo-jensen-huang-company-powering-ai-today-60-minutes-transcript/) | Denny's、AMD/LSI、DGX-1、共同创业 | 页面注明 2024-05-01 更正：补回 Curtis Priem，并更正 AMD 任职时间 |

## 3. 人生事实链

### A. 出生、泰国与 Oneida

- **C001 / VERIFIED**：黄仁勋在 CHM 中直接回答：“I was born in Taipei, Taiwan, February 17th, 1963.”（S01，PDF p.2）
- **C002 / REPORTED**：他回忆约五岁时因父亲参与炼油厂工作移居泰国，在泰国生活约四年；1973 年因社会动荡，父母先送他和兄长赴美。（S01，p.2）
- **C003 / VERIFIED**：1973 年赴美的本人叙述与 NPR 2012 报道一致。NPR 还记录了 Oneida 校长 Bud Underwood 对当时学校劳动制度的说明。（S01 p.2；S12）
- **C004 / DISPUTED**：CHM 文字稿写 “Clark County, Kentucky”，NPR 明确写 Clay County，校方亦以 Oneida 的 Clay County 历史为背景。后续写作采用 Clay County，但不得删掉冲突记录。（S01/S11/S12）
- 学校经历可写劳动、学习与适应，不可根据《奥本海默》视觉风格虚构“受辱即立志”的心理因果。Malachowsky 对“坚韧”的评价见 NPR，而不是黄仁勋自述的确定心理公式。（S12）

### B. OSU、Lori、Stanford、AMD 与 LSI

- **C006**：OSU 校方与 NVIDIA 简历均给出 BSEE 1984。（S04/S09）
- **C007**：CHM 与 OSU 均记载他在电气工程基础实验室与 Lori 相识、搭档；不能从“要看我的作业吗”等自述台词延伸出未经记录的约会场景。（S01 p.3；S09）
- **C008**：Stanford 2024 中他自称 “MS '92”；NVIDIA 简历确认 MSEE，但未给年份。两者合并可写 1992。（S04/S07）
- **C009 / DISPUTED**：AMD 任职起始年保留 1983 与 1984 两个官方版本。CHM 的“毕业后首份工作”和“大约一年后 LSI 来招揽”使 1984–1985 更易理解，但不足以证明旧 10-K 错。（S01 pp.4–5；S04/S14）
- **C010**：LSI 1985–1993 一致；2019 10-K 进一步给出 Director of Coreware。CHM 说明他通过 LSI 与 Sun 的项目认识 Chris Malachowsky 和 Curtis Priem，并参与 Sun Dragon、Lego graphics、SPARCstation 1 等相关工作。（S01 pp.5–6；S14）
- **教育理念只能归因为本人叙述**：John Hennessy、Carver Mead 的影响见 CHM p.3；不要写成 Hennessy 单独把 CUDA 交给他，或把复杂技术史写成单导师故事。

### C. 1993 共同创立：到底要解决什么问题

**C011–C013 / VERIFIED**：

1. 三位共同创始人是 **Jensen Huang、Chris Malachowsky、Curtis Priem**。CBS 早期版本漏掉 Priem，后已公开更正，说明“只写 Jensen 与 Chris”是已知错误路径。（S06/S07/S12/S13）
2. 1993-04-05 是公司创立纪念日；2019 10-K 给出“1993 年 4 月在 California 注册”。Denny's 是构想讨论地点，不应把餐厅会面等同法律注册动作。（S06/S07/S14/S17）
3. 他们面对的不是“做一块更快的显卡”这么简单，而是：图形等工作负载计算强度很高，专用流水线能否加速；同时硬件快速迭代，软件投资如何跨代保留。（S01 pp.6–8）
4. CHM 明确把统一驱动/虚拟化架构的思路归功于 **Curtis、David Rosenthal、Chris**。IEEE 的 NV1 技术史也把 Priem、Rosenthal、Malachowsky 的工程角色分开记录。后续任何“黄仁勋独自设计统一架构”的说法都应退回。（S01 pp.6–7；S15）

### D. NV1、NV2、Sega：失败、自救和实际学到的工程方法

**C014–C018 / VERIFIED**：

- CHM 中黄仁勋列出早期三项技术选择：曲面而非三角形、forward texturing 而非 inverse texturing、无 Z-buffer 而非 Z-buffer；他随后承认 “We got it exactly wrong.”（S01 pp.9–10）
- 这些选择有降低成本和内存压力的工程动机，但开发者难以采用；DirectX 与三角形生态成为主流后，架构错位变成生存问题。（S01 pp.9–10；S15/S16）
- 与 Sega 的合同既提供资金，也把公司绑定在错误方向上。黄仁勋的决策顺序是“先走正确技术路线，再处理合同与资金后果”，随后向 Sega 说明情况、请求解约，并请求资金支持。（S01 pp.10–11）
- **金额暂不写死**：本阶段未取得 Sega 合同或付款原件，不把二手报道中的 500 万/700 万美元写成已核事实。
- 工程自救不只是“更努力”：团队改变验证方法、引入 Ikos 仿真器，在 tape-out 前进行软硬件协同，约九个月完成转向后的产品。这个故事的工程含义是**缩短反馈闭环、在流片前验证系统**。（S01 pp.10–11）
- 1997 年 RIVA 128/NV3 是转向后的关键产品。公司年表称前四个月出货超过 100 万，标作公司口径，不伪装成独立审计。（S06/S16）

### E. GeForce、CUDA、AlexNet、DGX-1：归属必须完整

- **C020**：1999 年 GeForce 256 被 NVIDIA 定义为首款“GPU”。写作时用“NVIDIA 以 GPU 命名/定义该产品”，不要抹去更早的 3D 图形芯片与行业共同积累。（S06；S15 对早期 3D 芯片有回顾）
- **C021**：2006 年 CUDA 推出。Stanford 2024、公司年表和 2019 10-K 相互印证；其基础包括可编程图形、Cg、共享内存、SM、软件工具链和外部研究者，不能归为单人发明。（S01 pp.11–13；S06/S07/S14）
- **C022**：2012 AlexNet 论文作者是 **Alex Krizhevsky、Ilya Sutskever、Geoffrey Hinton**。摘要明确使用高效 GPU 卷积实现；本阶段只据此写“GPU 实现是论文方法的一部分”，不写“黄仁勋制造 AlexNet”。（S18）
- **C023**：2016 年首台 DGX-1 交付 OpenAI，有 Stanford 与 CBS 的相互印证。黄仁勋后来的 “from it came ChatGPT” 是回溯性因果表述，不能压缩成“这一台机器直接生成了 ChatGPT”。（S07/S13）
- 后续技术链应由 02 技术组继续展开论文、GPU 型号、CUDA 贡献者和 DGX 配置；本文件不替代 P2。

## 4. 可直接引用的管理理念原话

| 主题 | 原文 | 定位 | 使用限制 |
|---|---|---|---|
| 优先级 | “I have plenty of time.” | S01，PDF p.4 | 是京都园丁故事引出的个人工作观，不是时间管理万能结论 |
| 正确决策 | “Make the right decision first, the consequence you will think about second.” | S01，p.10 | 语境是 NV1/Sega 危机，不能脱离语境滥用 |
| CEO 责任 | “The CEO is singularly responsible for the strategy of the company.” | S01，p.15 | 指责任归属，不是说战略由 CEO 一人想出 |
| 管理跨度 | “I tend not to be very operational… I take myself out of the day-to-day meetings.” | S01，p.15 | 与“hands-on”并列引用，避免断章取义 |
| 创业心态 | “How hard can this be?” | S01，p.16 | 他同时强调实际“insanely hard”，不能只引用前半句 |

## 5. 2026 公共治理事件：只写文件能支持的内容

| 日期 | 可核事实 | 证据状态 |
|---|---|---|
| 2026-11-08 | NVIDIA 董事会宣布由独立董事与外部独立律师启动调查；当时声明称没有理由相信国家安全或公司机密已受损。 | [S22] 董事会声明；这是当时董事会立场，不是法院结论 |
| 2026-11-11 | 董事会接受黄仁勋辞去 President、CEO、董事，立即生效；Colette Kress 任临时 CEO，Harvey Jones 任董事长。 | [S19] 8-K Item 5.02；文件签署日为 11-12 |
| 2026-11-22 | 董事会恢复其三个职务，立即生效。 | [S20] 8-K；文件签署日为 11-23 |
| 2026-11-23 | 新闻稿称董事会一致投票复职，过程中收到美国政府高层意见，董事会据此相信复职不构成国家安全风险；独立调查仍继续。 | [S21] 公司声明；不得写成司法机关认定“无风险” |
| 2026-12-04 | NT 10-Q 称无法按期提交季报，披露调查、出口管制复核与内控重大缺陷；同时明确称这些缺陷未导致历史财报错报。 | [S23] SEC 文件；须并列“未错报”和“旧 ICFR 结论不再可依赖” |

**当前不能写**：调查已经终结、国会已有正式结论、个人已被起诉/定罪、董事会调查证明所有指控属实。所查文件不支持这些句子。

## 6. 冲突与未决清单

| 编号 | 冲突/缺口 | 当前处理 |
|---|---|---|
| D01 | AMD 起始年：1983 vs 1984 | `DISPUTED`；正文保留两说，待雇佣档案或更早 SEC 文件 |
| D02 | Oneida：Clark County vs Clay County | `DISPUTED`；采用 Clay County，同时保留 CHM 原文 |
| D03 | CHM 编号 102809034/035 | 已解决为 PDF/MOV 两个资产，不是简单链接错误 |
| D04 | Sega 付款金额、合同日期 | `UNVERIFIED`；未取得合同/付款原件，不写具体金额 |
| D05 | Sega CEO 姓名 | CHM 转写 “Irmajiri”；本阶段不在正文强行补全拼写 |
| D06 | Senate 2026-12-02 | `BLOCKED`；任务书 URL 当前 404，待听证组正式页面/逐字稿 |
| D07 | House 2026-12-03 | `BLOCKED`；任务书 URL 当前 404，待听证组正式页面/逐字稿 |
| D08 | CRS IF13460 | `BLOCKED`；robots.txt 禁止自动访问，未绕过 |
| D09 | CHM 逐字字幕 | 官方 PDF 已得；YouTube caption 为空，不伪造时间码字幕 |
| D10 | 任务书参考片哈希 | 与本地及公开 LFS 指针不符，详见第 8 节 |

## 7. 对九张导演方案截图的证据审查

这些截图是 **ChatGPT 输出的创意方案**，不是一手资料。可采用其“技术命运—公共质询”的结构问题，不可直接采用其事实句。

| 截图中的方向 | 审查结论 |
|---|---|
| “两段听证”与具体问答 | 当前两个官方 URL 均为 404，标 `BLOCKED`；不得按截图生成议员提问或 Jensen 回答 |
| “听证结构被定调为批判” | 即使邀请信存在，也只能证明其关注点，不能代替实际问答或推断主持人预设结论 |
| “外国情报行动” | S22 的准确层级是董事会在报道背景下启动调查；不是法院认定 |
| “DGX-1 交付 OpenAI → ChatGPT” | 交付可核；“from it came ChatGPT”须标为黄仁勋回溯性表述，不能拍成单一直接因果 |
| “共同创业” | 必须保留 Malachowsky、Priem，并在统一架构处补 David Rosenthal；CBS 的公开更正正是警示 |
| “LSI 学到抽象与协同设计” | CHM pp.5–6 支持这是其本人职业理解；不可把 LSI 经历写成后来 CUDA 的唯一原因 |
| “个人生活场景” | 只能使用明确公开且有来源的材料；不应为戏剧张力编造家庭对话、表情或心理活动 |

## 8. 参考片、公开访问与版权阻断

### 8.1 实测与任务书不一致

| 文件 | 任务书登记 | 当前本地/公开 LFS 实测 |
|---|---|---|
| `SVID_20261206_155312_1.mp4` | 858,016,320 B；`03EE9BC0…` | **517,807,236 B**；SHA-256 **`0A81D1C8C027D97455430872E2F1A7B3C0BCB356BEE0E752873951F3AD83E97D`** |
| `SVID_20261206_165531_1.mp4` | 152,097,469 B；`08078B2B…` | **340,112,875 B**；SHA-256 **`2071BD327CEA2D1F11A02C37611F6E7B4918F6DD5971FFBFF814ED6E3DE45599`** |

本地 ffprobe：第一段 183.220 s、3134×1440、50 fps；第二段 116.265 s、3092×1440、50 fps，均含 H.264 视频与 AAC 音频。它们是片段，不应登记为整部长片。

### 8.2 内容与公开性已实际检查

- 各抽一帧仅用于内部检查：第一段出现“导演 克里斯托弗·诺兰”字幕，第二段出现《奥本海默》角色画面，支持“受版权保护的电影片段”判断。
- GitHub 仓库 `LYL-Z/ai-studio-workstation` 的 API 返回 `visibility=public`。
- `imports/奥本海默/` 下两个 Git 文件是 134 字节 LFS 指针；指针中的 OID 和大小与当前本地文件一致。
- 对两个公开 `media.githubusercontent.com` URL 仅做 **HEAD**，均返回 **HTTP 200**，Content-Length 分别为 517,807,236 与 340,112,875。**未下载云端媒体正文。**

### 8.3 必须执行的处理

**这是公开发布阻断项。** 建议立即把仓库改为私有，或移除公开仓库中的 LFS 指针及对应公开对象，并审查 Git/LFS 历史；同时保留本地合法研究副本。此处只报告，不擅自删除、不推送、不修改仓库。

在版权与肖像审核通过前：不得将片段交付公网、不得把画面当作 Jensen 历史影像、不得作为未来生成训练的默认输入；只允许内部镜头语言研究。

## 9. 交给后续阶段的接口

- **P2 技术链**：从 S01 pp.11–13、S06、S07、S14、S18 继续；补 CUDA 具体贡献者、AlexNet GPU 配置、DGX-1 原始发布资料。
- **P3 听证链**：先解决 S24/S25 的正式页面与逐字稿，再建立 `question / answer / follow-up / evidence`；不得借用截图。
- **P4 档案资产**：S01/S03/S11/S15/S16 提供图片线索；所有图片仍需授权与版权检查。工具结果中的 NV1、RIVA 128 架构图和芯片照片仅是定位线索，不等于可自由使用。
- **P5 资产与时间轴**：以 `life_timeline.csv` 为事件入口；2026 听证两行仍为 BLOCKED，禁止进入自动分镜。

## 10. 本阶段未做

- 未生成传记文章、分镜、虚构对白或新闻视频。
- 未上传新文件、未修改远端仓库、未删除参考片。
- 未调用即梦、剪映云端生成或任何付费 API。
- 未把其他 Agent 的共享目录文件写入本包；所有产出均在 `03-doubao-personal` 内。
