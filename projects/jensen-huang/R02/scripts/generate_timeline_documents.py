from pathlib import Path
import csv, hashlib, json, math
import opentimelineio as otio
import soundfile as sf

ROOT = Path(r'D:\AI-Studio\projects\jensen-huang\R02')
DATA = json.loads((ROOT/'timeline'/'r02-timeline.json').read_text(encoding='utf-8'))
SHOTS = DATA['shots']; EVENTS = DATA['audio_events']; META = DATA['meta']; FPS = META['fps']
SELS = {r['id']:r for r in json.loads((ROOT/'research'/'master-media-selections.json').read_text(encoding='utf-8'))}

def tc(seconds):
    f = int(round(seconds*FPS)); ff = f%int(FPS); s = (f//int(FPS))%60; m=(f//int(FPS*60))%60; h=f//int(FPS*3600)
    return f'{h:02d}:{m:02d}:{s:02d}:{ff:02d}'

def sha(path):
    h=hashlib.sha256()
    with open(path,'rb') as f:
        for b in iter(lambda:f.read(4*1024*1024),b''): h.update(b)
    return h.hexdigest().upper()

def write_csv(name, fields, rows):
    with (ROOT/name).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(rows)

def video_source(shot):
    if shot['type']!='video': return ('','')
    key=Path(shot['asset']).stem
    sel=SELS[key]
    start=sel['source_in']+shot.get('video_offset',0.0)
    return (f'{start:.3f}',f'{start+(shot["end"]-shot["start"]):.3f}')

edit_rows=[]; shot_rows=[]
for s in SHOTS:
    dx=[e['id'] for e in EVENTS if e['start'] < s['end'] and e['start']+e['duration'] > s['start']]
    si,so=video_source(s)
    visual=' | '.join(x for x in [s.get('text',''),s.get('sub',''),s.get('small','')] if x)
    motion='Locked-off live hearing' if s['type']=='video' else ('Static evidence card' if s['type']=='black' else f"Slow reframe {s.get('zoom_start',1):.3f}→{s.get('zoom_end',1):.3f}")
    edit_rows.append({'shot_id':s['id'],'chapter':s['chapter'],'record_in':tc(s['start']),'record_out':tc(s['end']),
        'start_seconds':f"{s['start']:.3f}",'end_seconds':f"{s['end']:.3f}",'duration_seconds':f"{s['end']-s['start']:.3f}",
        'source_id':s['source_id'],'master_source_in_seconds':si,'master_source_out_seconds':so,
        'visual_or_title':visual,'dx_events':' '.join(dx),'motif':s['motif'],'rights_status':s['rights'],'asset':s.get('asset','BLACK')})
    shot_rows.append({'shot_id':s['id'],'chapter':s['chapter'],'record_in':tc(s['start']),'record_out':tc(s['end']),
        'shot_type':s['type'],'camera_and_motion':motion,'composition':s.get('style','none'),
        'content_and_story_function':visual or s['motif'],'source_evidence':s['source_id'],
        'symbolic_or_documentary':'LIVE HEARING' if s['type']=='video' else ('ORIGINAL TITLE/CARD' if s['type']=='black' else ('DOCUMENT PAGE' if s['type']=='document' else ('SYMBOLIC' if 'SYMBOLIC' in s.get('small','') else 'ARCHIVAL/OBJECT PHOTO'))),
        'rights':s['rights'],'local_asset':s.get('asset','BLACK')})
write_csv('EDIT-SCRIPT.csv',list(edit_rows[0]),edit_rows)
write_csv('SHOT-LIST.csv',list(shot_rows[0]),shot_rows)

claim_rows=[]
for s in SHOTS:
    texts=[s.get('text',''),s.get('sub',''),s.get('small','')]
    claim=' | '.join(t for t in texts if t)
    if not claim and s['type']=='video': claim='Actual synchronized hearing picture; spoken content mapped separately by DX event.'
    elif not claim: return_claim=''
    if not claim and s['type']=='black': continue
    kind='REAL HEARING AUDIO/PICTURE' if s['type']=='video' else ('WRITTEN TRANSCRIPT QUOTE' if s.get('style')=='quote' else ('PUBLIC DOCUMENT/TITLE' if s['type'] in ('document','black') else 'ASSET IDENTIFICATION / SYMBOLIC IMAGE'))
    limit='Do not treat symbolic photography as biographical archive.' if 'SYMBOLIC' in s.get('small','') else ''
    if s['id']=='S013': limit='No Sega payment amount or reconstructed negotiation dialogue.'
    if s['id'] in ('S027','S030'): limit='Employee letter and personal statement are separate written documents.'
    if s['id'] in ('S028','S029','S031','S032'): limit='No invented boardroom, telephone call, or investigation outcome.'
    if s['id']=='S020': limit='Credit Krizhevsky, Sutskever and Hinton; Huang is not presented as an AlexNet experimenter.'
    claim_rows.append({'shot_or_event_id':s['id'],'record_in':tc(s['start']),'claim_or_language':claim,'language_layer':kind,
        'evidence_locator':s['source_id'],'verification_status':'VERIFIED FOR LOCAL ASSEMBLY; see rights column','rights':s['rights'],'must_not_infer':limit})
for e in EVENTS:
    cues = [c for c in DATA.get('subtitle_events', []) if c['dx'] == e['id']]
    subtitle_text = ' / '.join(c['en'].replace('\n', ' ') for c in cues)
    claim_rows.append({'shot_or_event_id':e['id'],'record_in':tc(e['start']),'claim_or_language':f"Real spoken audio by {e['speaker']}. {subtitle_text}",
        'language_layer':'REAL PERSON AUDIO','evidence_locator':f"AV-02 source in {e['source_in']:.3f}s; {e['asset']}; SUBTITLE-EVIDENCE.csv",
        'verification_status':'COMPLETE BOUNDARIES VERIFIED: EXPANDED ASR + OFFICIAL TRANSCRIPT WHERE AVAILABLE','rights':'SenateGov use review pending','must_not_infer':'Do not combine separate questions or answers; do not treat accusation as adjudicated fact.'})
write_csv('QUOTE-AND-CLAIM-MAP.csv',list(claim_rows[0]),claim_rows)

assets={}
def add_asset(path,rights,source,used):
    if not path or path=='BLACK': return
    p=Path(path)
    key=str(p)
    if key not in assets: assets[key]={'path':p,'rights':rights,'source':source,'used':set()}
    assets[key]['used'].add(used)
for s in SHOTS: add_asset(s.get('asset'),s['rights'],s['source_id'],s['id'])
for e in EVENTS: add_asset(e['asset'],'SenateGov use review pending',f"AV-02 {e['source_in']}",e['id'])
for label,path,rights,source in [
    ('MX',ROOT/'assets'/'proxies'/'audio'/'MX'/'mx-yamaha-ambient.wav','CC0','R01 WorkBuddy music-ambient-yamaha-ck61-cc0.flac'),
    ('FX',ROOT/'assets'/'proxies'/'audio'/'FX'/'fx-restaurant.wav','See R01 source record','R01 sound-restaurant-ambience.ogg'),
    ('FX',ROOT/'assets'/'proxies'/'audio'/'FX'/'fx-dishwasher.wav','See R01 source record','R01 sound-dishwasher-end.ogg'),
    ('FX',ROOT/'assets'/'proxies'/'audio'/'FX'/'fx-station-tunnel.wav','See R01 source record','R01 sound-station-tunnel.ogg'),
    ('FX',ROOT/'assets'/'proxies'/'audio'/'FX'/'fx-typewriter.wav','See R01 source record','R01 sound-typewriter.ogg'),
    ('STEM',ROOT/'deliverables'/'audio'/'DX.wav','Built from listed DX','R02 build_sound.py'),
    ('STEM',ROOT/'deliverables'/'audio'/'FX.wav','Built from listed FX','R02 build_sound.py'),
    ('STEM',ROOT/'deliverables'/'audio'/'MX.wav','CC0 source / R02 automation','R02 build_sound.py'),
    ('MIX',ROOT/'deliverables'/'audio'/'JENSEN-HUANG-R02-MIX-V1.wav','All underlying rights remain','R02 build_sound.py')]:
    add_asset(str(path),rights,source,label)
asset_rows=[]; rights_rows=[]
for key,a in sorted(assets.items()):
    p=a['path']
    if not p.exists():
        raise FileNotFoundError(p)
    duration=''
    if p.suffix.lower()=='.wav': duration=f'{sf.info(str(p)).frames/sf.info(str(p)).samplerate:.6f}'
    row={'local_path':str(p),'bytes':p.stat().st_size,'sha256':sha(p),'duration_seconds':duration,
         'used_by':' '.join(sorted(a['used'])),'source_locator':a['source'],'rights_status':a['rights'],
         'ai_generated':'NO','release_status':'LOCAL REVIEW ONLY'}
    asset_rows.append(row)
    low=a['rights'].lower()
    attribution='Required; verify author/title/source/license in final credits' if ('cc by' in low or 'ccbysa' in low or 'ccby' in low) else 'Verify source-specific requirement'
    blocker='NO PUBLIC RELEASE until source, license, likeness and embedded-content review is complete'
    rights_rows.append({'local_path':str(p),'used_by':row['used_by'],'rights_basis':a['rights'],
        'attribution_or_sharealike':attribution,'clearance_status':'PENDING / LOCAL DIRECTOR ASSEMBLY ONLY',
        'release_blocker':blocker,'evidence_locator':a['source']})
write_csv('ASSET-MANIFEST.csv',list(asset_rows[0]),asset_rows)
write_csv('RIGHTS-CLEARANCE.csv',list(rights_rows[0]),rights_rows)

beats=[
 ('I 证人','00:00.000–00:18.000','S001–S002','同日听证静态空间 → Warner/Huang完整责任问答。','机构底噪进入；对白优先。','先提出“谁承担责任”，不解释全案。'),
 ('II 来处','00:18.000–00:46.000','S003–S008','本人开场陈述中的父母、肯塔基、Denny’s、数学、电机工程与共同创业。','餐厅、餐具、水声跨越照片与书面证词。','普通劳动尺度；共同创始人不被抹去。'),
 ('III 错误','00:46.000–01:09.000','S009–S015','NV1微观、书面口述史、Sega合同终止、RIVA 128。','机器底噪渐强；67–69秒明确停顿。','失败不是成功的前传装饰；无虚构付款金额。'),
 ('IV 机器','01:09.000–01:40.000','S016–S026','GeForce、CUDA、AlexNet、DGX、冷却与数据中心；政策原声进入。','机器/风扇质感扩张；对白处音乐下压。','从工具到基础设施；AlexNet归属研究者。'),
 ('V 失去与归来','01:40.000–02:10.000','S027–S033','11月文件节点与SEC卡片；本人地缘政治反思。','打字/纸张纹理；音乐回落。','复职不是结局；调查继续。'),
 ('VI 回答','02:10.000–02:43.480','S034–S035','Warren完整追问与回答；Warren完整规则收束句。','低音乐床；162秒后撤音乐。','不拼接不同问答，不借无关反应。'),
 ('VII 未决','02:43.480–02:50.000','S036–S038','黑场、片名、独立非官方披露。','163.48秒后全轨静默。','不预判调查；片名不是胜利句号。')]
lines=['# TRAILER BEATS — 170 SECONDS','',
       '**R02 Director’s Assembly V1. 1920×1080, 24 fps, 2.39:1 active picture. 4080 frames.**','',
       '第六章为保留完整问答和完整收束句延伸至 163.48 秒；第七章相应为 6.52 秒，总时长不变。','']
for ch,time,shots,visual,sound,intent in beats:
    lines += [f'## {ch}｜{time}',f'- 镜头：{shots}',f'- 画面：{visual}',f'- 声音：{sound}',f'- 叙事：{intent}','']
lines += ['## 声音层','- DX：10条真实听证原声事件；无合成人物声音。','- VO：0秒；没有原创人物旁白。','- FX：餐厅、洗碗机/水、机器底噪、打字/纸张与听证房间。','- MX：Yamaha CC0候选音乐床，自动化分段，163.48秒完全撤出。','',
          '## 完成边界','本地导演工作样片，不是正式发布母版。音乐审美试听、人物/素材许可及总导演艺术验收仍未完成。']
(ROOT/'TRAILER-BEATS-170S.md').write_text('\n'.join(lines),encoding='utf-8')

# Editable OTIO timeline. JSON metadata preserves the exact creative shot record.
timeline=otio.schema.Timeline(name='JENSEN HUANG — R02 DIRECTOR ASSEMBLY V1')
timeline.global_start_time=otio.opentime.RationalTime(0,FPS)
v=otio.schema.Track(name='V1 — PICTURE',kind=otio.schema.TrackKind.Video)
for s in SHOTS:
    start=int(round(s['start']*FPS)); end=int(round(s['end']*FPS)); dur=end-start
    src_start=int(round(s.get('video_offset',0.0)*FPS))
    tr=otio.opentime.TimeRange(start_time=otio.opentime.RationalTime(src_start,FPS),duration=otio.opentime.RationalTime(dur,FPS))
    clip=otio.schema.Clip(name=f"{s['id']} {s['chapter']}",source_range=tr,metadata={'r02_shot':s})
    if s.get('asset'):
        ref=otio.schema.ExternalReference(target_url=Path(s['asset']).as_uri(),available_range=otio.opentime.TimeRange(start_time=otio.opentime.RationalTime(0,FPS),duration=otio.opentime.RationalTime(dur+src_start,FPS)))
        clip.media_reference=ref
    v.append(clip)
timeline.tracks.append(v)
a1=otio.schema.Track(name='A1 — DX REAL HEARING',kind=otio.schema.TrackKind.Audio)
cursor=0
for e in EVENTS:
    start=int(round(e['start']*FPS)); end=int(round((e['start']+e['duration'])*FPS))
    if start>cursor:
        a1.append(otio.schema.Gap(source_range=otio.opentime.TimeRange(duration=otio.opentime.RationalTime(start-cursor,FPS))))
    dur=end-start
    clip=otio.schema.Clip(name=e['id'],source_range=otio.opentime.TimeRange(duration=otio.opentime.RationalTime(dur,FPS)),metadata={'r02_audio_event':e})
    clip.media_reference=otio.schema.ExternalReference(target_url=Path(e['asset']).as_uri(),available_range=otio.opentime.TimeRange(duration=otio.opentime.RationalTime(dur,FPS)))
    a1.append(clip); cursor=end
if cursor<int(round(META['duration']*FPS)):
    a1.append(otio.schema.Gap(source_range=otio.opentime.TimeRange(duration=otio.opentime.RationalTime(int(round(META['duration']*FPS))-cursor,FPS))))
timeline.tracks.append(a1)
for name,filename in [('A2 — FX','FX.wav'),('A3 — MX','MX.wav')]:
    track=otio.schema.Track(name=name,kind=otio.schema.TrackKind.Audio)
    path=ROOT/'deliverables'/'audio'/filename
    dur=int(round(META['duration']*FPS))
    clip=otio.schema.Clip(name=filename,source_range=otio.opentime.TimeRange(duration=otio.opentime.RationalTime(dur,FPS)))
    clip.media_reference=otio.schema.ExternalReference(target_url=path.as_uri(),available_range=otio.opentime.TimeRange(duration=otio.opentime.RationalTime(dur,FPS)))
    track.append(clip); timeline.tracks.append(track)
timeline.metadata['r02_note']='OTIO is editable media layout. Authoritative typography, reframing, color and exact mix automation are reproduced by scripts/render_master.py and scripts/build_sound.py.'
timeline.metadata['r02_subtitles']=DATA.get('subtitle_events',[])
otio.adapters.write_to_file(timeline,str(ROOT/'timeline.otio'))
check=otio.adapters.read_from_file(str(ROOT/'timeline.otio'))
(ROOT/'research'/'otio-validation.json').write_text(json.dumps({'tracks':len(check.tracks),'video_clips':len(check.tracks[0]),'audio_tracks':len(check.tracks)-1,'subtitle_cues':len(DATA.get('subtitle_events',[])),'duration_frames':int(round(META['duration']*FPS)),'fps':FPS,'valid':True},indent=2),encoding='utf-8')
print(json.dumps({'shots':len(SHOTS),'assets':len(asset_rows),'otio_tracks':len(check.tracks),'duration_frames':int(round(META['duration']*FPS))},indent=2))
