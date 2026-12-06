from __future__ import annotations
import csv, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHM = "https://www.computerhistory.org/collections/catalog/102809034"
GSB = "https://www.gsb.stanford.edu/insights/jensen-huang-how-use-first-principles-thinking-drive-decisions"
CBS = "https://www.cbsnews.com/news/meet-nvida-ceo-jensen-huang-company-powering-ai-today-60-minutes-transcript/"
OSU = "https://engineering.oregonstate.edu/all-stories/doing-important-hard-work-you-love"
NPR = "https://www.npr.org/sections/alltechconsidered/2012/02/20/147162496/tech-pioneer-channels-hard-lessons-into-silicon-valley-success"
SEC26 = "https://www.sec.gov/Archives/edgar/data/1045810/000104581026000090/nov23pressrelease.htm"
SEC12 = "https://www.sec.gov/Archives/edgar/data/1045810/000104581026000082/nvidiaannouncesceotransiti.htm"
rows = []
def add(said, period, speaker, typ, theme, original, zh, context, sid, url, locator, method, echo, note=""):
    rows.append(dict(quote_id=f"Q{len(rows)+1:03d}", said_date=said, subject_period=period, speaker=speaker,
        expression_type=typ, theme=theme, original_excerpt=original, translation_zh=zh, context=context,
        source_id=sid, source_url=url, locator=locator, verification_status="VERIFIED",
        verification_method=method, echo_group=echo, usage_note=note))
def chm(period, theme, original, zh, context, page, echo, note=""):
    add("2024-08-09", period, "Jensen Huang", "SPOKEN_INTERVIEW", theme, original, zh, context,
        "S01", CHM, f"PDF p.{page}", "local PDF text segment match", echo, note)

