from __future__ import annotations
import csv
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NOW = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
OWNER = "doubao-work-p1"

sources = [
("S00","R01-03任务书","user-provided","2026-12-06 received","TASK_BRIEF","","TASK-R01-03.md","INPUT_ONLY","工作要求与待核线索","任务书中的事实和哈希仍须独立核验"),
("S01","Oral History of Jensen Huang（16页官方文字稿）","Computer History Museum / Douglas Fairbairn / Hansen Hsu","2024-08-09","PRIMARY_INTERVIEW","https://www.computerhistory.org/collections/catalog/102809034","sources/chm-oral-history/102809034-05-01.src.pdf","VERIFIED","人生史、创业、管理","CHM Ref 2024.0118；PDF目录号102809034；YouTube说明提示文字稿可能经受访者修改"),
("S02","Jensen Huang: Accelerating Innovation（CHM视频）","Computer History Museum","2024-08-09","PRIMARY_INTERVIEW_VIDEO","https://www.youtube.com/watch?v=0c8i4T9BSqY","sources/chm-oral-history/0c8i4T9BSqY_page.html","METADATA_VERIFIED","视频身份、拍摄日期、馆藏关系","页面完整；公开caption端点返回空，未据此生成逐字稿"),
("S03","CHM catalog 102809034","Computer History Museum","2024-08-09","ARCHIVE_CATALOG","https://www.computerhistory.org/collections/catalog/102809034","sources/chm-oral-history/catalog-102809034.html","VERIFIED","PDF身份与下载入口","102809034=PDF；页面交叉链接102809035=Moving Image/MOV，两者不是同一文件"),
("S04","Jensen Huang — Board of Directors biography","NVIDIA","accessed 2026-12-06","OFFICIAL_BIO","https://www.nvidia.com/en-us/about-nvidia/board-of-directors/jensen-huang.md","","VERIFIED","AMD/LSI年份、学位","当前页面写AMD 1984–1985、LSI 1985–1993"),
("S05","Jensen Huang — NVIDIA Newsroom bio","NVIDIA","accessed 2026-12-06","OFFICIAL_BIO","https://nvidianews.nvidia.com/bios/jensen-huang","","VERIFIED","现任/曾任职务与正式简历","含2026复职后的措辞；企业自述技术贡献需与独立来源分开"),
("S06","NVIDIA Corporate Timeline","NVIDIA","accessed 2026-12-06","CORPORATE_TIMELINE","https://www.nvidia.com/en-us/about-nvidia/corporate-timeline/","","VERIFIED","创立、NV1、RIVA、GeForce、CUDA、DGX","公司年表是里程碑入口，不是独立评价"),
("S07","Jensen Huang on How to Use First-Principles Thinking","Stanford Graduate School of Business","2024-03-08","PRIMARY_INTERVIEW_TRANSCRIPT","https://www.gsb.stanford.edu/insights/jensen-huang-how-use-first-principles-thinking-drive-decisions","","VERIFIED","Stanford MS'92、创业、Sega、CUDA、DGX-1","页面含完整文字稿及嵌入式视频"),
("S08","NVIDIA Founder Jensen Huang - Stanford GSB 2024","Stanford Graduate School of Business","2024-03-08","PRIMARY_INTERVIEW_VIDEO","https://www.youtube.com/watch?v=lXLBTBBil2U","","REGISTERED","S07视频原件","本阶段以S07完整文字稿为引用主入口"),
("S09","Doing important, hard work you love","Oregon State University Engineering","2013-10-29","UNIVERSITY_INTERVIEW","https://engineering.oregonstate.edu/all-stories/doing-important-hard-work-you-love","","VERIFIED","BSEE 1984、Lori、AMD/LSI、校友身份","校方采访与文字稿"),
("S10","$50 million gift helps launch Oregon State research center","Oregon State University","2022-10-18","UNIVERSITY_NEWS","https://news.oregonstate.edu/news/50-million-gift-nvidia-founder-and-spouse-helps-launch-oregon-state-university-research-center","","VERIFIED","家庭公开信息、捐赠、校友关系","校方发布"),
("S11","Huang Hall","Oneida Baptist Institute","2019","SCHOOL_ARCHIVE","https://www.oneidaschool.org/about/huanghall.cfm","","VERIFIED","Oneida学习经历与2019捐建","页面称三兄弟中的两位就读，具体姓名细节不扩写"),
("S12","Tech Pioneer Channels Hard Lessons Into Silicon Valley Success","NPR / Steve Henn","2012-02-20","INDEPENDENT_REPORT","https://www.npr.org/sections/alltechconsidered/2012/02/20/147162496/tech-pioneer-channels-hard-lessons-into-silicon-valley-success","","VERIFIED","1973赴美、Oneida、Malachowsky独立评价","含学校校长与共同创始人采访；明确Clay County"),
("S13","NVIDIA CEO Jensen Huang on powering AI today","CBS News / 60 Minutes","2024-05-01","INDEPENDENT_REPORT","https://www.cbsnews.com/news/meet-nvida-ceo-jensen-huang-company-powering-ai-today-60-minutes-transcript/","","VERIFIED","Denny's、AMD/LSI、DGX-1、共同创业","页面注明2024-05-01更正：最初版本漏掉Curtis Priem，并更正AMD任职时间"),
("S14","NVIDIA 2019 Form 10-K","NVIDIA / SEC","2019-02-21","REGULATORY_FILING","https://d18rn0p25nwr6d.cloudfront.net/CIK-0001045810/45639d72-a351-401c-ac80-4a14b9d68ca0.pdf","","VERIFIED","AMD 1983–1985、LSI职务、IPO日期","与S04的AMD起始年1984冲突，保留两说"),
("S15","Nvidia’s Quadratic Processor, the NV1","IEEE Computer Society / Jon Peddie","2021-01-18","INDEPENDENT_TECH_HISTORY","https://www.computer.org/publications/tech-news/chasing-pixels/nvidias-quadratic-processor-the-nv1","","VERIFIED","NV1架构、Sega、NV2与失败","作者为图形行业分析师；含同时代引用"),
("S16","Famous Graphics Chips: Nvidia’s RIVA 128","IEEE Computer Society / Jon Peddie","2019-08-05","INDEPENDENT_TECH_HISTORY","https://www.computer.org/publications/tech-news/chasing-pixels/famous-graphics-chips-nvidias-riva128/","","VERIFIED","NV1到RIVA 128转向","用于交叉核对技术路线与1997发布"),
("S17","From Denny’s to Trillion-Dollar Company","NVIDIA Blog","2023-09-26","OFFICIAL_HISTORY","https://blogs.nvidia.com/blog/2023/09/26/nvidia-dennys-trillion/","","VERIFIED","Denny's首份工作与创业讨论地点","公司纪念文章，需与S01/S07/S13交叉使用"),
("S18","ImageNet Classification with Deep Convolutional Neural Networks","Krizhevsky / Sutskever / Hinton","2012","RESEARCH_PAPER","https://proceedings.neurips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c-Abstract.html","","VERIFIED","AlexNet作者与GPU实现","摘要不支持把成果归为NVIDIA或黄仁勋个人"),
("S19","NVIDIA Form 8-K — resignation","NVIDIA / SEC","2026-11-11（文件签署11-12）","REGULATORY_FILING","https://www.sec.gov/Archives/edgar/data/1045810/000104581026000082/nvda-20261111.htm","","VERIFIED","辞任、临时CEO、董事长","Item 5.02"),
("S20","NVIDIA Form 8-K — reinstatement","NVIDIA / SEC","2026-11-22（文件签署11-23）","REGULATORY_FILING","https://www.sec.gov/Archives/edgar/data/1045810/000104581026000090/nvda-20261122.htm","","VERIFIED","复职","Item 5.02"),
("S21","NVIDIA Board Reinstates Jensen Huang","NVIDIA / SEC Exhibit 99.1","2026-11-23","COMPANY_STATEMENT","https://www.sec.gov/Archives/edgar/data/1045810/000104581026000090/nov23pressrelease.htm","","VERIFIED","董事会一致投票、政府输入、调查继续","是董事会立场与决定，不等同独立司法结论"),
("S22","Statement from NVIDIA Board of Directors","NVIDIA","2026-11-08","COMPANY_STATEMENT","https://investor.nvidia.com/news/press-release-details/2026/Statement-from-NVIDIA-Board-of-Directors/default.aspx","","VERIFIED","独立调查启动","董事会当时称没有理由相信国家安全或公司机密已受损"),
("S23","NVIDIA Form 12b-25 / NT 10-Q","NVIDIA / SEC","2026-12-04","REGULATORY_FILING","https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm","","VERIFIED","延迟10-Q、内控重大缺陷、调查仍在进行","明确称重大缺陷未导致历史财报错报；不得改写为已发生错报"),
("S24","Strengthening U.S. Leadership in the Era of AI","U.S. Senate Commerce Committee","claimed 2026-12-02","OFFICIAL_HEARING","https://www.commerce.senate.gov/2026/12/strengthening-u-s-leadership-in-the-era-of-ai","","BLOCKED","待听证组核验","web_fetch失败；直接请求为404；不得引用任务书截图作为已核验事实"),
("S25","Engine of Empire","House Select Committee","claimed 2026-12-03","OFFICIAL_HEARING","https://selectcommitteeontheccp.house.gov/media/hearings/engine-empire-nvidia-global-operations-chinese-government-and-us-national","","BLOCKED","待听证组核验","web_fetch失败；直接请求为404"),
("S26","CRS IF13460","Congressional Research Service","unknown","POLICY_REPORT","https://www.congress.gov/crs-product/IF13460","","BLOCKED","备用政策来源","robots.txt禁止自动访问；未绕过"),
("S27","SVID_20261206_155312_1.mp4","user-provided local reference / public Git LFS","2026-12-06 local copy","REFERENCE_CLIP","https://raw.githubusercontent.com/LYL-Z/ai-studio-workstation/master/imports/%E5%A5%A5%E6%9C%AC%E6%B5%B7%E9%BB%98/SVID_20261206_155312_1.mp4","D:/Jensenhuang/奥本海默/SVID_20261206_155312_1.mp4","COPYRIGHT_RESTRICTED","仅内部镜头语言研究","517807236 bytes；SHA256 0A81D1C8…E97D；公开LFS HEAD=200；与任务书登记值不同"),
("S28","SVID_20261206_165531_1.mp4","user-provided local reference / public Git LFS","2026-12-06 local copy","REFERENCE_CLIP","https://raw.githubusercontent.com/LYL-Z/ai-studio-workstation/master/imports/%E5%A5%A5%E6%9C%AC%E6%B5%B7%E9%BB%98/SVID_20261206_165531_1.mp4","D:/Jensenhuang/奥本海默/SVID_20261206_165531_1.mp4","COPYRIGHT_RESTRICTED","仅内部镜头语言研究","340112875 bytes；SHA256 2071BD32…599；公开LFS HEAD=200；与任务书登记值不同"),
("S29","用户提供的九张导演方案截图","ChatGPT导演方案 / user-provided","2026-12-06 received","SECONDARY_CREATIVE_INPUT","","","UNVERIFIED","结构与检索线索","九张临时PNG附件；不得作为历史事实、听证内容或一手引语证据"),
]

