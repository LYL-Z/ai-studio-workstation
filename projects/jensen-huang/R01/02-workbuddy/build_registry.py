#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build R01/02 registries from verified research artifacts.
All outputs stay inside D:/AI-Studio/projects/jensen-huang/R01/02-workbuddy/.
"""
import csv, json, os, hashlib, datetime, re
from urllib.parse import quote as urllib_quote

BASE = 'D:/AI-Studio/projects/jensen-huang/R01/02-workbuddy'
ACCESSED = '2026-12-06T10:00Z'
ACCESSED_LATE = '2026-12-06T10:10Z'

def sha256(path):
    if not path or not os.path.exists(path):
        return ''
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()

def write_csv(name, rows, fields):
    path = os.path.join(BASE, name)
    with open(path, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction='ignore')
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, '') for k in fields})
    return path

# ---------------------------------------------------------------------------
# SOURCES
# ---------------------------------------------------------------------------
S_FIELDS = ['source_id','title','publisher','event_date','published_at','accessed_at','url','source_type','locator','rights_status','notes']

sources = [
 dict(source_id='S001', title='Statement from NVIDIA Board of Directors', publisher='NVIDIA Investor Relations', event_date='2026-11-08', published_at='2026-11-08', url='https://investor.nvidia.com/news/press-release-details/2026/Statement-from-NVIDIA-Board-of-Directors/default.aspx', source_type='OFFICIAL_STATEMENT', locator='Full text; independent committee + outside counsel; no reason to believe national security or secrets compromised', rights_status='VERIFIED', notes='实际打开并逐句读取。初始声明不等于最终调查结论。'),
 dict(source_id='S002', title='NVIDIA Form 8-K (event 2026-11-11)', publisher='U.S. SEC', event_date='2026-11-11', published_at='2026-11-12', url='https://www.sec.gov/Archives/edgar/data/1045810/000104581026000082/nvda-20261111.htm', source_type='SEC_FILING', locator='Item 5.02; resignation accepted 11 Nov; Colette Kress interim CEO; Harvey Jones Chair', rights_status='VERIFIED', notes='实际打开。SEC 文件通常不适用版权保护，但引用仍需注明出处。'),
 dict(source_id='S003', title='EX-99.1 CEO Transition press release (2026-11-12)', publisher='NVIDIA / SEC', event_date='2026-11-12', published_at='2026-11-12', url='https://www.sec.gov/Archives/edgar/data/1045810/000104581026000082/nvidiaannouncesceotransiti.htm', source_type='SEC_EXHIBIT', locator='Exhibit index in S002; full exhibit not separately opened in this run', rights_status='UNVERIFIED', notes='存在性由 S002 佐证，未逐字复核。'),
 dict(source_id='S004', title='Jensen Huang personal statement on X', publisher='@JensenHuang', event_date='2026-11-17', published_at='2026-11-17', url='https://x.com/JensenHuang', source_type='SOCIAL_POST', locator='Original status URL not captured; full translation via S005; embed quoted in S006', rights_status='REPORTED', notes='不得把媒体托管件误称 SEC 文件。原推文直链未取得。'),
 dict(source_id='S005', title='黃仁勳辭職後首發聲 感謝各界支持 承諾配合董事會調查', publisher='中央社 CNA', event_date='2026-11-17', published_at='2026-11-18T04:18+08:00', url='https://www.cna.com.tw/news/aopl/202611180007.aspx', source_type='NEWS_FULL_TEXT', locator='聲明全文「過去一週…將用餘生證明自己值得你們的愛」', rights_status='VERIFIED', notes='实际打开全文。页面明示：本网站文字、图片及影音非经授权不得转载、公开播送或公开传输及利用。翻译件，非原件。'),
 dict(source_id='S006', title='黃仁勳首發聲（含 X 貼文嵌入）', publisher='Yahoo 新聞（東森新聞提供）', event_date='2026-11-17', published_at='2026-11-17', url='https://tw.news.yahoo.com/%E9%BB%83%E4%BB%81%E5%8B%B3%E9%A6%96%E7%99%BC%E8%81%B2-%E5%9D%A6%E6%89%BF%E7%8A%AF%E4%B8%8B%E5%9A%B4%E9%87%8D%E9%8C%AF%E8%AA%A4-%E9%AC%86%E5%8F%A3%E8%8B%A5%E8%91%A3%E4%BA%8B%E6%9C%83%E5%90%8C%E6%84%8F-%E9%A1%98%E9%87%8D%E8%BF%94%E8%BC%9D%E9%81%94-212503174.html', source_type='NEWS_EMBED', locator='Embedded post by @JensenHuang, November 17, 2026', rights_status='REPORTED', notes='搜索结果片段可见嵌入，未打开全文。'),
 dict(source_id='S007', title='NVIDIA Form 8-K (event 2026-11-22)', publisher='U.S. SEC', event_date='2026-11-22', published_at='2026-11-23', url='https://www.sec.gov/Archives/edgar/data/1045810/000104581026000090/nvda-20261122.htm', source_type='SEC_FILING', locator='Item 5.02; reinstated President, CEO and Board member effective immediately', rights_status='VERIFIED', notes='实际打开。复职不等于免责或无罪裁定。'),
 dict(source_id='S008', title='EX-99.1 NVIDIA Board Reinstates Jensen Huang', publisher='NVIDIA / SEC', event_date='2026-11-23', published_at='2026-11-23', url='https://www.sec.gov/Archives/edgar/data/1045810/000104581026000090/nov23pressrelease.htm', source_type='SEC_EXHIBIT', locator='Unanimous vote; Board received input from senior U.S. government; investigation proceeds to conclusion', rights_status='VERIFIED', notes='实际打开。含 National Security and Export Control Committee、Chief Compliance Officer 与调查继续表述。'),
 dict(source_id='S009', title='MEDIA ADVISORY: Jensen Huang To Appear Before House Foreign Affairs and Select Committee on CCP', publisher='U.S. House Foreign Affairs Committee', event_date='2026-12-01', published_at='2026-11-30', url='https://foreignaffairs.house.gov/news/press-releases/media-advisory-jensen-huang-to-appear-before-house-foreign-affairs-and-select-committee-on-ccp', source_type='OFFICIAL_ADVISORY', locator='Closed-door transcribed interview, 9:00 am ET, Rayburn 2172; pool camera in hallway only', rights_status='VERIFIED', notes='实际打开。闭门室内无公开视频；不得伪造室内录像或对白。'),
 dict(source_id='S010', title='Chairmen Mast and Moolenaar Release Complete Transcript', publisher='U.S. House Foreign Affairs Committee', event_date='2026-12-04', published_at='2026-12-04', url='https://foreignaffairs.house.gov/news/press-releases/chairmen-mast-and-moolenaar-release-complete-transcript-of-jensen-huang-transcribed-interview', source_type='OFFICIAL_RELEASE', locator='13 highlighted excerpts; transcript hosted on Scribd', rights_status='VERIFIED', notes='主席指控属于 REPORTED 性质，不等于已证实事实；完整记录见 S011。'),
 dict(source_id='S011', title='Jensen Huang Full Transcribed Interview (Redacted)', publisher='U.S. House committees / Scribd', event_date='2026-12-01', published_at='2026-12-04', url='https://www.scribd.com/document/1104073157/Jensen-Huang-Full-Transcribed-Interview-Redacted', source_type='TRANSCRIPT_HOST', locator='Complete transcript, 250+ pp. per AP', rights_status='BLOCKED', notes='本轮未打开 Scribd；本地 Commons 另有公有领域 PDF 副本 S031。'),
 dict(source_id='S012', title='Protecting America’s AI Advantage: Oversight of U.S. Export Controls', publisher='U.S. Senate Banking Committee', event_date='2026-12-03', published_at='2026-12-03', url='https://www.banking.senate.gov/hearings/protecting-americas-ai-advantage-oversight-of-us-export-controls', source_type='OFFICIAL_HEARING_PAGE', locator='Thursday, December 3, 2026, 10:00 AM, Hart 216; witness Jensen Huang; Download Testimony link', rights_status='VERIFIED', notes='WebFetch 返回 403；以 curl 实际打开 HTML 核验。'),
 dict(source_id='S013', title='Statement of Jensen Huang, US Senate Banking Committee, December 3, 2026', publisher='U.S. Senate Banking Committee', event_date='2026-12-03', published_at='2026-12-03', url='https://www.banking.senate.gov/download/huang-testimony-12-3-26&download=1', source_type='WRITTEN_TESTIMONY_PDF', locator='PDF 56,728 bytes; bio: sent to U.S. at nine, Kentucky middle school, Oregon high school, busboy/dishwasher', rights_status='VERIFIED', notes='curl 实际下载并提取文本。书面证词、口头证言、委员会新闻稿须分开登记。'),
 dict(source_id='S014', title='Nvidia CEO Jensen Huang Testifies before U.S. Senate', publisher='C-SPAN (YouTube)', event_date='2026-12-03', published_at='2026-12-03T11:15:05-08:00', url='https://www.youtube.com/watch?v=KHXsEA4Pg18', source_type='VIDEO', locator='lengthSeconds=14389; oath/opening 11:50; Warren 28:30; Kennedy 1:16:38; Britt 1:58:30; Warren 3:00:27; ends 3:10:58', rights_status='RIGHTS_PENDING', notes='C-SPAN 明确要求：纪录片/影片使用其视频须许可。仅登记时间码，不下载。任务书给出的章节时间与页面实际描述不一致，采用实际描述。'),
 dict(source_id='S015', title='Form 12b-25 Notification of Late Filing', publisher='U.S. SEC', event_date='2026-12-04', published_at='2026-12-04', url='https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm', source_type='SEC_FILING', locator='Investigation ongoing; ICFR material weaknesses; prior 10-K conclusions no longer relied upon; re-evaluating Taiwan shipments', rights_status='VERIFIED', notes='实际打开全文。调查仍在进行；复职不是事件结束。'),
 dict(source_id='S016', title='Secretary Granholm Statement on DOE Order Vacating 1954 AEC Decision', publisher='U.S. Department of Energy', event_date='2022-12-16', published_at='2022-12-16', url='https://www.energy.gov/articles/secretary-granholm-statement-doe-order-vacating-1954-atomic-energy-commission-decision', source_type='OFFICIAL_STATEMENT', locator='1954 clearance revoked through flawed process; 1963 Fermi Award; 2022 vacatur', rights_status='VERIFIED', notes='实际打开。1954 年是 AEC 安全许可程序，不是国会听证。'),
 dict(source_id='S017', title='Oppenheimer Resources and Documents', publisher='U.S. DOE / NNSA', event_date='', published_at='', url='https://www.energy.gov/nnsa/oppenheimer-resources-and-documents', source_type='ARCHIVE_INDEX', locator='Historical documents entry', rights_status='UNVERIFIED', notes='本轮未逐项打开。'),
 dict(source_id='S018', title='Senate Rejects Lewis Strauss Nomination', publisher='U.S. Senate', event_date='1959-06-19', published_at='', url='https://www.senate.gov/about/powers-procedures/nominations/strauss-nomination-rejected.htm', source_type='HISTORICAL_PAGE', locator='46-49 vote, 35 minutes past midnight; subject Lewis Strauss', rights_status='VERIFIED', notes='实际打开。1959 年程序对象是 Lewis Strauss，不是奥本海默的安全许可听证。'),
 dict(source_id='S019', title='Jensen Huang | NVIDIA Newsroom bio', publisher='NVIDIA', event_date='', published_at='', url='https://nvidianews.nvidia.com/bios/jensen-huang', source_type='OFFICIAL_BIO', locator='Founded 1993; prior LSI Logic and AMD; BSEE Oregon State, MSEE Stanford', rights_status='RIGHTS_PENDING', notes='实际打开。企业官方自我叙述，需与其他来源交叉核对。'),
 dict(source_id='S020', title='Corporate multimedia | NVIDIA Newsroom', publisher='NVIDIA', event_date='', published_at='', url='https://nvidianews.nvidia.com/multimedia/corporate', source_type='MEDIA_INDEX', locator='Executives; NVIDIA Corporate B-Roll; GTC Washington DC B-Roll; CEO GTC panel', rights_status='RIGHTS_PENDING', notes='实际打开索引。页面未见明确许可文本；不得自动视为可自由用于独立电影。'),
 dict(source_id='S021', title='NVIDIA Online Press Kit index', publisher='NVIDIA', event_date='', published_at='2026-11-30', url='https://nvidianews.nvidia.com/online-press-kit', source_type='MEDIA_INDEX', locator='GTC DC 2026, Berlin 2026, Taipei 2026, GTC 2026, CES 2026', rights_status='RIGHTS_PENDING', notes='实际打开索引；逐套素材许可待向 press@nvidia.com 确认。'),
 dict(source_id='S022', title='GTC Washington DC 2026 News kit', publisher='NVIDIA', event_date='', published_at='2026-11-30', url='https://nvidianews.nvidia.com/online-press-kit/gtc-dc-2026-news', source_type='MEDIA_INDEX', locator='4 image assets; press releases and blogs', rights_status='RIGHTS_PENDING', notes='实际打开。页面无明确许可声明。'),
 dict(source_id='S023', title='Our History: Innovations Over the Years', publisher='NVIDIA', event_date='', published_at='', url='https://www.nvidia.com/en-us/about-nvidia/corporate-timeline/', source_type='OFFICIAL_TIMELINE', locator='1993 founded April 5; 1999 GPU; 2006 CUDA; 2012 AlexNet; 2018 RTX; 2022 Omniverse', rights_status='RIGHTS_PENDING', notes='实际打开。公司自己选择的节点，不等于完整技术史。'),
 dict(source_id='S024', title='Jensen Huang, Founder and CEO of NVIDIA (View From The Top)', publisher='Stanford Graduate School of Business', event_date='', published_at='2024-03-05T16:13:14-08:00', url='https://www.youtube.com/watch?v=lXLBTBBil2U', source_type='VIDEO', locator='lengthSeconds=3387; interview by Shantam Jain', rights_status='RIGHTS_PENDING', notes='curl 实测元数据。高校托管视频不等于允许二次剪辑。'),
 dict(source_id='S025', title='Oral History of Jensen Huang', publisher='Computer History Museum', event_date='2024-08-09', published_at='2025-12-09T09:21:57-08:00', url='https://www.youtube.com/watch?v=0c8i4T9BSqY', source_type='VIDEO', locator='lengthSeconds=4345; Taiwan/Thailand/Oneida/Oregon/Stanford/AMD/NVIDIA; interviewed by Douglas Fairbairn and Hansen Hsu', rights_status='RIGHTS_PENDING', notes='curl 实测元数据。CHM 页面标注 © Computer History Museum；需授权。'),
 dict(source_id='S026', title='NVIDIA GTC Keynote 2026', publisher='NVIDIA', event_date='2026-03-16', published_at='2026-03-16T13:49:08-07:00', url='https://www.youtube.com/watch?v=jw_o0xr8MWU', source_type='VIDEO', locator='lengthSeconds=8336; 6:02 20 Years of CUDA; 10:23 GeForce; 38:31 technology montage', rights_status='RIGHTS_PENDING', notes='curl 实测元数据与章节。企业宣传素材，仅作索引。'),
 dict(source_id='S027', title='Wikimedia Commons category: Jen-Hsun Huang', publisher='Wikimedia Commons', event_date='', published_at='', url='https://commons.wikimedia.org/wiki/Category:Jen-Hsun_Huang', source_type='LICENSED_ARCHIVE', locator='Recursive category enumeration; 142 files with per-file license metadata in rights_evidence/commons_candidates.json', rights_status='VERIFIED', notes='API 实测。肖像权独立于版权；逐项核对许可。'),
 dict(source_id='S028', title='Wikimedia Commons category: Jen-Hsun Huang scandal', publisher='Wikimedia Commons', event_date='', published_at='', url='https://commons.wikimedia.org/wiki/Category:Jen-Hsun_Huang_scandal', source_type='LICENSED_ARCHIVE', locator='Hearing video, photos, transcript PDF, Wyden-Warren letter', rights_status='VERIFIED', notes='API 实测，文件级许可见 S027。'),
 dict(source_id='S029', title='Protecting America’s AI Advantage hearing video (Commons)', publisher='Wikimedia Commons / U.S. Senate', event_date='2026-12-03', published_at='', url='https://commons.wikimedia.org/wiki/File:Protecting_America%E2%80%99s_AI_Advantage-_Oversight_of_U.S._Export_Controls_(3_Dec_2026_senate_hearing).webm', source_type='VIDEO', locator='1280x720, duration 12442.333 s, 2160.98 MiB, Public domain per Commons metadata', rights_status='VERIFIED', notes='仅登记；未下载 2.1 GiB 文件。需核对原始摄像机来源与肖像权。'),
 dict(source_id='S030', title='Jensen Huang testifying before Senate Banking Committee (photo)', publisher='Wikimedia Commons', event_date='2026-12-03', published_at='2026-12-03', url='https://commons.wikimedia.org/wiki/File:Jensen_Huang_testifying_before_the_COMMITTEE_ON_BANKING,_HOUSING,_AND_URBAN_AFFAIRS_(3_December_2026).jpg', source_type='PHOTO', locator='1280x720; Public domain; locally saved', rights_status='VERIFIED', notes='已实际下载、SHA256 校验并查看图像。画面含其他可识别人物。'),
 dict(source_id='S031', title='Transcribed interview of Jensen Huang (December 1, 2026)', publisher='Wikimedia Commons', event_date='2026-12-01', published_at='2026-12-01', url='https://commons.wikimedia.org/wiki/File:Transcribed_interview_of_Jensen_Huang_(December_1,_2026).pdf', source_type='TRANSCRIPT_PDF', locator='1275x1650; 25.7 MiB; Public domain; locally saved', rights_status='VERIFIED', notes='已下载。是闭门问询的文字记录，不是室内影像。'),
 dict(source_id='S032', title='Wyden and Warren letter to NVIDIA', publisher='Wikimedia Commons / U.S. Senate', event_date='2026-12-02', published_at='2026-12-02', url='https://commons.wikimedia.org/wiki/File:12.02.2026-Wyden-and-Warren-Letter-to-Nvidia-on-Accounting-Tax-Reporting-Practices.pdf', source_type='LETTER_PDF', locator='Public domain; locally saved', rights_status='VERIFIED', notes='已下载；议员信函内容属指控/提问，不等同结论。'),
 dict(source_id='S033', title='Stanford 2026 Jensen Huang photo series', publisher='Wikimedia Commons', event_date='2026-04-30', published_at='', url='https://commons.wikimedia.org/wiki/Category:Jen-Hsun_Huang_in_2026', source_type='LICENSED_ARCHIVE', locator='Many CC BY 4.0 / CC BY-SA 4.0 files; two locally saved', rights_status='VERIFIED', notes='同一活动大量连拍，索引须按事件去重，不能按文件数虚增候选。'),
 dict(source_id='S034', title='Commons licensed ambient sound candidates', publisher='Wikimedia Commons', event_date='', published_at='', url='https://commons.wikimedia.org/wiki/Commons:Category:Sound_files', source_type='AUDIO_INDEX', locator='Restaurant ambience 76.25 s PD; dishwasher end 275.83 s PD; typewriter 25.90 s CC BY 4.0; station tunnel 159.71 s CC BY 4.0; server room blocked', rights_status='VERIFIED', notes='5 个音频已下载并 ffprobe 校验；服务器房 mp3 返回 HTML，已标记 BLOCKED。'),
 dict(source_id='S035', title='How can I find videos of Congressional hearings, and are there restrictions?', publisher='Library of Congress', event_date='', published_at='', url='https://ask.loc.gov/law/faq/446544', source_type='RIGHTS_GUIDE', locator='Hearings/publications public domain; video/audio recordings restricted; C-SPAN has separate policy', rights_status='VERIFIED', notes='实际打开。不能笼统称为公有领域。'),
 dict(source_id='S036', title='Streaming Video Use Restrictions and Privacy', publisher='Congress.gov / LOC', event_date='', published_at='', url='https://www.congress.gov/committees/video/restrictions', source_type='RIGHTS_GUIDE', locator='No political purpose; no commercial sponsorship except bona fide news/public affairs documentary; no commercial advertisement', rights_status='VERIFIED', notes='实际打开。独立电影预告片不属于明确豁免。'),
 dict(source_id='S037', title='Copyright & Licensing', publisher='C-SPAN', event_date='', published_at='', url='https://www.c-span.org/about/copyrightsAndLicensing/', source_type='RIGHTS_GUIDE', locator='License required for documentaries, films, television programs or podcasts, even federal events', rights_status='VERIFIED', notes='curl 实际打开。C-SPAN 视频不得未经许可进入成片。'),
 dict(source_id='S038', title='Nvidia CEO Huang said he did not know or could not recall more than 200 times', publisher='Associated Press', event_date='2026-12-04', published_at='2026-12-04', url='https://apnews.com/article/nvidia-jensen-huang-trump-congress-03fc40c64c91eb145d892ad6d4fe299f', source_type='NEWS', locator='Transcript-based report; AP photo credit Julia Demaree Nikhinson', rights_status='REPORTED', notes='搜索结果可见正文片段；未逐字下载全文。'),
 dict(source_id='S039', title='AP photo: Huang arrives for closed-door interview', publisher='Associated Press', event_date='2026-12-01', published_at='2026-12-01', url='https://apnews.com/article/nvidia-jensen-huang-trump-congress-03fc40c64c91eb145d892ad6d4fe299f', source_type='PHOTO', locator='AP Photo/Julia Demaree Nikhinson; "License this photo"', rights_status='RIGHTS_PENDING', notes='合法可见的走廊照片；未下载。'),
 dict(source_id='S040', title='AP photo: Huang departs closed-door interview', publisher='Associated Press', event_date='2026-12-01', published_at='2026-12-01', url='https://www.ksat.com/business/2026/12/01/nvidias-jensen-huang-to-appear-for-questioning-on-capitol-hill-as-probes-begin/', source_type='PHOTO', locator='AP Photo/Allison Robbert; copyright 2026 The Associated Press', rights_status='RIGHTS_PENDING', notes='搜索结果可见图注；未下载。'),
 dict(source_id='S041', title='黃仁勳美眾院閉門約談近12小時結束', publisher='中央社 CNA', event_date='2026-12-01', published_at='2026-12-02', url='https://www.cna.com.tw/news/aopl/202612020051.aspx', source_type='NEWS', locator='Arrival ~8:30 am ET; departure ~8:30 pm ET; silent before reporters', rights_status='REPORTED', notes='搜索结果可见正文；含路透社与中央社摄影图注。'),
 dict(source_id='S042', title='How Jensen Huang’s Nvidia Is Powering the A.I. Revolution', publisher='The New Yorker', event_date='2023-12-04', published_at='2023-12-04', url='https://www.newyorker.com/magazine/2023/12/04/how-jensen-huangs-nvidia-is-powering-the-ai-revolution', source_type='PROFILE', locator='Stephen Witt; 2023 profile used by later biographies', rights_status='BLOCKED', notes='付费墙，不绕过。仅作为文字线索登记。'),
 dict(source_id='S043', title='Dr. Jensen HUANG honorary doctorate citation (2024)', publisher='HKUST', event_date='2024', published_at='', url='https://ccss.hkust.edu.hk/sites/default/files/pdf%20files/honorary-doctorates2024/Dr_Jensen_HUANG_EN.pdf', source_type='INSTITUTIONAL_PDF', locator='Born Taipei 1963; Thailand; Oneida; Aloha; Oregon State; Stanford; LSI Logic; AMD; NVIDIA founded at Denny’s', rights_status='REPORTED', notes='搜索结果可见引文；未下载 PDF。机构表彰文本，非中立史料。'),
 dict(source_id='S044', title='Jensen Huang (Wikipedia)', publisher='Wikipedia', event_date='', published_at='', url='https://en.wikipedia.org/wiki/Jensen_Huang', source_type='SECONDARY_INDEX', locator='Detailed early-life chronology with citations', rights_status='UNVERIFIED', notes='仅作线索入口，不上片事实必须由原始来源支撑。'),
 dict(source_id='S045', title='Oral History of Jensen Huang (collection page)', publisher='Computer History Museum', event_date='2024-08-09', published_at='', url='https://computerhistory.org/blog/oral-history-of-jensen-huang/', source_type='ARCHIVE_INDEX', locator='Interview date 2024-08-09; collection number 102809035 per task brief', rights_status='UNVERIFIED', notes='URL 需再核；视频本体见 S025。'),
 dict(source_id='S046', title='GeForce 256 and early NVIDIA hardware photos', publisher='Wikimedia Commons', event_date='1999', published_at='', url='https://commons.wikimedia.org/wiki/File:Canopus_GeForce_256_DDR.png', source_type='LICENSED_ARCHIVE', locator='Public domain; see rights_evidence/commons_search_candidates.json', rights_status='VERIFIED', notes='API 元数据已核验；未下载。'),
 dict(source_id='S047', title='DGX / CUDA / AlexNet diagram candidates', publisher='Wikimedia Commons', event_date='', published_at='', url='https://commons.wikimedia.org/wiki/Category:AlexNet', source_type='LICENSED_ARCHIVE', locator='CC BY / CC BY-SA diagrams; see rights_evidence/commons_search_candidates.json', rights_status='VERIFIED', notes='API 元数据已核验；示意图不得伪装为历史设备照片。'),
 dict(source_id='S048', title='NVIDIA Corporate B-Roll (asset link)', publisher='NVIDIA', event_date='', published_at='', url='https://nvidianews.nvidia.com/file?fid=69fe10b93d63320ff55f1cb0', source_type='MEDIA_ASSET', locator='Linked from S020; no explicit license text', rights_status='RIGHTS_PENDING', notes='未下载；需向 NVIDIA 申请许可。'),
 dict(source_id='S049', title='NVIDIA CEO Jensen Huang Appears During GTC Washington DC Panel', publisher='NVIDIA', event_date='', published_at='', url='https://nvidianews.nvidia.com/file?fid=6b104e453d63326c3d4d51ab', source_type='MEDIA_ASSET', locator='Linked from S020', rights_status='RIGHTS_PENDING', notes='未下载。'),
 dict(source_id='S050', title='GTC Washington DC B-Roll', publisher='NVIDIA', event_date='', published_at='', url='https://nvidianews.nvidia.com/file?fid=6b1068703d6332686e4d517b', source_type='MEDIA_ASSET', locator='Linked from S020', rights_status='RIGHTS_PENDING', notes='未下载。'),
 dict(source_id='S051', title='Huang testimony summary (Yahoo TW / 東森)', publisher='Yahoo 新聞', event_date='2026-12-03', published_at='2026-12-04', url='https://tw.news.yahoo.com/%E9%BB%83%E4%BB%81%E5%8B%B3%E5%9C%8B%E6%9C%83%E8%AD%89%E8%A9%9E%E6%9B%9D-%E4%B8%8D%E8%AA%8D%E7%82%BA%E9%BB%83%E6%A8%82%E6%98%AF%E4%B8%AD%E5%9C%8B%E9%96%93%E8%AB%9C-%E7%A8%B1%E6%9C%AA%E6%8F%90%E4%BE%9B%E6%95%8F%E6%84%9F%E8%B3%87%E8%A8%8A-145200773.html', source_type='NEWS', locator='Four-point statement; three AI leadership principles', rights_status='REPORTED', notes='搜索结果可见；二手转述，须与 S013/S014 分开。'),
 dict(source_id='S052', title='Reference film REF-A (local)', publisher='User-provided', event_date='', published_at='', url='file:///D:/Jensenhuang/奥本海默/SVID_20261206_155312_1.mp4', source_type='REFERENCE_FILM', locator='ffprobe: 183.22 s, 3134x1440, 50 fps, H.264/AAC, 517807236 bytes', rights_status='RESEARCH_ONLY', notes='SHA256 0a81d1c8...; 仅内部研究，不得复用到成片或公开上传。'),
 dict(source_id='S053', title='Reference film REF-B (local)', publisher='User-provided', event_date='', published_at='', url='file:///D:/Jensenhuang/奥本海默/SVID_20261206_165531_1.mp4', source_type='REFERENCE_FILM', locator='ffprobe: 116.265 s, 3092x1440, 50 fps, H.264/AAC, 340112875 bytes', rights_status='RESEARCH_ONLY', notes='SHA256 2071bd32...; 仅内部研究。'),
 dict(source_id='S054', title='NARA catalog search: Jensen Huang', publisher='U.S. National Archives', event_date='', published_at='', url='https://catalog.archives.gov/search?q=Jensen%20Huang', source_type='ARCHIVE_SEARCH', locator='Search page saved to rights_evidence/nara_search.html; no parseable holdings identified', rights_status='UNVERIFIED', notes='页面为动态渲染，本轮未提取到具体馆藏条目；不宣称 NARA 无馆藏。'),
 dict(source_id='S055', title='Internet Archive advanced search: Jensen Huang movies', publisher='Internet Archive', event_date='', published_at='', url='https://archive.org/advancedsearch.php?q=%22Jensen+Huang%22+AND+mediatype%3Amovies&fl%5B%5D=identifier,title,date,licenseurl&rows=10&page=1&output=json', source_type='ARCHIVE_SEARCH', locator='numFound=4901; returned TV news items (KBS/GEONEWS/ALARABIYA etc.), licenseurl not populated', rights_status='RIGHTS_PENDING', notes='多为新闻广播档案，未见明确开放许可；未下载。'),
 dict(source_id='S056', title='Commons video derivatives for 2026-12-03 hearing', publisher='Wikimedia Commons', event_date='2026-12-03', published_at='', url='https://commons.wikimedia.org/wiki/File:Protecting_America%E2%80%99s_AI_Advantage-_Oversight_of_U.S._Export_Controls_(3_Dec_2026_senate_hearing).webm', source_type='DERIVATIVE_INDEX', locator='API videoinfo: 240p.vp9.webm 444,819,214 B; 360p.mpeg4.mov 1,762,442,020 B; original 2,265,951,809 B', rights_status='VERIFIED_PUBLIC_DOMAIN', notes='发布者提供的合法转码版本；本轮保存 240p VP9 版本，原始 webm 未下载。'),
 dict(source_id='S057', title='Transcript of Nvidia CEO Jensen Huang’s Testimony', publisher='Tech Policy Press', event_date='2026-12-03', published_at='', url='https://www.techpolicy.press/transcript-of-nvidia-ceo-jensen-huangs-testimony-before-the-senate-banking-committee/', source_type='TRANSCRIPT', locator='Auto-generated, lightly edited transcript per secondary bibliography', rights_status='UNVERIFIED', notes='仅登记为潜在替代文字来源；未打开、未下载。'),
]
write_csv('source_index.csv', sources, S_FIELDS)

# ---------------------------------------------------------------------------
# ASSETS
# ---------------------------------------------------------------------------
A_FIELDS = ['asset_id','source_id','subject','description','event_date','media_date','url','source_tc_in','source_tc_out','media_type','native_resolution','fps','duration','audio','rights_holder','license','license_url','rights_status','release_allowed','download_status','local_path','sha256','technical_quality','visual_function','context_notes','restrictions']

commons = json.load(open(os.path.join(BASE,'rights_evidence/commons_candidates.json'),encoding='utf-8'))['items']
# The cropped Senate photo was saved earlier; attach its local path explicitly.
for _x in commons:
    if _x['title'] == 'File:Jensen Huang testifying before the COMMITTEE ON BANKING, HOUSING, AND URBAN AFFAIRS (3 December 2026) (cropped).jpg':
        _x['local_path'] = 'originals/2026-12-03_senate-testimony-crop.jpg'
    if _x['title'] == 'File:Stanford Huang Nvidia.jpg':
        _x['local_path'] = 'originals/stanford-huang-nvidia.jpg'
commons_search = json.load(open(os.path.join(BASE,'rights_evidence/commons_search_candidates.json'),encoding='utf-8'))['items']
audio = json.load(open(os.path.join(BASE,'rights_evidence/commons_audio_candidates.json'),encoding='utf-8'))['licensed_subset']
music = json.load(open(os.path.join(BASE,'rights_evidence/commons_music_candidates.json'),encoding='utf-8'))['items']

def relpath(p):
    return p.replace('\\','/').replace(BASE+'/','') if p else ''

def classify_rights(lic, title=''):
    l=(lic or '').lower()
    if 'public domain' in l or lic == 'CC0':
        return 'VERIFIED_PUBLIC_DOMAIN', 'YES_AFTER_PERSONALITY_REVIEW'
    if 'by-sa' in l:
        return 'VERIFIED_LICENSED', 'YES_WITH_ATTRIBUTION_AND_SA'
    if 'cc by' in l or l.startswith('cc ') or 'godl' in l:
        return 'VERIFIED_LICENSED', 'YES_WITH_ATTRIBUTION'
    return 'UNVERIFIED_RIGHTS', 'NO'

def person_in_frame(title):
    return any(k in title.lower() for k in ['jensen','huang','moderator','senator','reception','meeting','testif'])

assets=[]
n=0
for x in commons:
    t=x['title']
    if not t.startswith('File:'): continue
    n+=1
    rs, rel = classify_rights(x.get('license'), t)
    loc = relpath(x.get('local_path',''))
    desc = x.get('description','')[:180]
    media_date = (x.get('date') or '')[:30]
    res = f"{x.get('width')}x{x.get('height')}" if x.get('width') else ''
    assets.append(dict(
        asset_id=f'A{n:04d}', source_id='S027', subject='Jensen Huang / related archive',
        description=desc or t[5:].replace('_',' '), event_date=media_date[:10], media_date=media_date,
        url=x.get('descriptionurl') or x.get('url',''), media_type=x.get('mediatype') or x.get('mime',''),
        native_resolution=res, duration=x.get('duration') or '',
        rights_holder=x.get('artist') or 'See Commons file page', license=x.get('license',''),
        license_url=x.get('license_url',''), rights_status=rs, release_allowed=rel,
        download_status='SAVED' if loc else 'REGISTERED_ONLY', local_path=loc,
        sha256=sha256(os.path.join(BASE,loc)) if loc else '',
        technical_quality='VERIFIED_METADATA' if not loc else 'VERIFIED_LOCAL',
        visual_function='人物/场景候选；用途待导演确认',
        context_notes=('文件级许可由 Commons API 元数据核验；肖像权与人格权仍需单独审查。' if person_in_frame(t) else '物件/空间候选；需核对是否含第三方权利。'),
        restrictions=('含可识别人物，需肖像权/人格权审查' if person_in_frame(t) else '按许可署名；不得宣称历史遗物'),
        audio='NO'
    ))

# Filtered technical-history candidates from Commons search
kw=['geforce','dgx','cuda','alexnet','nvidia','h100','gb200','server','data center','endeavor','supercomputer','blackwell']
for x in commons_search:
    t=x['title']
    if not any(k in t.lower() for k in kw): continue
    if t.startswith('File:71 Plymouth') or 'Fishing Net' in t: continue
    n+=1
    rs, rel = classify_rights(x.get('license'), t)
    res = f"{x.get('width')}x{x.get('height')}" if x.get('width') else ''
    assets.append(dict(
        asset_id=f'A{n:04d}', source_id='S046' if 'geforce' in t.lower() else 'S047',
        subject='Technology / infrastructure', description=x.get('description','')[:180] or t[5:].replace('_',' '),
        event_date=(x.get('date') or '')[:10], media_date=(x.get('date') or '')[:30],
        url=x.get('descriptionurl') or x.get('url',''), media_type=x.get('mime',''),
        native_resolution=res, duration=x.get('duration') or '', license=x.get('license',''),
        license_url=x.get('license_url',''), rights_holder=x.get('artist') or 'See Commons file page',
        rights_status=rs, release_allowed=rel, download_status='REGISTERED_ONLY', local_path='', sha256='',
        technical_quality='VERIFIED_METADATA', visual_function='技术演化候选；非历史照片的示意图必须标注',
        context_notes='来自 Commons 关键词检索；未逐项打开说明页，许可以 API 元数据为准。',
        restrictions='示意图/现代设备不得冒充 1990s-2000s 历史画面', audio='NO'
    ))

# Audio assets
for x in audio:
    n+=1
    rs, rel = classify_rights(x.get('license'), x['title'])
    loc=relpath(x.get('local_path',''))
    assets.append(dict(
        asset_id=f'A{n:04d}', source_id='S034', subject='Ambient sound',
        description=x['title'][5:].replace('_',' '), event_date='', media_date=(x.get('date') or '')[:30],
        url=x.get('descriptionurl') or x.get('url',''), media_type='AUDIO', duration=x.get('duration') or '',
        license=x.get('license',''), license_url=x.get('license_url',''), rights_holder=x.get('artist') or 'See Commons file page',
        rights_status=rs if x.get('download_status')!='BLOCKED_HTML_RESPONSE' else 'BLOCKED',
        release_allowed=rel if x.get('download_status')!='BLOCKED_HTML_RESPONSE' else 'NO',
        download_status=('SAVED' if loc else 'BLOCKED_HTML_RESPONSE'), local_path=loc,
        sha256=sha256(os.path.join(BASE,loc)) if loc else '', technical_quality='VERIFIED_FFPROBE' if loc else 'FAILED_DOWNLOAD',
        visual_function='环境声/拟音候选', context_notes='ffprobe 实测时长；非真实事件同期声，不得冒充历史原声。',
        restrictions='仅作环境氛围；按许可署名', audio='YES'
    ))

# Explicitly licensed music beds (not the Oppenheimer score)
for x in music:
    if not x.get('local_path'): continue
    n+=1
    rs, rel = classify_rights(x.get('license'), x['title'])
    loc=relpath(x['local_path'])
    assets.append(dict(
        asset_id=f'A{n:04d}', source_id='S034', subject='Licensed music bed',
        description=x['title'][5:].replace('_',' '), event_date='', media_date='',
        url='https://commons.wikimedia.org/wiki/'+urllib_quote(x['title'].replace(' ','_')), media_type='AUDIO',
        duration=x.get('duration') or '', license=x.get('license',''), license_url=x.get('license_url',''),
        rights_holder=x.get('artist') or 'See Commons file page', rights_status=rs, release_allowed=rel,
        download_status='SAVED', local_path=loc, sha256=sha256(os.path.join(BASE,loc)),
        technical_quality='VERIFIED_FFPROBE', visual_function='原创音乐床候选；非《奥本海默》原声',
        context_notes='明确许可；使用前仍须核对署名与具体授权条款。', restrictions='不得伪装为历史同期声或参考片配乐', audio='YES'
    ))

# Curated non-Commons assets
manual = [
 ('S014','2026-12-03 Senate hearing — full C-SPAN video','00:00:08','03:10:58','VIDEO','14389 s','RIGHTS_PENDING','NO','REGISTERED_ONLY','制度空间/公开质询完整语境；关键章节 11:50 / 28:30 / 1:16:38 / 1:58:30 / 3:00:27','C-SPAN 许可要求；未下载'),
 ('S024','Stanford GSB View From The Top interview','00:00:00','00:56:27','VIDEO','3387 s','RIGHTS_PENDING','NO','REGISTERED_ONLY','共同创业/选择/失败的自述语境','仅登记时间范围，未逐帧核验'),
 ('S025','CHM Oral History of Jensen Huang','00:00:00','01:12:25','VIDEO','4345 s','RIGHTS_PENDING','NO','REGISTERED_ONLY','来处/移民/Oneida/Oregon/AMD 的自述语境','© Computer History Museum；未下载'),
 ('S026','NVIDIA GTC 2026 keynote','00:06:02','00:10:23','VIDEO','8336 s','RIGHTS_PENDING','NO','REGISTERED_ONLY','20 Years of CUDA → GeForce 章节；企业视角','章节来自官方描述；未下载'),
 ('S029','Commons Senate hearing video','','','VIDEO','12442.333 s','VERIFIED_PUBLIC_DOMAIN','YES_AFTER_PERSONALITY_REVIEW','REGISTERED_ONLY','制度空间/证人席/委员会全景','2.1 GiB，未下载；与 C-SPAN 版本不同'),
 ('S030','Senate testimony photo (local)','','','PHOTO','1280x720','VERIFIED_PUBLIC_DOMAIN','YES_AFTER_PERSONALITY_REVIEW','SAVED','证人席、手势、文件与麦克风','含其他可识别人物'),
 ('S031','Dec 1 transcribed interview PDF (local)','','','PDF','1275x1650','VERIFIED_PUBLIC_DOMAIN','YES','SAVED','闭门问询的文字记录；不可影像化','需区分主席指控与当事人回答'),
 ('S032','Wyden/Warren letter PDF (local)','','','PDF','1275x1650','VERIFIED_PUBLIC_DOMAIN','YES','SAVED','制度文件/书面质询','指控不等于结论'),
 ('S013','Written testimony PDF (local)','','','PDF','','VERIFIED_PUBLIC_DOMAIN','YES','SAVED','自述传记与政策立场；一段可上片事实','书面证词不等于口头证言'),
 ('S039','AP arrival photo 2026-12-01','','','PHOTO','','RIGHTS_PENDING','NO','REGISTERED_ONLY','走廊/进入/媒体包围；无室内画面','AP 需许可'),
 ('S040','AP departure photo 2026-12-01','','','PHOTO','','RIGHTS_PENDING','NO','REGISTERED_ONLY','离开/沉默/追问','AP 需许可'),
 ('S048','NVIDIA Corporate B-Roll','','','VIDEO','','RIGHTS_PENDING','NO','REGISTERED_ONLY','企业素材池；待许可','未下载'),
 ('S049','NVIDIA CEO GTC panel','','','VIDEO','','RIGHTS_PENDING','NO','REGISTERED_ONLY','公共人物在非演讲场合','未下载'),
 ('S050','NVIDIA GTC DC B-Roll','','','VIDEO','','RIGHTS_PENDING','NO','REGISTERED_ONLY','会议空间/技术展示','未下载'),
 ('S052','Reference film REF-A','','','VIDEO','183.22 s','RESEARCH_ONLY','NO','LOCAL_EXISTING','视听语言参考；不得复用到成片','SHA256 0a81d1c8c027d97455430872e2f1a7b3c0bcb356bee0e752873951f3ad83e97d'),
 ('S053','Reference film REF-B','','','VIDEO','116.265 s','RESEARCH_ONLY','NO','LOCAL_EXISTING','视听语言参考；不得复用到成片','SHA256 2071bd327cea2d1f11a02c37611f6e7b4918f6dd5971ffbff814ed6e3de45599'),
 ('S056','2026-12-03 Senate hearing — Commons 240p VP9 derivative','','','VIDEO','12442.333 s','VERIFIED_PUBLIC_DOMAIN','YES_AFTER_PERSONALITY_REVIEW','REGISTERED_ONLY','公共领域听证影像的实际可下载版本；与 C-SPAN 版本不同','原始 webm 2,265,951,809 B 未下载；本条保存发布者 240p 转码 444,819,214 B'),
 ('S057','Tech Policy Press hearing transcript','','','TRANSCRIPT','','UNVERIFIED','NO','REGISTERED_ONLY','潜在文字替代来源','自动转写、轻度编辑；未打开'),
]
for sid,title,tin,tout,mtype,dur,rs,rel,dl,func,notes in manual:
    n+=1
    row=dict(asset_id=f'A{n:04d}',source_id=sid,subject=title,description=title,event_date='',media_date='',url='',
        source_tc_in=tin,source_tc_out=tout,media_type=mtype,duration=dur,rights_status=rs,release_allowed=rel,
        download_status=dl,technical_quality='VERIFIED_METADATA' if dl!='LOCAL_EXISTING' else 'VERIFIED_FFPROBE',
        visual_function=func,context_notes=notes,restrictions=notes,audio='YES' if mtype=='VIDEO' else 'NO')
    for k in A_FIELDS:
        row.setdefault(k,'')
    local_map={
        'S030':'originals/2026-12-03_senate-testimony-photo.jpg',
        'S031':'originals/2026-12-01_house-transcribed-interview.pdf',
        'S032':'originals/2026-12-02_wyden-warren-letter.pdf',
        'S013':'originals/2026-12-03_jensen-huang-written-testimony.pdf',
        'S056':'originals/2026-12-03_senate-hearing_240p-vp9.webm',
    }
    if sid in local_map:
        lp=os.path.join(BASE,local_map[sid])
        expected=444819214 if sid=='S056' else None
        if os.path.exists(lp) and (expected is None or os.path.getsize(lp)==expected):
            row['local_path']=local_map[sid]
            row['sha256']=sha256(lp)
            row['download_status']='SAVED'
    if sid in ('S052','S053'):
        row['download_status']='LOCAL_EXISTING'
    assets.append(row)

write_csv('asset_index.csv', assets, A_FIELDS)

# ---------------------------------------------------------------------------
# RIGHTS MATRIX
# ---------------------------------------------------------------------------
R_FIELDS=['rights_class','source_ids','example_assets','rights_status','license_terms','key_restrictions','attribution_required','release_allowed','contact_or_path','evidence_path','notes']
rights_rows=[
 dict(rights_class='U.S. government records / public domain',source_ids='S002,S007,S008,S015,S016,S018,S029,S030,S031,S032',example_assets='A0001+, Senate hearing photo, transcript PDFs',rights_status='VERIFIED_PUBLIC_DOMAIN',license_terms='Federal government works generally public domain; Commons marks files PD',key_restrictions='Does not cover third-party embedded images/music; personality rights remain; committee video recordings have separate restrictions',attribution_required='NO (recommended)',release_allowed='YES_AFTER_PERSONALITY_REVIEW',contact_or_path='See source pages',evidence_path='rights_evidence/RIGHTS-NOTES.md',notes='Congressional publications PD, but recordings restricted per LOC/Congress.gov.'),
 dict(rights_class='Creative Commons licensed (Commons)',source_ids='S027,S033,S046,S047',example_assets='Stanford 2026 series, GeForce 256, DGX/CUDA diagrams',rights_status='VERIFIED_LICENSED',license_terms='CC0 / PD / CC BY / CC BY-SA / GODL-India',key_restrictions='Attribution; share-alike if adapted; personality rights for identifiable persons',attribution_required='YES for CC BY/BY-SA',release_allowed='YES_WITH_ATTRIBUTION',contact_or_path='Commons file description pages',evidence_path='rights_evidence/commons_candidates.json; rights_evidence/commons_search_candidates.json',notes='按文件逐项核对；不按目录整体推定。'),
 dict(rights_class='C-SPAN video',source_ids='S014,S037',example_assets='2026-12-03 Senate hearing full video',rights_status='RIGHTS_PENDING',license_terms='License required for documentaries/films/TV/podcasts',key_restrictions='No unlicensed commercial use; non-commercial web posting with attribution is a different category',attribution_required='N/A',release_allowed='NO',contact_or_path='C-SPAN online license request',evidence_path='rights_evidence/RIGHTS-NOTES.md',notes='未下载；仅使用已核验时间码做研究。'),
 dict(rights_class='Congress.gov committee video',source_ids='S036',example_assets='House committee streaming video',rights_status='RIGHTS_PENDING',license_terms='No political purpose; no commercial sponsorship except bona fide news/public affairs documentary',key_restrictions='No commercial advertisement; redistribution subject to same notice',attribution_required='N/A',release_allowed='NO',contact_or_path='House/Senate Radio-TV Correspondents’ Gallery',evidence_path='rights_evidence/RIGHTS-NOTES.md',notes='独立电影预告片不在明确豁免内。'),
 dict(rights_class='NVIDIA media assets',source_ids='S019,S020,S021,S022,S048,S049,S050',example_assets='Corporate B-Roll, GTC decks, executive photos',rights_status='RIGHTS_PENDING',license_terms='No explicit license found on index pages',key_restrictions='Corporate publicity material; third-party music/portraits may be embedded',attribution_required='TBD',release_allowed='NO',contact_or_path='press@nvidia.com',evidence_path='rights_evidence/RIGHTS-NOTES.md',notes='公开可观看不等于可用于独立电影。'),
 dict(rights_class='News photography / reporting',source_ids='S005,S006,S038,S039,S040,S041,S051',example_assets='AP photos, CNA text, Yahoo summaries',rights_status='RIGHTS_PENDING',license_terms='Copyrighted editorial content',key_restrictions='No republication or film use without license; AP photos explicitly "License this photo"',attribution_required='N/A',release_allowed='NO',contact_or_path='AP / CNA / respective publisher',evidence_path='rights_evidence/RIGHTS-NOTES.md',notes='图注可做事实线索；不得下载/复用。'),
 dict(rights_class='University / museum archives',source_ids='S024,S025,S043',example_assets='Stanford GSB interview, CHM oral history',rights_status='RIGHTS_PENDING',license_terms='Institution-specific; CHM page states © Computer History Museum',key_restrictions='May include third-party music, archive footage, and interview rights',attribution_required='TBD',release_allowed='NO',contact_or_path='Stanford GSB / CHM / HKUST',evidence_path='rights_evidence/RIGHTS-NOTES.md',notes='仅登记元数据。'),
 dict(rights_class='Reference films (local)',source_ids='S052,S053',example_assets='REF-A, REF-B',rights_status='RESEARCH_ONLY',license_terms='User-provided internal reference only',key_restrictions='No music/dialogue/frames in final film or public upload',attribution_required='N/A',release_allowed='NO',contact_or_path='Director’s decision required',evidence_path='rights_evidence/RIGHTS-NOTES.md',notes='如已公开仓库中出现且未授权，应向用户报告限制公开访问；本组不删除、不改历史。'),
]
write_csv('rights_matrix.csv', rights_rows, R_FIELDS)

# ---------------------------------------------------------------------------
# DOWNLOAD MANIFEST
# ---------------------------------------------------------------------------
D_FIELDS=['file_name','source_id','source_url','media_type','license','license_url','downloaded_at','local_path','size_bytes','sha256','verification_method','notes']
download_rows=[]
for a in assets:
    if a['download_status'] not in ('SAVED','LOCAL_EXISTING'): continue
    p=os.path.join(BASE,a['local_path']) if a['local_path'] else ''
    download_rows.append(dict(file_name=os.path.basename(a['local_path']) if a['local_path'] else a['subject'],
        source_id=a['source_id'], source_url=a['url'], media_type=a['media_type'], license=a['license'], license_url=a['license_url'],
        downloaded_at=ACCESSED_LATE if a['source_id'] in ('S027','S030','S031','S032','S033','S034') else '',
        local_path=a['local_path'], size_bytes=os.path.getsize(p) if p and os.path.exists(p) else '',
        sha256=a['sha256'], verification_method='SHA256 + ffprobe for A/V' if a['media_type'] in ('AUDIO','VIDEO') else 'SHA256 + visual/magic-byte check',
        notes=a['context_notes']))
write_csv('download_manifest.csv', download_rows, D_FIELDS)

# ---------------------------------------------------------------------------
# SOUND ASSET INDEX
# ---------------------------------------------------------------------------
SOUND_FIELDS=['asset_id','title','source_id','duration_seconds','license','license_url','local_path','sha256','rights_status','sound_function','notes']
sound_rows=[]
for a in assets:
    if a['audio']!='YES': continue
    sound_rows.append(dict(asset_id=a['asset_id'],title=a['subject'],source_id=a['source_id'],duration_seconds=a['duration'],
        license=a['license'],license_url=a['license_url'],local_path=a['local_path'],sha256=a['sha256'],
        rights_status=a['rights_status'],sound_function=a['visual_function'],notes=a['context_notes']))
write_csv('SOUND-ASSET-INDEX.csv', sound_rows, SOUND_FIELDS)

print('sources',len(sources),'assets',len(assets),'downloads',len(download_rows),'sound',len(sound_rows))