chm("childhood / Kyoto memory", "工作", "I have plenty of time.", "我有的是时间。", "京都园丁故事引出的优先级与专注观。", 4, "work-time")
chm("work method", "工作", "I don't wear a watch because whatever I'm doing is the most important thing at the time.", "我不戴手表，因为当下正在做的事就是最重要的事。", "与上一句连用，不是孤立的生活态度标签。", 4, "work-time")
chm("Oregon State, early 1980s", "共同关系", "You want to see my homework?", "你想看看我的作业吗？", "回忆在OSU实验室邀请Lori一起学习；不可扩写私人场景。", 3, "relationship", "本人回忆中的搭讪句式，不是现场录音。")
chm("first paid job", "工作", "my first regularly paying job was Denny's", "我第一份定期领薪的工作是在Denny's", "首份工作，从洗碗到服务。", 4, "work-service")
chm("first paid job", "工作", "I always did the very best I could and left everything on the field", "我总是尽力做到最好，把全部力气都留在工作里", "谈洗碗、清洁、摆台与服务时自述工作标准。", 4, "work-service")
chm("AMD, 1983/1984–1985", "职业", "My first job after graduation was AMD, and I loved that job.", "我毕业后的第一份工作是在AMD，我非常喜欢那份工作。", "与AMD起始年冲突并读；不能据此单独解决年份。", 4, "career", "AMD起始年仍为DISPUTED。")
chm("LSI recruitment, mid-1980s", "职业", "LSI Logic never gave up on me", "LSI Logic一直没有放弃争取我。", "从AMD转向LSI的背景。", 5, "career")
chm("LSI / EDA", "技术", "it isn't just about understanding of circuitry, it isn't just about understanding a process, but it's really about the understanding of these tools", "这不只是理解电路，也不只是理解工艺，真正重要的是理解这些工具", "EDA工具让他看到大型VLSI设计的新可能。", 5, "tools-abstraction")
chm("LSI / later NVIDIA", "技术", "That co-design process, if you will, full-stack design process, really influenced how I think about NVIDIA computing today.", "那种协同设计过程，或者说全栈设计过程，深刻影响了我今天对NVIDIA计算的理解。", "把LSI经验与后来的软硬件全栈联系起来；属回溯性解释。", 5, "tools-abstraction", "回溯性关联，不等于LSI直接导致CUDA。")
chm("NV1 era", "失败", "developers is everything", "开发者就是一切", "解释为何局部成本优势无法替代平台可采用性。", 9, "failure-developers")
chm("NV1 / NV2", "失败", "We got it exactly wrong.", "我们完全搞错了。", "承认三角形、逆纹理、Z-buffer路线的判断错误。", 10, "failure-developers")
chm("Sega crisis", "风险", "Let's get on the right path.", "先让我们走上正确的路。", "先解决技术方向，再处理合同和资金后果。", 10, "decision-risk")
chm("Sega crisis", "风险", "Make the right decision first, the consequence you will think about second.", "先做正确的决定，后果放到第二步再考虑。", "不能脱离NV1/Sega语境当成无条件冒险口号。", 10, "decision-risk")
chm("Sega crisis", "责任", "as a CEO, you have to ask for help", "作为CEO，你必须能够开口求助", "向Sega坦诚错误并请求解约与资金支持。", 11, "responsibility-help")
chm("Sega crisis", "共同创业", "Without the generosity of Sega, NVIDIA wouldn't be here today.", "没有Sega的慷慨，NVIDIA今天不会存在。", "对外部伙伴作用的明确承认；金额仍未核。", 11, "relationship", "不得据此虚构付款金额或合同原文。")
chm("pivot / engineering", "技术", "This is how much time we have, and how do we build such a thing?", "这就是我们剩下的时间，那么怎样在这样的时间里把它做出来？", "从按芯片估工期转为按约束重组工程方法。", 11, "engineering-feedback")
chm("accelerated computing", "技术", "unless you go and create the market, there's nothing to accelerate", "除非你亲自去创造市场，否则就没有值得加速的东西", "加速计算的应用与生态必须同时培育。", 8, "market-uncertainty")
chm("accelerated computing", "风险", "How do we solve this simultaneous creation of the technology and the creation of a market?", "我们怎样同时完成技术的创造和市场的创造？", "平台与应用的鸡与蛋问题。", 8, "market-uncertainty")
chm("AI safety, 2024", "责任", "the capabilities of it are a two-edged sword", "这种能力是一把双刃剑", "谈AI能力扩张时同时谈风险。", 14, "ai-responsibility")
chm("AI safety, 2024", "责任", "we have to invest in and innovate in the safety of AI", "我们必须在AI安全上投入并创新", "与能力投资并列，不作安全已解决的承诺。", 14, "ai-responsibility")
chm("management", "责任", "The CEO is singularly responsible for the strategy of the company.", "CEO对公司的战略负有最终责任。", "他同时说战略并非只由CEO一人提出。", 15, "leadership-strategy")
chm("management", "工作", "My management style is to simultaneously work in the future and work in the present, and I'm very hands-on.", "我的管理方式是同时面向未来和当下工作，而且我非常亲力亲为。", "须与退出日常运营会议的自述一起理解。", 15, "leadership-strategy")
chm("entrepreneurship", "风险", "How hard can this be?", "这能有多难？", "创业初期面对未知的问题；下一句承认实际极难。", 16, "founder-uncertainty")
chm("entrepreneurship", "风险", "You have to have superhuman mindset, even though you don't have superhuman capabilities.", "你必须拥有超人的心态，即使你并没有超人的能力。", "谈创业者的无知、无畏与信念，不是能力崇拜。", 16, "founder-uncertainty")