# event_id,date,precision,topic,event,people,status,sources,locator,notes
rows = [
("T001","1963-02-17","day","出生","黄仁勋出生于台北。","Jensen Huang","VERIFIED","S01","PDF p.2","本人直接回答出生地与日期"),
("T002","1967/1968","approximate","童年","约五岁时因父亲炼油厂工作移居泰国，居住约四年。","Huang family","REPORTED","S01","PDF p.2","本人回忆；未取得泰国学校独立档案"),
("T003","1973","year","迁移","因泰国社会动荡，父母先送他与兄长赴美国。","Jensen Huang; older brother","VERIFIED","S01;S12","CHM p.2；NPR第6–8段","本人叙述与NPR报道互证"),
("T004","1973-1975","range","迁移","先在华盛顿州塔科马与叔叔同住，随后进入肯塔基州Oneida Baptist Institute，后与父母团聚并移居俄勒冈。","Huang family","REPORTED","S01","PDF p.2","起止年月为本人概括，非精确学籍记录"),
("T005","1973-1975","range","教育","就读Oneida期间参加劳动与学习；学校位于肯塔基州Clay County。","Jensen Huang; Bud Underwood","DISPUTED","S01;S11;S12","CHM p.2；NPR学校段；校方Huang Hall","CHM文字稿写Clark County，与NPR/校方冲突；正文采用Clay County并保留冲突"),
("T006","1970s-late","approximate","工作","第一份定期领薪工作在波特兰市中心Denny's，从洗碗工到busboy再到服务员。","Jensen Huang; older brother","VERIFIED","S01;S17;S13","CHM p.4；NVIDIA 2023；CBS 2024","具体起始年龄本阶段不锁定"),
("T007","1984","year","教育","获俄勒冈州立大学电机工程学士学位。","Jensen Huang","VERIFIED","S04;S09","NVIDIA bio；OSU 2013首段","校方与官方简历一致"),
("T008","1980-1984","range","教育","在OSU电气工程基础实验室与Lori相识并搭档。","Jensen Huang; Lori Mills Huang","VERIFIED","S01;S09","CHM p.3；OSU 2013","属本人及校方叙述；不虚构求婚场景"),
("T009","1984-1985","range","职业","NVIDIA当前董事简历写其任职AMD。","Jensen Huang","DISPUTED","S04;S14;S01","S04全文；2019 10-K高管简历；CHM pp.4–5","2019 10-K写1983–1985；CHM称毕业后首份工作且约一年后转LSI；起始年未决"),
("T010","1985-1993","range","职业","任职LSI Logic，曾任Coreware总监；通过Sun项目结识Chris Malachowsky与Curtis Priem。","Jensen Huang; Chris Malachowsky; Curtis Priem","VERIFIED","S04;S14;S01","S04/S14高管简历；CHM pp.5–6","Coreware职务见2019 10-K"),
("T011","1992","year","教育","获Stanford电机工程硕士学位。","Jensen Huang","VERIFIED","S04;S07","NVIDIA bio；Stanford 2024文字稿第8段","Stanford自称MS'92"),
("T012","1993-04-05","day","创业","与Chris Malachowsky、Curtis Priem共同创立NVIDIA；公司法律注册于1993年4月。","Jensen Huang; Chris Malachowsky; Curtis Priem","VERIFIED","S06;S07;S14","NVIDIA timeline；Stanford；2019 10-K","Denny's是构想讨论地，不把餐厅场景等同法律注册行为"),
("T013","1993","year","创业","初始方向是以专用流水线和可持续软件架构加速计算密集型图形工作负载。","three founders; David Rosenthal","VERIFIED","S01;S15","CHM pp.6–8；IEEE NV1","David Rosenthal参与统一驱动/虚拟化架构，不能抹除"),
("T014","1994","year","创业","与SGS-Thomson建立首个战略合作，Diamond Multimedia采用其芯片。","NVIDIA; SGS-Thomson; Diamond","VERIFIED","S06;S15","NVIDIA timeline；IEEE NV1","公司年表与技术史互证"),
("T015","1995","year","产品","首个产品NV1推出，采用二次曲面/前向纹理等路线并整合多媒体功能。","NVIDIA; Curtis Priem; David Rosenthal; Chris Malachowsky","VERIFIED","S06;S15;S01","timeline；IEEE NV1；CHM pp.9–10","不是简单概括为‘芯片质量差’，而是架构与开发者/市场标准错位"),
("T016","1995-1996","range","危机","DirectX/三角形路线成为主流，NV1路线难以获得开发者支持；下一代Sega项目亦被重新评估。","NVIDIA; Sega CEO（CHM转写Irmajiri）","VERIFIED","S01;S15;S16","CHM pp.9–11；IEEE NV1/RIVA","人名按CHM转写Irmajiri，正式拼写需后续档案确认"),
("T017","1995-1997","range","危机","黄仁勋向Sega说明技术路线错误并请求解约及资金支持；随后团队转向三角形、逆纹理与Z-buffer。","Jensen Huang; Sega; NVIDIA team","VERIFIED","S01","CHM pp.10–11","金额、精确日期与合同原文未取得，不写$5M/$7M为定论"),
("T018","1997","year","产品","RIVA 128/NV3发布，转向DirectX兼容的多边形路线。","NVIDIA","VERIFIED","S06;S16","NVIDIA timeline；IEEE RIVA 128","公司称前四个月出货超100万，标为公司口径"),
("T019","1999-01-22","day","公司","NVIDIA开始公开交易。","NVIDIA","VERIFIED","S14","2019 10-K","公司年表另称IPO价格$12，本阶段不复核股价"),
("T020","1999","year","产品","GeForce 256发布并被NVIDIA定义为首个‘GPU’产品。","NVIDIA","VERIFIED","S06","NVIDIA timeline 1999","采用‘公司命名/定义’而非无条件的‘世界首个图形芯片’"),
("T021","2006","year","技术","CUDA推出，GPU并行能力扩展到通用计算。","NVIDIA; developers; researchers","VERIFIED","S06;S07;S14","timeline；Stanford；2019 10-K","CUDA贡献者众多，不归为单人发明"),
("T022","2012","year","研究","AlexNet论文发表，作者为Krizhevsky、Sutskever、Hinton，摘要明确高效GPU卷积实现。","Alex Krizhevsky; Ilya Sutskever; Geoffrey Hinton","VERIFIED","S18","NeurIPS 2012 abstract","不得把论文成果写成黄仁勋或NVIDIA单独完成"),
("T023","2016","year","技术","首台DGX-1交付OpenAI；黄仁勋后来将其与后续AI进展联系起来。","Jensen Huang; Elon Musk; OpenAI team","VERIFIED","S07;S13","Stanford文字稿DGX-1段；CBS 60 Minutes","‘from it came ChatGPT’是回溯性表述，不能简化为单机直接生成ChatGPT"),
("T024","2019","year","公共记录","Oneida Baptist Institute的Huang Hall于2019年开放。","Jensen Huang; Lori Mills Huang; Oneida","VERIFIED","S11","校方Huang Hall","具体开放日月未在页面中给出"),
("T025","2022-10-18","day","公共记录","Huang夫妇向OSU捐赠5000万美元支持跨学科研究中心。","Jensen Huang; Lori Mills Huang; OSU","VERIFIED","S10","OSU 2022新闻稿","研究中心后续更名由P5复核"),
("T026","2026-11-08","day","治理","NVIDIA董事会宣布启动独立调查。","NVIDIA Board; Jensen Huang","VERIFIED","S22","董事会声明","‘外国情报行动目标’是董事会所述报道背景，不是已判决事实"),
("T027","2026-11-11","day","治理","董事会接受黄仁勋辞去总裁、CEO及董事职务，立即生效；Colette Kress任临时CEO，Harvey Jones任董事长。","Jensen Huang; Colette Kress; Harvey Jones","VERIFIED","S19","8-K Item 5.02","事件发生日与文件签署日分开"),
("T028","2026-11-22","day","治理","董事会恢复黄仁勋总裁、CEO及董事职务，立即生效。","Jensen Huang; Colette Kress; Harvey Jones","VERIFIED","S20;S21","8-K Item 5.02；11-23新闻稿","新闻稿称一致投票并收到美国政府高层意见；独立调查仍继续"),
("T029","2026-12-02","claimed_day","听证","任务书所列Senate Commerce听证。","Jensen Huang; Senate panel","BLOCKED","S24","官方URL当前404","日期、主持人、问答均不得据截图写成事实"),
("T030","2026-12-03","claimed_day","听证","任务书所列House Select Committee听证。","Jensen Huang; House panel","BLOCKED","S25","官方URL当前404","日期、主持人、问答均不得据截图写成事实"),
("T031","2026-12-04","day","治理","NVIDIA提交NT 10-Q，称调查及内控重大缺陷导致无法按期提交季报。","NVIDIA; Audit Committee; PwC","VERIFIED","S23","Form 12b-25 Part III","公司称缺陷未造成历史财报错报；调查未终结"),
]

