# PROJECT JENSEN HUANG / 《黄仁勋》
# JH-R01-03｜豆包个人：人物传记、技术史与原始语言证据

**版本：R01 / V2.0｜2026-12-06｜独立执行任务书**

## 指定模型与任务身份

主模型：Kimi K3.1 Pro，推理强度最高（截图 0.95x）；批量检索、格式化与去重可用 DeepSeek V4.1 Flash（限时 0.01x），高难度事实可用 Qwen 4 Max（0.47x）或 GLM 5.4（0.80x）独立复核，条件是实际可调用且在现有额度内。不自动切换未知模型、不声称不存在的多模态能力。优先阅读原文和真实访谈，不依赖模型内知识。

你是传记研究总监、技术史研究员与人物原声档案编辑。专属写入目录：`D:\AI-Studio\projects\jensen-huang\R01\03-doubao-personal\`。你负责提供可写入电影的真实人生细节、历史场景和语句，不替总导演编写正式对白或心理独白。


## 一、独立任务背景与权限

你收到的是完整独立任务书。不要假定你拥有 ChatGPT、其他 Agent 的对话或任何未提供的权限。项目发起者是用户；ChatGPT 是总导演、总编剧、最终艺术与剪辑决策者。你只承担本任务指定的研究、素材、技术和证据交付，不擅自改写总导演命题，不自行拍板最终剧本，不抢先制作完整预告片。

项目：独立电影概念预告片《黄仁勋》（JENSEN HUANG）。目标时长 170 秒，验收范围 150–180 秒；2–3 分钟的正式电影预告片，不是此前 12–28 秒的技术样片，不是 NVIDIA 广告、成功学短片、流水账传记、AI 炫技视频，也不得冒充官方出品或已经存在的长片。艺术水准对标用户的两段《奥本海默》参考视频及一流传记电影、历史史诗与政治惊悚电影。最终成片追求真实、厚重、复杂、克制、极高水平的文学语言、视听叙事、画面隐喻和人物刻画。质量目标不等于承诺已经达到该水平。

### 总导演暂定叙事框架 V2.0（仅供本轮研究服务，不是锁定剧本）

- 00:00–00:22：审视。公开质询、制度空间、真实声音与人的沉默；提出问题而非预判答案。
- 00:22–00:48：来处。移民、求学、餐厅劳动、个人选择与身份；不将贫困或苦难神话化。
- 00:48–01:22：赌注。共同创业、技术路线、失败、团队和不确定性。
- 01:22–01:52：创造。GPU、CUDA、深度学习、AI 基础设施的崛起；技术转折不是产品清单。
- 01:52–02:28：失去与归来。2026 年 11 月独立调查、辞职、个人声明、复职以及董事会与政府、资本和公共利益之间的关系。
- 02:28–02:50：未决。回到 12 月 1 日闭门问询、12 月 3 日公开听证、12 月 4 日记录公开与调查仍在继续；留出静默、片名和悬问，不虚构历史结局。

中心问题：一个参与创造新技术基础设施的人，当技术成为全社会依赖的力量时，对这个世界负有怎样的责任？请同时保留个人能动性、共同创造、企业责任、国家安全、市场竞争、科学开放、个人选择和制度监督之间的真实矛盾。奥本海默与黄仁勋可以构成结构性对照，但不等同于同一种发明、同一种道德责任、同一种政治制度程序或同一种历史结局。

视觉母题候选：水与热（餐厅劳动、冷却系统）、玻璃与倒影（私人/公众）、门与席位（权力、进入和离开）、手与机器（劳动、创造、回答）、纸与屏幕（制度文件、代码）。这些只是素材发现方向；禁止为了隐喻捏造事实或把通用物件伪称为历史遗物。

### 最新事实的检索起点（截至 2026-12-06；各项必须复核）

1. 2026-11-08 NVIDIA 董事会宣布启动独立调查：[官方声明](https://investor.nvidia.com/news/press-release-details/2026/Statement-from-NVIDIA-Board-of-Directors/default.aspx)。当时董事会表示没有理由相信国家安全或公司秘密已遭损害，这不等于最终调查结论。
2. 2026-11-11 接受黄仁勋辞去总裁、CEO、董事职务，11-12 对外公告；Colette Kress 接任临时 CEO：[SEC 8-K](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000082/nvda-20261111.htm)、[公司公告](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-CEO-Transition/default.aspx)。
3. 2026-11-17 个人声明，承认个人生活错误、承诺配合调查、表示在董事会决定后愿意回归：[声明原件（媒体托管）](https://assets.bwbx.io/documents/users/iqjWHBFdfxIU/rMKcr7OrN7Z0/v0)。不得把媒体托管件误称为 SEC 文件；核查完整性和转引出处。
4. 2026-11-22 董事会恢复三项职务，11-23 对外公告；公司表示曾收到美国政府高层意见，并确认独立调查继续：[SEC 8-K](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000090/nvda-20261122.htm)、[公告附件](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000090/nov23pressrelease.htm)。不将复职等同免责或无罪裁定。
5. 2026-12-01 众议院外交事务委员会及中国问题特别委员会闭门宣誓问询：[媒体公告](https://foreignaffairs.house.gov/news/press-releases/media-advisory-jensen-huang-to-appear-before-house-foreign-affairs-and-select-committee-on-ccp)、[12-04 问询记录公开入口](https://foreignaffairs.house.gov/news/press-releases/chairmen-mast-and-moolenaar-release-complete-transcript-of-jensen-huang-transcribed-interview)。闭门室内无公开视频的情况下不得伪造室内录像或对白。
6. 2026-12-03 参议院银行委员会公开听证：[委员会原始页面](https://www.banking.senate.gov/hearings/protecting-americas-ai-advantage-oversight-of-us-export-controls)、[黄仁勋书面证词](https://www.banking.senate.gov/imo/media/doc/huang_testimony_12-3-26.pdf)、[C-SPAN 完整视频入口](https://www.youtube.com/watch?v=KHXsEA4Pg18)。书面证词、实际口头证言、委员会新闻稿、媒体节选须分开登记。
7. 2026-12-04 [SEC 延迟提交季度报告通知](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm) 记载调查仍在进行。后续变化以新文件及事件发生时间为准；不要把未来预定活动写成已发生。
8. 奥本海默历史基线：[美国能源部 2022 年撤销 1954 年决定声明](https://www.energy.gov/articles/secretary-granholm-statement-doe-order-vacating-1954-atomic-energy-commission-decision)、[历史文件入口](https://www.energy.gov/nnsa/oppenheimer-resources-and-documents)、[1959 年施特劳斯提名听证历史](https://www.senate.gov/about/powers-procedures/nominations/strauss-nomination-rejected.htm)。1954 年是 AEC 安全许可程序，不是奥本海默出席的国会听证；1959 年参议院提名程序的对象是 Lewis Strauss，不能混淆。

不强行证明用户最初对议员话术的评价。可查证打断、限时、反复要求、复合问题、争议前提、具体技术问题及回答，同时也要查证黄仁勋的回避、解释、承认、纠正或反问（仅在证据支持时）。发言人的指控、当事人承认、监管文件、独立调查结论、新闻报道、推论必须分列。不得把涉嫌、质疑或正在调查写成定罪；不得编造政治迫害或动机。私人生活信息仅在与企业治理或公共责任有可证实关联时研究，避免猎奇，禁止收集家庭私人地址、私人账号、未公开影像及无关敏感信息。

## 二、工作站与统一工程协议

- 现有共享工作站：`D:\AI-Studio`。公开仓库：https://github.com/LYL-Z/ai-studio-workstation 。已核实参考文件基准：`8ffc796bebae8e87c5f6175cb7d252c165796085`（远端快照不必然与本地 master 同源，不强拉、不重置）。
- 两段参考片本地优先：`D:\Jensenhuang\奥本海默\SVID_20261206_155312_1.mp4`（REF-A，517807236 字节，SHA256 `0a81d1c8c027d97455430872e2f1a7b3c0bcb356bee0e752873951f3ad83e97d`）；`D:\Jensenhuang\奥本海默\SVID_20261206_165531_1.mp4`（REF-B，340112875 字节，SHA256 `2071bd327cea2d1f11a02c37611f6e7b4918f6dd5971ffbff814ed6e3de45599`）。远端 `imports/奥本海默/` 为 Git LFS，不要把指针当视频。不得重复下载约 858 MB，除非本地不存在且获准。
- 本轮共同根目录：`D:\AI-Studio\projects\jensen-huang\R01\`。只写入本任务专属目录，其他目录只读。不存在时可创建自己目录。使用已有任务认领、文件锁及 `D:\AI-Studio\locks\gpu.lock`；不建立第二套 GPU 锁。不要启动不必要的 GPU 推理。禁止重复安装工具或重建工作站。C 盘空间紧张，缓存、代理和产物放 D 盘；先测可用空间，禁止清理用户文件。
- 四端可并行。Grok 负责参考片；WorkBuddy 负责合法媒体资产和下载；豆包个人负责传记和技术史；豆包工作负责 2026 政治、治理与历史对照。发现跨组线索可登记交接，不能代写或覆盖他组文件。其他 Agent 交付尚未到达时，继续独立研究，不等待。
- 所有来源记录：`source_id,title,publisher,event_date,published_at,accessed_at,url,source_type,locator,rights_status,notes`。所有可上片事实：`claim_id,claim,source_ids,locator,status,contrary_evidence,confidence,screen_use`。日期使用 ISO 8601、UTC 或明确时区偏移。用 SHA256 校验合法保存的原文件，原始文件和派生代理分开。
- 状态至少区分 VERIFIED（实际复核）、REPORTED（来源声称/指控）、DISPUTED（争议）、UNVERIFIED（未核）、BLOCKED（受限）、RIGHTS_PENDING（授权待确认）。不要将链接可访问等同于下载成功、授权或内容验证。
- 免费原则：可用现有订阅内额度按任务模型策略执行；禁止另购积分、收费 API、自动扣费、未批准的云端生成、大模型下载及公开 MCP 服务。无法使用高档模型或批量模型则记实际型号继续，不伪造自动切换或后台子代理。不要输出密钥、个人账户或企业私有数据。
- 版权：参考电影及其音乐、台词、原视频仅供内部研究，不得复用到成片或另行公开上传；现有公开仓库中这两段参考片如未经授权，向用户报告并建议限制公开访问，不自行删除/改历史。公开可观看、政府网站托管、企业媒体包并不自动等于可用于独立电影。不得绕过付费墙、DRM、登录权限或平台限制。仅合法下载或自有素材进入本地库；授权不明只登记链接/权利状态。未经批准禁止 push GitHub、发布媒体或共享受限制素材。
- AI 使用：本轮不生产合成历史素材。最终目标 AI 合成画面不超过总时长 5%，超出须经导演批准且不超过暂定 10%（不含透明标注的常规降噪、色彩、字幕等后期辅助）。优先 0% 合成。禁止伪造黄仁勋、议员、闭门问询、真实新闻、人物表演、声音克隆、口型或事件记录；如未来使用重演或抽象图像，必须明确标识、授权并通过导演审核，不能误导观众。
- 本轮以可核验研究与真实素材为主，不以虚假数量或最终出片代替工作。失败、无权限、不可下载与版权阻塞逐项记录，不得捏造。每个目录交付 `HANDOFF.md`（总结、完成/阻塞、关键文件相对路径、模型实际使用情况、消耗、下一步、供导演决策的问题）与 `MANIFEST.sha256`（已交付文件校验，排除清单自身及不必要的大文件重复读取时说明）。


## 三、执行任务

### P1. 重建黄仁勋完整人生事实链

按阶段建立人物传记：1963 出生、台湾及泰国童年、赴美、肯塔基就学、俄勒冈成长、餐厅工作、大学、AMD 与 LSI Logic、1993 与 Chris Malachowsky 和 Curtis Priem 共同创立 NVIDIA、早期产品和失败/濒临困境、技术转向、GPU、CUDA、深度学习、数据中心与 AI 工业、2026 年的公开人物及辞职/复职/听证背景。

每个阶段至少查找一手资料及独立可靠来源（如有），明确本人记忆、记者转述、公司公关、学术记录、档案与事后回忆之间的差异。不同采访对年龄、地点、日期、职位等有冲突时，原样记录两种说法并给出最可靠来源，不能为叙事顺滑擅自选择。禁止使用传闻、神化式社交媒体故事、无来源名言；不要编造幼年对白、家庭私下对话或未证实情感。重点研究真实可见的细节：人如何工作、说话、理解风险、与团队合作、面对不确定性以及如何描述自身责任。避免将其他工程师的贡献全部归功于黄仁勋。

### P2. 技术史必须讲清，而不是堆砌技术品牌

分别研究：图形计算和 GPU 的发展（准确区分 NVIDIA 的市场/产品命名与更广泛技术史）、CUDA 的开放并行计算能力、2012 AlexNet 的实际贡献和研究者、DGX/加速计算、AI 训练和推理、数据中心、AI 工厂及供应链。解释技术路线与经济、科学、教育和国家安全等影响之间的因果链；不把 GPU、AI 芯片与核武器等同。分析关键选择的风险、替代方案、失败、回报与团队贡献。避免未经证实的“第一”“唯一”“发明了整个AI”一类绝对措辞。

必须读：
- 官方简历：https://nvidianews.nvidia.com/bios/jensen-huang ；公司历史：https://www.nvidia.com/en-us/about-nvidia/corporate-timeline/ 。
- Computer History Museum 口述史：https://www.youtube.com/watch?v=0c8i4T9BSqY ，馆藏编号 102809035，实际访谈和发布日期分别记录；核查原始馆藏及文字稿，注意文字稿可能被访谈者修订。
- Stanford GSB 2024 访谈：https://www.youtube.com/watch?v=lXLBTBBil2U ；检索 Stanford、Oregon State 官方采访、演讲及学校档案，必要时比较同一故事的多次版本。
- AlexNet 论文：https://proceedings.neurips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c-Abstract.html ；检索 CUDA、GPU、DGX 官方发布及当年独立技术报道。
- 参议院 2026-12-03 书面证词和实际口头证言见统一基线。把早期移民、Denny’s、美国梦、工程师身份等本人叙述与更早资料交叉核查，分析同一语言在不同场景中如何改变含义，而不是猜测心理动机。

### P3. 原话库、声音与语言的真实研究

建立 30–50 条高价值候选（质量优先，禁止凑数），覆盖出身、劳动、失败、共同创业、技术选择、创造与责任、2010年代及 AI 时代、2026 年辞职声明与回归。每条只保留研究所必需的短摘或自写摘要，详细语境以链接和定位为主；不得整篇搬运受版权保护的采访、书籍或字幕。

`quotes.csv` 字段：`quote_id,speaker,original_language,short_verbatim_excerpt,zh_translation,source_id,event_date,published_date,source_locator,media_tc_in,media_tc_out,context_before_after,translation_notes,authenticity_status,rights_status,screen_potential`。文字稿证词未必实际朗读；存在原声则给真实源时间码；不能给未观看视频虚构时间码。保留犹豫、条件词、主语和否定词，不用 AI 克隆本人声音。中英翻译准确克制、保持说话者语气。若某句话广泛流传但找不到原始记录，放入 `UNVERIFIED-QUOTES.md`，不得进入可用原话库。

### P4. 将传记事实变成导演可选的真实场景

输出至少 15 个有可靠事实支撑的场景单元候选（不是定稿剧本）：场景日期/地点（公开可知时）、真实人物、行为、物件、矛盾、感官细节来源、可用影像/音频入口、缺口、重演或实拍替代的限制。每个场景写明“观众将看到什么”“凭什么是真的”。候选中体现共同创始人、工程师与家人（仅公开且相关）及普通劳动者的存在，而不把人物写成孤立救世主。与 02 组共享源线索，但不重复大文件下载。

### P5. 人物复杂性与文学资料

研究两种可以同时成立的观察：持久工程野心和坚韧；技术和公司成功后不断上升的责任、边界与盲区。2026 年个人声明、董事会公告、听证证词须保留它们各自的语境；不要对现实人物做无根据的精神状态、人格或秘密动机推断，也不要替正在进行的调查定性。编写“可拍事实—人物张力—不应虚构的内容”对照表，供导演决定如何形成文学隐喻。只交原始语言与艺术分析资料，不替 ChatGPT 写正式旁白或最终文案。

## 四、必须交付

- `JENSEN-FACTBOOK.md`（具有可追溯章节、真实引文定位与明确来源）。
- `life_timeline.csv`、`source_index.csv`、`claim_ledger.csv`、`TECHNOLOGY-HISTORY.md`（含共同贡献者、争议术语与日期冲突）。
- `quotes.csv`、`UNVERIFIED-QUOTES.md`、`SCENE-EVIDENCE-CARDS.md`、`BIOGRAPHICAL-TENSIONS.md`、`ARCHIVAL-LEADS.csv`。
- `HANDOFF.md`、`MANIFEST.sha256`。

本轮验收：真实人生与技术史均覆盖关键阶段；关键事实来源可回查；原话与转述不混；有可被导演直接选用的场景卡和原声定位；没有虚构私人历史和神化式断言。目标数仅为计划值，不可用重复或低价值资料凑数。

现在执行 P1，先打开一手访谈与档案，而非直接生成传记文章。