add("2024-03-08", "career / motivation", "Jensen Huang", "SPOKEN_INTERVIEW", "工作", "My passion is that I love solving problems that are barely possible.", "我热爱的是解决那些几乎不可能解决的问题。", "Stanford开场谈长期热情。", "S07", GSB, "Transcript, opening answer", "official full transcript read in P1", "work-uncertainty")
add("2024-03-08", "1993 founding", "Jensen Huang", "SPOKEN_INTERVIEW", "技术", "I wanted to solve problems that normal computers couldn't solve.", "我想解决普通计算机解决不了的问题。", "解释创业动机，不等于当时已预见生成式AI。", "S07", GSB, "Transcript, founding answer", "official full transcript read in P1", "founding-uncertainty")
add("2024-03-08", "decision method", "Jensen Huang", "SPOKEN_INTERVIEW", "技术", "My superpower is that I think in first principles.", "我的优势在于用第一性原理思考。", "与OSU/CBS的superpower表述形成不同年代互文。", "S07", GSB, "Transcript, first-principles section", "official full transcript read in P1", "first-principles")
add("2024-03-08", "company culture", "Jensen Huang", "SPOKEN_INTERVIEW", "技术", "we don't want to do anything that somebody else has done before", "我们不想做别人已经做过的事情", "与创新风险并读，不能理解为所有模仿都无价值。", "S07", GSB, "Transcript, first-principles section", "official full transcript read in P1", "first-principles")
add("2024-03-08", "career", "Jensen Huang", "SPOKEN_INTERVIEW", "身份", "I just want to do my life's work here.", "我只想在这里完成我一生的事业。", "谈为何仍在NVIDIA工作。", "S07", GSB, "Transcript, advice for students", "official full transcript read in P1", "identity-work")
add("2024-03-08", "career", "Jensen Huang", "SPOKEN_INTERVIEW", "工作", "I love my work. I still love my work.", "我热爱我的工作。我至今仍然热爱它。", "与创业痛苦自述并读，避免成功学化。", "S07", GSB, "Transcript, advice for students", "official full transcript read in P1", "identity-work")
add("2024-03-08", "advice to students", "Jensen Huang", "SPOKEN_INTERVIEW", "失败", "Greatness is not intelligence. Greatness comes from character. And character comes from suffering.", "伟大不在于聪明。伟大来自品格，而品格来自磨难。", "是其人生建议，不是可普遍验证的心理定律。", "S07", GSB, "Transcript, advice for students", "official full transcript read in P1", "failure-character", "作为价值观原话，不作为他人命运解释。")
add("2024-03-08", "advice to students", "Jensen Huang", "SPOKEN_INTERVIEW", "失败", "I wish upon all of you, ample doses of pain and suffering.", "我祝愿你们都能经历足够多的痛苦与磨难。", "结束寄语；应与品格句一起引用，避免断章。", "S07", GSB, "Transcript, closing advice", "official full transcript read in P1", "failure-character")
add("2024-03-08", "CUDA, 2006 onward", "Jensen Huang", "SPOKEN_INTERVIEW", "风险", "It wasn't a good idea... I think it cost us something like $6 billion... we were relentless.", "那并不是个好主意……我想它让我们付出了大约60亿美元……但我们坚持不懈。", "回顾CUDA投资的财务与资本市场风险。", "S07", GSB, "Transcript, CUDA investment answer", "official full transcript read in P1", "cuda-risk", "60亿美元为本人回顾性估计，未独立审计。")
add("2024-03-08", "DGX-1, 2016 / ChatGPT later", "Jensen Huang", "SPOKEN_INTERVIEW", "技术", "from it came ChatGPT, kickstarting the AI revolution", "从它孕育出了ChatGPT，开启了AI革命", "回顾首台DGX-1交付OpenAI后的影响。", "S07", GSB, "Transcript, DGX-1 answer", "official full transcript read in P1", "dgx-causality", "回溯性因果表述，不得写成单机直接生成ChatGPT。")

add("2024-04-28", "career / failure", "Jensen Huang", "SPOKEN_INTERVIEW", "失败", "My ability to handle setbacks and deal with failures, I think, is my superpower.", "我认为，自己应对挫折和失败的能力，就是我的优势。", "60 Minutes谈职业生涯与挫折。", "S13", CBS, "60 Minutes transcript, setbacks answer", "corrected transcript read in P1", "failure-character")
add("2013-10-29", "career / motivation", "Jensen Huang", "SPOKEN_INTERVIEW", "工作", "My passion is doing the things that have never been done before.", "我热爱的是做那些从未有人做过的事情。", "OSU采访回答驱动力。", "S09", OSU, "Q&A: What drives you?", "university interview read in P1", "first-principles")
add("2012-02-20", "Oneida, 1970s", "Jensen Huang", "SPOKEN_INTERVIEW", "身份", "The ending of the story is I loved the time I was there.", "这段经历最后的答案是，我喜欢在那里的时光。", "谈Oneida劳动、学习与同伴；不可简化成苦难决定论。", "S12", NPR, "Oneida section", "NPR transcript read in P1", "identity-childhood")
add("2012-02-20", "immigrant experience", "Chris Malachowsky", "SPOKEN_INTERVIEW", "共同创业", "It may have helped define him, but he wasn't defined by it.", "那段经历或许帮助塑造了他，但并没有把他限定成某种人。", "共同创始人评价移民经历与坚韧。", "S12", NPR, "Malachowsky quotation", "NPR transcript read in P1", "identity-childhood", "这是他者评价，不是Jensen自述。")