claims = [
("C001","出生","出生于1963-02-17台北。","VERIFIED","S01","PDF p.2","","直接访谈"),
("C002","泰国童年","约五岁移居泰国、约四年后离泰。","REPORTED","S01","PDF p.2","","本人回忆，缺独立学校记录"),
("C003","1973赴美","1973年因泰国动荡与兄长先赴美。","VERIFIED","S01;S12","CHM p.2；NPR","","两来源一致"),
("C004","Oneida县名","Oneida位于Clay County。","DISPUTED","S11;S12","NPR学校段；校方页面","S01","CHM p.2写Clark County；不静默抹掉"),
("C005","Denny's","首份定期领薪工作为Denny's洗碗工，后做busboy与服务员。","VERIFIED","S01;S17;S13","CHM p.4；NVIDIA 2023；CBS","","不写未经核验的具体年龄"),
("C006","OSU","1984年获OSU BSEE。","VERIFIED","S04;S09","官方bio；OSU 2013","",""),
("C007","Lori","在OSU实验室与Lori相识。","VERIFIED","S01;S09","CHM p.3；OSU 2013","","不是戏剧化搭讪情节的证据"),
("C008","Stanford","1992年获Stanford MSEE。","VERIFIED","S04;S07","Stanford文字稿；官方bio","",""),
("C009","AMD起始年","AMD任职起始年存在1983与1984两种官方记录。","DISPUTED","S04;S14","S04写1984–1985；S14写1983–1985","S01","CHM称毕业后首份工作且约一年后去LSI；正文不强行定年"),
("C010","LSI","1985–1993任职LSI Logic，曾任Coreware总监。","VERIFIED","S04;S14","官方bio；2019 10-K","",""),
("C011","共同创始","NVIDIA由Huang、Malachowsky、Priem共同创立。","VERIFIED","S06;S07;S12","timeline；Stanford；NPR","","CBS曾漏掉Priem并已公开更正"),
("C012","创立日期","1993-04-05为公司创立纪念日，法律注册为1993年4月。","VERIFIED","S06;S07;S14","timeline；Stanford；10-K","","Denny's讨论与法律注册分开"),
("C013","创业问题","团队要解决的是高计算强度图形/加速问题及软硬件跨代兼容。","VERIFIED","S01;S15","CHM pp.6–8；IEEE NV1","","Chris/Curtis/David Rosenthal均有贡献"),
("C014","NV1","NV1采用二次曲面、前向纹理等路线，整合图形/音频/游戏接口。","VERIFIED","S01;S15","CHM pp.9–10；IEEE NV1","",""),
("C015","失败原因","NV1失败核心包括开发者采用困难及与DirectX三角形生态错位。","VERIFIED","S01;S15;S16","CHM pp.9–10；IEEE","",'不简化成‘微软一改标准产品就坏’'),
("C016","Sega","黄仁勋主动向Sega承认路线错误，请求解约并请求资金。","VERIFIED","S01","CHM pp.10–11","","金额与合同原文未核验"),
("C017","自救","团队转向三角形/逆纹理/Z-buffer，并以仿真协同设计缩短开发。","VERIFIED","S01","CHM pp.10–11","","Ikos仿真器为本人回忆"),
("C018","RIVA","1997年RIVA 128成为转向后的关键产品。","VERIFIED","S06;S16","timeline；IEEE","",""),
("C019","RIVA销量","前四个月超100万颗是公司年表口径。","REPORTED","S06","NVIDIA timeline 1997","","未取得独立出货审计"),
("C020","GPU术语","GeForce 256由NVIDIA定义为首款GPU。","VERIFIED","S06","timeline 1999","","避免抹去此前3D图形芯片历史"),
("C021","CUDA","CUDA于2006推出，是团队与生态成果。","VERIFIED","S06;S07;S14","timeline；Stanford；10-K","",""),
("C022","AlexNet","AlexNet作者为Krizhevsky、Sutskever、Hinton，使用高效GPU实现。","VERIFIED","S18","NeurIPS abstract","","贡献归属必须完整"),
("C023","DGX-1","2016首台DGX-1交付OpenAI。","VERIFIED","S07;S13","Stanford；CBS","","‘促成ChatGPT’只作回溯性因果观点"),
("C024","管理","其自述管理方式为同时工作于未来与当下、保持hands-on但退出日常运营会议。","VERIFIED","S01","CHM p.15","","这是自述管理理念，不等于独立管理绩效评估"),
("C025","董事调查","2026-11-08董事会启动独立调查。","VERIFIED","S22","董事会声明","","不是法院定罪"),
("C026","辞任","2026-11-11董事会接受辞任并立即生效。","VERIFIED","S19","8-K Item 5.02","",""),
("C027","复职","2026-11-22董事会恢复其职务；11-23新闻稿称一致投票。","VERIFIED","S20;S21","8-K；Exhibit 99.1","","政府输入为国家安全董事会判断，不扩张为司法豁免"),
("C028","调查状态","截至2026-12-04文件，独立调查与出口管制复核仍在进行。","VERIFIED","S23","NT 10-Q Part III","","无证据则不得写已结案"),
("C029","财报","公司称内控重大缺陷未导致历史财报错报。","VERIFIED","S23","NT 10-Q Part III","","同时称此前ICFR结论不再可依赖，需并列呈现"),
("C030","参议院听证","2026-12-02听证日期与内容。","BLOCKED","S24","官方URL 404","S29","截图不是证据；待听证组取得正式逐字稿"),
("C031","众议院听证","2026-12-03听证日期与内容。","BLOCKED","S25","官方URL 404","S29","截图不是证据；待听证组取得正式逐字稿"),
("C032","参考片哈希","本地/公开LFS参考片与任务书登记的尺寸和SHA256不一致。","DISPUTED","S27;S28","公开LFS pointer；本地SHA256","S00","以实测值建立新记录，不覆盖任务书原文"),
("C033","参考片公开性","两段LFS媒体通过公开media端点HEAD返回200及对应字节数。","VERIFIED","S27;S28","HEAD only，无正文下载","","立即限制公开访问；未删除任何文件"),
("C034","导演截图","九张截图中的事实性表述仅作检索线索。","UNVERIFIED","S29","用户附件","S01;S07;S19;S20;S21;S22;S23","创意结构可用；事实必须回到一手来源"),
]

def write_csv(name: str, fieldnames: list[str], data: list[tuple]):
    with (ROOT / name).open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for values in data:
            w.writerow(dict(zip(fieldnames, values)))

write_csv("source_index.csv", ["source_id","title","creator","published_or_recorded","source_type","url","local_path","access_status","evidence_use","notes"], sources)
write_csv("life_timeline.csv", ["event_id","date","date_precision","topic","event","people","status","source_ids","locator","notes"], rows)
with (ROOT / "claim_ledger.csv").open("w", encoding="utf-8-sig", newline="") as f:
    fields = ["claim_id","topic","claim","status","supporting_source_ids","primary_locator","contrary_source_ids","note","created_utc","modified_utc","owner"]
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader()
    for values in claims:
        d = dict(zip(fields[:8], values))
        d.update(created_utc=NOW, modified_utc=NOW, owner=OWNER)
        w.writerow(d)
print(f"WROTE sources={len(sources)} timeline={len(rows)} claims={len(claims)} at {NOW}")
