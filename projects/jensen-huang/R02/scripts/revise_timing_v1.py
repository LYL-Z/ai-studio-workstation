from pathlib import Path
import json, copy
ROOT=Path(r'D:\AI-Studio\projects\jensen-huang\R02')
P=ROOT/'timeline'/'r02-timeline.json'
d=json.loads(P.read_text(encoding='utf-8'))
before=copy.deepcopy(d)
shots={s['id']:s for s in d['shots']}
changes={
'S001':{'start':0.0,'end':5.92},'S002':{'start':5.92,'end':18.0},
'S003':{'start':18.0,'end':20.3},'S004':{'start':20.3,'end':24.5},
'S005':{'start':24.5,'end':29.0},'S006':{'start':29.0,'end':35.0},
'S007':{'start':35.0,'end':38.0},'S008':{'start':38.0,'end':46.0,'asset':str(ROOT.parent/'R01'/'02-workbuddy'/'originals'/'2026-12-03_senate-testimony-photo.jpg'),'zoom_start':1.35,'zoom_end':1.45,'focus_x':0.56,'focus_y':0.35},
'S009':{'start':46.0,'end':48.5},'S010':{'start':48.5,'end':52.5},
'S011':{'start':52.5,'end':56.5},'S012':{'start':56.5,'end':60.5},
'S013':{'start':60.5,'end':64.0},'S014':{'start':64.0,'end':67.5},'S015':{'start':67.5,'end':69.0},
'S031':{'end':113.30},'S032':{'start':113.30},'S033':{'video_offset':2.70},
'S034':{'end':150.0,'source_id':'AV-02 03:19:04.15–03:19:24.13'},
'S035':{'start':150.0,'source_id':'AV-02 03:21:50.07–03:22:03.50'},
'S002':{'start':5.92,'end':18.0,'source_id':'AV-02 01:11:45.55–01:11:57.63'},
'S003':{'start':18.0,'end':20.3,'source_id':'AV-02 00:28:42.45–00:28:48.25'},
'S026':{'video_offset':7.20,'source_id':'AV-02 00:30:39.35–00:30:49.30'},
'S033':{'video_offset':2.70,'source_id':'AV-02 00:34:41.45–00:34:58.15'},
}
for sid,vals in changes.items(): shots[sid].update(vals)
audio={
'DX01':{'start':5.92,'duration':12.08,'source_in':4305.55},
'DX02':{'start':18.0,'duration':5.80,'source_in':1722.45},
'DX03':{'start':24.05,'duration':3.97,'source_in':1728.95},
'DX04':{'start':29.50,'duration':4.50,'source_in':1734.95},
'DX05':{'start':35.0,'duration':2.94,'source_in':1740.30},
'DX06':{'start':38.20,'duration':6.90,'source_in':1744.15},
'DX07':{'start':90.0,'duration':9.95,'source_in':1839.35},
'DX08':{'start':113.30,'duration':16.70,'source_in':2081.45},
'DX09':{'start':130.0,'duration':19.98,'source_in':11944.15},
'DX10':{'start':150.0,'duration':13.13,'source_in':12110.07},
}
for e in d['audio_events']: e.update(audio[e['id']])
d['meta']['revision']='TIMING-R3: final complete DX boundaries plus S008 high-resolution same-hearing photograph and restrained reframing'
P.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
out=ROOT/'research'/'revisions'; out.mkdir(exist_ok=True)
(out/'timing-revision-3.json').write_text(json.dumps({'before':before,'after':d},ensure_ascii=False,indent=2),encoding='utf-8')
# Integrity checks.
assert abs(d['shots'][-1]['end']-170.0)<1e-9
for a,b in zip(d['shots'],d['shots'][1:]): assert abs(a['end']-b['start'])<1e-6,(a['id'],b['id'])
assert sum(round(s['end']*24)-round(s['start']*24) for s in d['shots'])==4080
print('TIMING R3 OK: 38 shots, 4080 frames, complete DX boundaries, S008 visual fix')