add("2026-11-23", "reinstatement", "Jensen Huang", "WRITTEN_STATEMENT", "责任", "I am honored to return to NVIDIA and lead one of the most consequential technology companies in the world", "我很荣幸回到NVIDIA，并领导这家全球最具影响力的科技公司之一", "董事会复职新闻稿中的书面声明。", "S21", SEC26, "Exhibit 99.1, Jensen Huang statement, paragraph 1", "SEC exhibit read", "public-scrutiny")
add("2026-11-23", "reinstatement", "Jensen Huang", "WRITTEN_STATEMENT", "责任", "I take this responsibility with the greatest humility and renewed commitment.", "我以最大的谦逊和重新作出的承诺承担这份责任。", "与早期CEO战略责任原话形成互文。", "S21", SEC26, "Exhibit 99.1, Jensen Huang statement, paragraph 1", "SEC exhibit read", "public-scrutiny")
add("2026-11-23", "reinstatement", "Jensen Huang", "WRITTEN_STATEMENT", "身份", "Above all, I am grateful for the love and support of my family.", "最重要的是，我感谢家人给予我的爱和支持。", "公开声明中的家庭致谢；不据此扩写私人细节。", "S21", SEC26, "Exhibit 99.1, Jensen Huang statement, paragraph 2", "SEC exhibit read", "public-scrutiny", "只作公开文本引用，不进入私人生活推演。")
add("2026-11-23", "reinstatement", "Jensen Huang", "WRITTEN_STATEMENT", "工作", "I can't wait to get back to work.", "我迫不及待想回去工作。", "复职声明结尾，可与历年工作观并读。", "S21", SEC26, "Exhibit 99.1, Jensen Huang statement, paragraph 2", "SEC exhibit read", "identity-work")
add("2026-11-12", "CEO transition", "Colette Kress", "WRITTEN_STATEMENT", "共同创业", "NVIDIA's strength has always come from its people", "NVIDIA的力量一直来自它的人", "临时CEO谈接任与公司连续性。", "RC2-S02", SEC12, "CEO transition release, Colette Kress quotation", "SEC exhibit read", "leadership-transition", "不是Jensen原话。")
add("2026-11-23", "reinstatement", "Harvey C. Jones", "WRITTEN_STATEMENT", "责任", "The Board believes Jensen is the right person to lead NVIDIA", "董事会认为Jensen是领导NVIDIA的合适人选", "董事长解释复职决定。", "S21", SEC26, "Exhibit 99.1, Harvey C. Jones quotation", "SEC exhibit read", "public-scrutiny", "董事会立场，不是独立司法结论。")

assert 30 <= len(rows) <= 50, len(rows)
assert len({r['quote_id'] for r in rows}) == len(rows)
fields = ["quote_id","said_date","subject_period","speaker","expression_type","theme","original_excerpt","translation_zh","context","source_id","source_url","locator","verification_status","verification_method","echo_group","usage_note"]
with (ROOT / "quotes.csv").open("w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader(); w.writerows(rows)

# Verify every CHM excerpt against the saved official transcript, allowing explicit ellipsis gaps.
text = (ROOT / "sources" / "chm-oral-history" / "102809034-transcript.txt").read_text(encoding="utf-8")
def norm(s):
    s = s.replace("’", "'").replace("“", '"').replace("”", '"')
    s = re.sub(r"-\s+", "-", s)  # PDF line-wrap hyphenation such as hands-\non
    return re.sub(r"\s+", " ", s).strip().lower()
ntext = norm(text)
miss = []
for r in rows:
    if r["source_id"] != "S01":
        continue
    for part in re.split(r"\.\.\.|…", r["original_excerpt"]):
        if part.strip() and norm(part) not in ntext:
            miss.append((r["quote_id"], part))
if miss:
    raise SystemExit(f"CHM excerpt mismatch: {miss}")
print(f"QUOTES OK count={len(rows)} CHM_text_matched={sum(r['source_id']=='S01' for r in rows)}")
