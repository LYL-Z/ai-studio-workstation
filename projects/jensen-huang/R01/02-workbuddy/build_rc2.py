#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""RC2 media inventory, readiness JSON and master selects.
All inputs/outputs stay in D:/AI-Studio/projects/jensen-huang/R01/02-workbuddy/.
"""
import csv, json, os, hashlib, subprocess, datetime

BASE = 'D:/AI-Studio/projects/jensen-huang/R01/02-workbuddy'
ORIG = os.path.join(BASE, 'originals')
GENERATED = '2026-12-06T11:30Z'

def rows(name):
    with open(os.path.join(BASE, name), encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))

assets = rows('asset_index.csv')
sources = rows('source_index.csv')
downloads = rows('download_manifest.csv')
sounds = rows('SOUND-ASSET-INDEX.csv')

# --- local media facts -------------------------------------------------------
def ffprobe_duration(path):
    try:
        out = subprocess.check_output([
            'ffprobe','-v','error','-show_entries','format=duration',
            '-of','default=nw=1:nk=1', path
        ], stderr=subprocess.DEVNULL, timeout=60).decode().strip()
        return float(out)
    except Exception:
        return None

def sha256(path):
    h=hashlib.sha256()
    with open(path,'rb') as f:
        for c in iter(lambda:f.read(1024*1024),b''): h.update(c)
    return h.hexdigest()

local_videos=[]
for fn in sorted(os.listdir(ORIG)):
    if fn.lower().endswith(('.mp4','.webm','.mov','.mkv')):
        p=os.path.join(ORIG,fn)
        d=ffprobe_duration(p)
        local_videos.append({'file':fn,'bytes':os.path.getsize(p),'duration_sec':d,'sha256':sha256(p)})
ref_videos=[]
for fn,label in [('SVID_20261206_155312_1.mp4','REF-A'),('SVID_20261206_165531_1.mp4','REF-B')]:
    p='D:/Jensenhuang/奥本海默/'+fn
    if os.path.exists(p):
        ref_videos.append({'file':label,'bytes':os.path.getsize(p),'duration_sec':ffprobe_duration(p),'sha256':sha256(p)})

# --- inventory metrics -------------------------------------------------------
def dedup_key(a):
    return a['url'].strip() if a['url'].strip() else 'NOURL:'+a['asset_id']

candidate_total=len(assets)
dedup_total=len({dedup_key(a) for a in assets})
downloaded=[d for d in downloads if d.get('local_path') and os.path.exists(os.path.join(BASE,d['local_path']))]
downloaded_videos=[d for d in downloaded if d['media_type']=='VIDEO']
downloaded_images=[d for d in downloaded if d['media_type'] in ('PHOTO','BITMAP')]
downloaded_audio=[d for d in downloaded if d['media_type']=='AUDIO']
decoded_video_duration=round(sum(v['duration_sec'] or 0 for v in local_videos),3)
decoded_all_video_duration=round(decoded_video_duration+sum(v['duration_sec'] or 0 for v in ref_videos),3)

verified_statuses={'VERIFIED_LICENSED','VERIFIED_PUBLIC_DOMAIN'}
confirmed_index=[a for a in assets if a['rights_status'] in verified_statuses and a['release_allowed']!='NO']
confirmed_local=[a for a in assets if a['rights_status'] in verified_statuses and a['release_allowed']!='NO' and a['download_status']=='SAVED']
research_only=[a for a in assets if a['rights_status']=='RESEARCH_ONLY']
need_permission=[a for a in assets if a['rights_status'] in {'RIGHTS_PENDING','UNVERIFIED','UNVERIFIED_RIGHTS','BLOCKED'}]
unusable=[a for a in assets if a['release_allowed']=='NO']

inventory={
 'candidate_total':candidate_total,
 'deduplicated_total':dedup_total,
 'downloaded_videos':len(downloaded_videos),
 'downloaded_images':len(downloaded_images),
 'downloaded_audio':len(downloaded_audio),
 'decoded_local_video_duration_sec':decoded_video_duration,
 'decoded_all_local_video_including_references_sec':decoded_all_video_duration,
 'confirmed_usable_index_entries':len(confirmed_index),
 'confirmed_usable_local_files':len(confirmed_local),
 'research_only_entries':len(research_only),
 'need_further_permission_or_verification':len(need_permission),
 'unusable_release_allowed_no':len(unusable),
 'source_rows':len(sources),
 'download_manifest_rows':len(downloads),
 'sound_index_rows':len(sounds),
}

timecode_reconciliation={
 'c_span_youtube':{
   'id':'KHXsEA4Pg18','media_total_sec':14389,'media_total_hms':'03:59:49',
   'hearing_end_position_sec':11458,'hearing_end_hms':'03:10:58',
   'gap_sec':14389-11458,'gap_hms':'00:48:51',
   'publisher_chapters':{'oath_opening':'00:11:50','warren_1':'00:28:30','kennedy':'01:16:38','britt':'01:58:30','warren_2':'03:00:27','hearing_ends':'03:10:58'},
   'status':'发布者页面元数据已核验；视频未下载、未逐帧观看'},
 'commons_webm_240p':{
   'local_file':'originals/2026-12-03_senate-hearing_240p-vp9.webm',
   'media_total_sec':12442.333,'media_total_hms':'03:27:22.333',
   'live_coverage_starts_approximately':'00:16:30-00:17:00（16:00 抽帧仍为片头卡，17:00 抽帧已为 Chairman Scott 现场画面）',
   'observed_frames':[
     {'tc':'00:00:10','observation':'片头卡：UNITED STATES SENATE COMMITTEE HEARING CHANNELS；听证人名与标题；Coverage begins at 10:00 am'},
     {'tc':'00:16:00','observation':'片头卡，文字为 Coverage begins momentarily'},
     {'tc':'00:17:00','observation':'现场画面：主席台，名牌 MR. SCOTT CHAIRMAN'},
     {'tc':'00:28:30','observation':'证人席：黄仁勋低头看文件，名牌 MR. JENSEN HUANG'},
     {'tc':'00:30:00','observation':'证人席近景：黄仁勋、名牌 MR. JENSEN HUANG、桌前水瓶与文件'},
     {'tc':'01:00:00','observation':'委员席：名牌 MR. REED'},
     {'tc':'01:16:38','observation':'委员席：名牌 MR. WARNER；与 C-SPAN 所述 Kennedy 章节不一致'},
     {'tc':'01:58:30','observation':'委员席：名牌 MR. BANKS；与 C-SPAN 所述 Britt 章节不一致'},
     {'tc':'03:00:27','observation':'证人席：黄仁勋正在发言'},
     {'tc':'03:10:58','observation':'委员席：名牌 MR. HAGERTY；并非本源版本会议结束位置'},
     {'tc':'03:27:10','observation':'广角：委员会会场，人员起立/走动，摄影人群；接近媒体文件末尾'}
   ],
   'audio':'opus 48 kHz stereo；28:30 起 30 秒 volumedetect mean -26.4 dB / max -4.7 dB，确认非静音',
   'warning':'此版本与 C-SPAN 版时长和章节均不同；不得互相套用时间码。抽帧不等于连续观看，未给出精确剪辑入出点。'
 },
 'task_brief_earlier_chapters':{
   'values':{'oath_opening':'01:11:30','warren':'01:28:18','kennedy':'02:16:19','britt':'02:58:11'},
   'offset_vs_c_span_first_four_approx':'约 +00:59:40',
   'handling':'记录为不同版本/口径；不推断原因，不写入有效剪辑时间码'
 }
}

readiness={
 'editorial_review_ready_local':[a['asset_id'] for a in confirmed_local],
 'blocked_from_film':[a['asset_id'] for a in unusable],
 'license_requests_drafted_not_sent':'rights_evidence/LICENSE-REQUEST-DRAFTS.md',
 'no_synthetic_history':'本轮未生成、未使用合成历史画面或声音',
}

media={
 'local_videos':local_videos,
 'reference_videos_research_only':ref_videos,
 'primary_video_versions':{
   'V1':'Commons 240p VP9 转码（PD，已下载，12442.333 s）',
   'V2':'C-SPAN YouTube（需许可，未下载，14389 s）',
   'V3':'Commons 原始 webm（PD，未下载，12442.333 s）',
   'V4':'Commons CC BY 3.0 PM Modi 圆桌访谈短片（已下载，103.788 s）'
 }
}

out={'task':'JH-R01-02-RC2','generated_at':GENERATED,
     'source_of_truth':['asset_index.csv','source_index.csv','rights_matrix.csv','download_manifest.csv','SOUND-ASSET-INDEX.csv','local files under originals/'],
     'inventory':inventory,'timecode_reconciliation':timecode_reconciliation,
     'media':media,'readiness':readiness,
     'notes':['网址不计入视频文件；仅 originals/ 内可解码文件计入下载数。',
              '已确认可用于本项目为权利层面判定；含可识别人物仍需肖像权审查。',
              '未连续观看长视频，故不填写虚构的精确入点出点。']}
with open(os.path.join(BASE,'MEDIA-READINESS.json'),'w',encoding='utf-8') as f:
    json.dump(out,f,ensure_ascii=False,indent=2)

# --- MASTER SELECTS V2 -------------------------------------------------------
F=['select_id','category','asset_id','source_id','media_type','source_version','tc_in','tc_out','duration_sec',
   'visual_description','audio_description','rights_status','release_allowed','verification_basis','notes']
sel=[]
def add(cat,asset_id,source_id,media_type,version,tin,tout,dur,visual,audio,rights,release,basis,notes):
    sel.append(dict(select_id=f'MS-{len(sel)+1:03d}',category=cat,asset_id=asset_id,source_id=source_id,
        media_type=media_type,source_version=version,tc_in=tin,tc_out=tout,duration_sec=dur,
        visual_description=visual,audio_description=audio,rights_status=rights,release_allowed=release,
        verification_basis=basis,notes=notes))

H='Commons 240p VP9 transcode (PD), original webm not downloaded'
C='C-SPAN YouTube upload (rights pending, not downloaded)'
D='Local file + ffprobe + sampled frame review'
M='Publisher metadata only; not downloaded/not viewed'

# 1 人物起源
add('1 人物起源','A0220','S013','PDF','Written testimony PDF','','','','本人书面自述：九岁赴美、肯塔基中学、俄勒冈高中、周末 busboy/dishwasher','N/A','VERIFIED_PUBLIC_DOMAIN','YES','实际下载与文本提取','传记基线；不得改写为第一人称童年记忆')
add('1 人物起源','','S025','VIDEO','CHM oral history YouTube','00:00:00','01:12:25','4345','未逐帧观看；发布者描述覆盖台湾→泰国→Oneida→俄勒冈→硅谷','含音频但未下载','RIGHTS_PENDING','NO',M,'整段范围来自页面元数据，不是精确剪辑点')
add('1 人物起源','A0030','S027','IMAGE','Commons CC BY-SA 4.0 crop','','','','抽帧查看：灰发、眼镜、黑色皮夹克、领夹麦；室内近景','N/A','VERIFIED_LICENSED','YES_WITH_ATTRIBUTION',D,'2026-04-30 Stanford CS 153 炉边谈话')
add('1 人物起源','A0035','S027','IMAGE','Commons CC BY 4.0 crop','','','','已查看：深色西装、蓝领带，坐在讨论会现场，背景为室内墙面','N/A','VERIFIED_LICENSED','YES_WITH_ATTRIBUTION',D,'2026 Stanford U.S. Leadership in AI 讨论会')
add('1 人物起源','','S043','PDF','HKUST honorary citation','','','','机构表彰文本：1963 台北出生、泰国、Oneida、Aloha、俄勒冈州立/斯坦福、LSI/AMD','N/A','REPORTED','NO','搜索结果可见引文，未下载','表彰体不是中立史料')

# 2 创业与失败
add('2 创业与失败','','S024','VIDEO','Stanford GSB YouTube','00:00:00','00:56:27','3387','未逐帧观看；发布者描述含创业、融资、非共识押注、困难时期','含音频但未下载','RIGHTS_PENDING','NO',M,'时间码为整段范围')
add('2 创业与失败','','S023','WEB','NVIDIA corporate timeline','','','','官方节点：1993-04-05 创立；1999 GPU；2006 CUDA；2012 AlexNet','N/A','RIGHTS_PENDING','NO','页面实际打开','公司自述节点')
add('2 创业与失败','A0153','S046','IMAGE','Commons PD GeForce 256 photo','','','','元数据为 GeForce 256 DDR 显卡实物；未逐张打开','N/A','VERIFIED_PUBLIC_DOMAIN','YES_AFTER_PERSONALITY_REVIEW','Commons API 元数据','不得冒充 1999 年原始发布会照片')
add('2 创业与失败','','PRACTICAL-SHOOT-LIST','SHOT','Self-shot Denny’s-style table','','','','自制：餐盘、水杯、旧菜单；不得声称真实历史现场','现场同期声可自录','SELF_SHOT','PENDING_DIRECTOR','清单条目','见 PRACTICAL-SHOOT-LIST.md 第 1 项')

# 3 工程与创造
add('3 工程与创造','A0007','S027','IMAGE','Commons CC BY 2.0','','','','已查看：舞台远景，黄仁勋手持绿色卡片；背后大屏文字 TESLA P4 & P40 INFERENCING ACCELERATORS，观众剪影','N/A','VERIFIED_LICENSED','YES_WITH_ATTRIBUTION',D,'2016 GTC Taiwan；非产品清单式堆砌')
add('3 工程与创造','','S026','VIDEO','NVIDIA GTC 2026 keynote','00:06:02','00:10:23','861','未逐帧观看；发布者章节为 20 Years of CUDA → GeForce','含音频但未下载','RIGHTS_PENDING','NO',M,'企业宣传视角')
add('3 工程与创造','A0143','S047','IMAGE','Commons CC BY-SA 4.0 diagram','','','','AlexNet 结构示意图；未逐张打开','N/A','VERIFIED_LICENSED','YES_WITH_ATTRIBUTION_AND_SA','Commons API 元数据','必须标注为示意图')
add('3 工程与创造','A0206','S034','AUDIO','Commons PD restaurant ambience','','','76.251','无画面','真实环境声文件，非历史事件同期声','VERIFIED_PUBLIC_DOMAIN','YES','ffprobe 实测','餐厅劳动声音底')
add('3 工程与创造','','S034','AUDIO','Commons CC BY 3.0 server-room (failed)','','','170.815','无画面','下载返回 HTML，ffprobe 失败','BLOCKED','NO','下载失败记录','见 ARCHIVE-GAPS.md')

# 4 技术革命
add('4 技术革命','A0135','S027','VIDEO','Commons CC BY 3.0 original webm','00:00:00','01:43.788','103.788','抽帧 0:02/0:25/0:55/1:35：单人中近景，深色西装、蓝领带、眼镜；红色背板文字 Engineering Tech CEOs Roundtable with Prime Minister Shri Narendra Modi / New York | September 22, 2024；右侧米色窗帘；左下有他人头部局部','opus 48 kHz stereo；mean -19.4 dB / max -0.0 dB，确认非静音；未逐句听辨','VERIFIED_LICENSED','YES_WITH_ATTRIBUTION',D,'全片可作入出点范围；未连续观看逐秒剪辑点')
add('4 技术革命','A0216','S029','VIDEO','Commons original webm (PD, not downloaded)','','','12442.333','未下载、未逐帧观看；仅元数据时长','未核验','VERIFIED_PUBLIC_DOMAIN','YES_AFTER_PERSONALITY_REVIEW','Commons API 元数据','不得套用 C-SPAN 时间码')
add('4 技术革命','','S023','WEB','NVIDIA timeline 2012 AlexNet','','','','官方叙述：GPU 支撑 AlexNet 突破','N/A','RIGHTS_PENDING','NO','页面实际打开','技术史节点')

# 5 失去与归来
add('5 失去与归来','','S001','WEB','NVIDIA board statement 2026-11-08','','','','官方文本：独立调查、外部律师、无理由相信受损但继续调查','N/A','VERIFIED','PENDING_DIRECTOR','页面实际打开','当时表述不等于最终结论')
add('5 失去与归来','','S002','PDF','SEC 8-K 2026-11-11','','','','Item 5.02：接受辞职；Kress 临时 CEO；Jones 主席','N/A','VERIFIED_PUBLIC_DOMAIN','YES','页面实际打开','监管文件语气')
add('5 失去与归来','','S005','WEB','CNA full translation 2026-11-17','','','','全文翻译：53 年来美、严重错误、愿回归','N/A','RIGHTS_PENDING','NO','页面实际打开','不可冒充本人逐字原文上片')
add('5 失去与归来','','S008','PDF','SEC EX-99.1 2026-11-23','','','','一致投票复职；收到政府高层意见；调查继续','N/A','VERIFIED_PUBLIC_DOMAIN','YES','页面实际打开','复职不是免责')

# 6 国会审视
add('6 国会审视','A0228','S056','VIDEO',H,'00:00:00','00:16:30','990','抽帧 0:10 与 16:00 均为片头卡；文字含听证标题与 Coverage begins momentarily','opus 48 kHz stereo；28:30 段 volumedetect mean -26.4 dB / max -4.7 dB','VERIFIED_PUBLIC_DOMAIN','YES_AFTER_PERSONALITY_REVIEW',D,'片头卡，非会议画面')
add('6 国会审视','A0228','S056','VIDEO',H,'00:17:00','00:20:00','180','抽帧 17:00 与 20:00：主席台，名牌 MR. SCOTT CHAIRMAN，主席在发言/低头看文件','真实同期声轨存在','VERIFIED_PUBLIC_DOMAIN','YES_AFTER_PERSONALITY_REVIEW',D,'观察窗口，非精确剪辑点')
add('6 国会审视','A0228','S056','VIDEO',H,'00:28:30','00:30:00','90','抽帧：证人席黄仁勋，名牌 MR. JENSEN HUANG，低头翻看文件，桌前水瓶','真实同期声轨存在','VERIFIED_PUBLIC_DOMAIN','YES_AFTER_PERSONALITY_REVIEW',D,'观察窗口，非精确剪辑点')
add('6 国会审视','A0228','S056','VIDEO',H,'01:00:00','01:00:30','30','抽帧：委员席，名牌 MR. REED','真实同期声轨存在','VERIFIED_PUBLIC_DOMAIN','YES_AFTER_PERSONALITY_REVIEW',D,'观察窗口')
add('6 国会审视','A0228','S056','VIDEO',H,'01:16:38','01:17:08','30','抽帧：委员席，名牌 MR. WARNER；与 C-SPAN 描述 Kennedy 章节不一致','真实同期声轨存在','VERIFIED_PUBLIC_DOMAIN','YES_AFTER_PERSONALITY_REVIEW',D,'版本差异必须保留')
add('6 国会审视','A0228','S056','VIDEO',H,'01:58:30','01:59:00','30','抽帧：委员席，名牌 MR. BANKS；与 C-SPAN 描述 Britt 章节不一致','真实同期声轨存在','VERIFIED_PUBLIC_DOMAIN','YES_AFTER_PERSONALITY_REVIEW',D,'版本差异必须保留')
add('6 国会审视','A0228','S056','VIDEO',H,'03:00:27','03:01:00','33','抽帧：证人席黄仁勋正在发言，身后有工作人员','真实同期声轨存在','VERIFIED_PUBLIC_DOMAIN','YES_AFTER_PERSONALITY_REVIEW',D,'观察窗口')
add('6 国会审视','A0228','S056','VIDEO',H,'03:10:58','03:11:30','32','抽帧：委员席，名牌 MR. HAGERTY；并非本源版本会议结束','真实同期声轨存在','VERIFIED_PUBLIC_DOMAIN','YES_AFTER_PERSONALITY_REVIEW',D,'版本差异必须保留')
add('6 国会审视','A0228','S056','VIDEO',H,'03:27:10','03:27:22','12','抽帧：委员会会场广角，人员起立/走动，摄影人群；接近文件末尾','真实同期声轨存在','VERIFIED_PUBLIC_DOMAIN','YES_AFTER_PERSONALITY_REVIEW',D,'媒体文件末尾，非精确结束声明')
add('6 国会审视','A0212','S014','VIDEO',C,'00:11:50','03:10:58','11458','未下载、未逐帧观看；仅依据 C-SPAN 页面章节描述','页面未说明音轨细节；未下载','RIGHTS_PENDING','NO','发布者页面元数据','总时长 14389 s 与会议结束位置 11458 s 是不同数值')
add('6 国会审视','A0217','S030','IMAGE','Commons PD photo','','','','已查看：证人席黄仁勋，深色西装、蓝领带、眼镜，双手展开；名牌 MR. JENSEN HUANG；身后有其他人与文件','N/A','VERIFIED_PUBLIC_DOMAIN','YES_AFTER_PERSONALITY_REVIEW',D,'含他人肖像')
add('6 国会审视','A0218','S031','PDF','Commons PD transcript','','','','12-01 闭门问询逐字稿，无室内影像','N/A','VERIFIED_PUBLIC_DOMAIN','YES','本地文件','不得伪造室内画面')
add('6 国会审视','A0219','S032','PDF','Commons PD letter','','','','Wyden/Warren 致 NVIDIA 信函','N/A','VERIFIED_PUBLIC_DOMAIN','YES','本地文件','指控不等于结论')
add('6 国会审视','A0222','S039','IMAGE','AP photo (not downloaded)','','','','仅登记：抵达国会走廊；未打开、未下载','N/A','RIGHTS_PENDING','NO','搜索结果图注','许可草案已写')

# 7 原创隐喻
for i,(obj,desc) in enumerate([
 ('水','餐盘/水池水流：劳动与冷却的视觉对位'),
 ('空椅','会议桌空椅：辞职阶段的象征性实拍'),
 ('硅','合法晶圆/封装实物微距：技术的物质性'),
 ('麦克风','经许可公共会议室麦克风：演讲与回答的同一物件'),
 ('走廊','学校/办公楼公共走廊：空间扩大、人物变小'),
 ('文件','自制公开文件与屏幕反光：制度与个人选择')]):
    add('7 原创隐喻','','PRACTICAL-SHOOT-LIST','SHOT','Self-shot ordinary object','','','',desc,'现场同期声可自录','SELF_SHOT','PENDING_DIRECTOR','清单条目','不得冒充真实历史现场')

# 8 真实环境声音
for aid,title,dur,rights,rel,desc in [
 ('A0206','餐厅环境声','76.251','VERIFIED_PUBLIC_DOMAIN','YES','餐厅/厨房公共环境底，非事件同期声'),
 ('A0205','洗碗机结束嗡鸣','275.827','VERIFIED_PUBLIC_DOMAIN','YES','洗碗机尾段嗡鸣与水声'),
 ('A0209','打字机声','25.898','VERIFIED_LICENSED','YES_WITH_ATTRIBUTION','拟音：单字打字机敲击'),
 ('A0204','打字机终端铃','1.056','VERIFIED_PUBLIC_DOMAIN','YES','拟音：打字机铃声'),
 ('A0208','车站隧道环境声','159.713','VERIFIED_LICENSED','YES_WITH_ATTRIBUTION','公共走廊/隧道替代环境声'),
 ('A0210','Yamaha CK61 氛围音乐','197.754','VERIFIED_PUBLIC_DOMAIN','YES','CC0 音乐床候选，非参考片配乐'),
 ('A0211','Antti Luode drone','184.648','VERIFIED_LICENSED','YES_WITH_ATTRIBUTION','CC BY 3.0 音乐床候选'),
]:
    add('8 真实环境声音',aid,'S034','AUDIO','Commons local file','','',dur,'无画面',desc,rights,rel,D,'全部本地已下载并 ffprobe 实测')

with open(os.path.join(BASE,'MASTER-SELECTS-V2.csv'),'w',encoding='utf-8-sig',newline='') as f:
    w=csv.DictWriter(f,fieldnames=F,extrasaction='ignore'); w.writeheader()
    for r in sel: w.writerow(r)

print('inventory',json.dumps(inventory,ensure_ascii=False))
print('master selects',len(sel))
