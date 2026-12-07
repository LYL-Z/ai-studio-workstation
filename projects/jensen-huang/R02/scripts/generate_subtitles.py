from pathlib import Path
import csv, json

ROOT = Path(r'D:\AI-Studio\projects\jensen-huang\R02')
TL_PATH = ROOT / 'timeline' / 'r02-timeline.json'
OUT = ROOT / 'subtitles'
OUT.mkdir(parents=True, exist_ok=True)
DATA = json.loads(TL_PATH.read_text(encoding='utf-8'))
EVENTS = {e['id']: e for e in DATA['audio_events']}

# Times are record times. Text follows the same AV-02 sound, with ASR errors
# corrected only against the official Warner/Warren transcripts and the
# expanded-window verification already stored in research/asr-expanded.
CUES = [
    dict(id='C001', dx='DX01', start=6.15, end=9.44, speaker='WARNER', label=True,
         en="So if you'll go along with me on that\nand answer my questions quickly, I'd appreciate it.",
         zh='如果你同意这一点，请快速回答我的问题，\n我将不胜感激。'),
    dict(id='C002', dx='DX01', start=9.90, end=12.40, speaker='WARNER', label=True,
         en='You would agree that being CEO,\nthe buck stops with you?',
         zh='你同意作为 CEO，最终责任由你承担吗？'),
    dict(id='C003', dx='DX01', start=14.10, end=17.98, speaker='HUANG', label=True,
         en='I have the guidance and I rely on many people,\nbut ultimately, yes.',
         zh='我得到指导，也依靠许多人，\n但最终，是的。'),
    dict(id='C004', dx='DX02', start=18.24, end=23.54, speaker='HUANG', label=False,
         en='My parents sent me to the United States when I was nine years old\nbecause they believed in the American dream.',
         zh='我九岁时，父母把我送到美国，\n因为他们相信美国梦。'),
    dict(id='C005', dx='DX03', start=24.35, end=27.85, speaker='HUANG', label=False,
         en='I went to middle school in Kentucky,\nwhere I learned English,',
         zh='我在肯塔基州读中学，\n在那里学习英语，'),
    dict(id='C006', dx='DX04', start=29.50, end=33.68, speaker='HUANG', label=False,
         en="and high school in Oregon, where I worked as a busboy\nand dishwasher at Denny's on weekends.",
         zh="在俄勒冈州读高中，周末在 Denny's\n做服务员和洗碗工。"),
    dict(id='C007', dx='DX05', start=35.18, end=37.80, speaker='HUANG', label=False,
         en='I was interested in math and computing\nfrom an early age,',
         zh='我从小就对数学和计算感兴趣，'),
    dict(id='C008', dx='DX06', start=38.20, end=44.90, speaker='HUANG', label=False,
         en='and I studied electrical engineering in school before\nco-founding NVIDIA 33 years ago here in the United States.',
         zh='后来学习电机工程，并于 33 年前\n在美国共同创办 NVIDIA。'),
    dict(id='C009', dx='DX07', start=90.25, end=96.06, speaker='HUANG', label=False,
         en="The U.S. government sets policy,\nand NVIDIA's responsibility is to comply fully.",
         zh='美国政府制定政策，\nNVIDIA 的责任是完全遵守。'),
    dict(id='C010', dx='DX07', start=97.36, end=99.66, speaker='HUANG', label=False,
         en="America's national security comes first.",
         zh='美国的国家安全放在第一位。'),
    dict(id='C011', dx='DX08', start=113.32, end=117.52, speaker='HUANG', label=False,
         en='For over 30 years, I focused NVIDIA on moving technology forward\nand growing the company.',
         zh='三十多年来，我专注于推动 NVIDIA 的技术进步\n和公司发展。'),
    dict(id='C012', dx='DX08', start=117.98, end=121.34, speaker='HUANG', label=False,
         en="I've been devoted to engineering and building\na world-leading technology business,",
         zh='我一直致力于工程，\n打造世界领先的科技企业，'),
    dict(id='C013', dx='DX08', start=121.34, end=126.90, speaker='HUANG', label=False,
         en="and did not see clearly enough until recently\nNVIDIA's place in geopolitics.",
         zh='但直到最近，我才足够清楚地看到\nNVIDIA 在地缘政治中的位置。'),
    dict(id='C014', dx='DX08', start=127.48, end=129.86, speaker='HUANG', label=False,
         en='The company and I see it more clearly now.',
         zh='现在，公司和我都看得更清楚了。'),
    dict(id='C015', dx='DX09', start=130.00, end=135.74, speaker='WARREN', label=True,
         en='So it appears that the President of the United States\nand his Attorney General have gotten to the bottom',
         zh='所以，看起来美国总统和他的司法部长'),
    dict(id='C016', dx='DX09', start=135.74, end=139.78, speaker='WARREN', label=False,
         en="of this matter that you can't seem to get\nto the bottom of in your own company.",
         zh='已经把这件事查清楚了，\n而你却似乎没能查清自己公司里的事。'),
    dict(id='C017', dx='DX09', start=140.36, end=143.78, speaker='WARREN', label=True,
         en="So who's telling the truth — you or Donald Trump?",
         zh='那么，谁在说真话——你还是唐纳德·特朗普？'),
    dict(id='C018', dx='DX09', start=146.26, end=147.66, speaker='HUANG', label=True,
         en='In a statement made by them,',
         zh='那是他们作出的声明，'),
    dict(id='C019', dx='DX09', start=148.38, end=149.78, speaker='HUANG', label=False,
         en='it is their assessment.',
         zh='是他们的评估。'),
    dict(id='C020', dx='DX10', start=150.25, end=153.86, speaker='WARREN', label=True,
         en='Look, this is exactly why\nthe people of the United States believe',
         zh='看，这正是美国人民认为'),
    dict(id='C021', dx='DX10', start=153.86, end=160.14, speaker='WARREN', label=False,
         en='that you and the other tech giants\nshould not be left in charge of writing your own rules',
         zh='你和其他科技巨头不应被允许\n自行制定规则，'),
    dict(id='C022', dx='DX10', start=160.14, end=163.10, speaker='WARREN', label=False,
         en='and investigating yourselves\nwhen things go wrong.',
         zh='也不应在出事后\n自行调查的原因。'),
]

SPEAKER_ZH = {'WARNER': '沃纳', 'WARREN': '沃伦', 'HUANG': '黄仁勋'}
SOURCE = {
    'DX01': 'AV-02 + official Warner transcript',
    'DX09': 'AV-02 + official Warren closing transcript',
    'DX10': 'AV-02 + official Warren closing transcript',
}
URL = {
    'DX01': 'https://www.warner.senate.gov/newsroom/press-releases/warner-questions-nvidia-ceo-jensen-huang-at-senate-banking-committee-hearing/',
    'DX09': 'https://www.banking.senate.gov/newsroom/minority/warren-closing-questions-for-nvidia-ceo-jensen-huang',
    'DX10': 'https://www.banking.senate.gov/newsroom/minority/warren-closing-questions-for-nvidia-ceo-jensen-huang',
}

def text(cue, lang):
    body = cue[lang]
    if cue['label']:
        speaker = cue['speaker'] if lang == 'en' else SPEAKER_ZH[cue['speaker']]
        body = f'{speaker}: {body}'
    return body

def srt_time(t):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f'{h:02d}:{m:02d}:{s:02d},{ms:03d}'

def ass_time(t):
    cs = int(round(t * 100))
    h, cs = divmod(cs, 360000)
    m, cs = divmod(cs, 6000)
    s, cs = divmod(cs, 100)
    return f'{h}:{m:02d}:{s:02d}.{cs:02d}'

def write_srt(lang):
    lines = []
    for i, cue in enumerate(CUES, 1):
        lines += [str(i), f"{srt_time(cue['start'])} --> {srt_time(cue['end'])}", text(cue, lang), '']
    path = OUT / f'JENSEN-HUANG-R02-{lang.upper()}.srt'
    path.write_text('\n'.join(lines), encoding='utf-8-sig')

def write_ass(lang):
    font = 'Arial' if lang == 'en' else 'Microsoft YaHei'
    header = f'''[Script Info]
Title: JENSEN HUANG R02 {lang.upper()}
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
ScaledBorderAndShadow: yes
YCbCr Matrix: TV.709

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Dialogue,{font},44,&H00FFFFFF,&H00FFFFFF,&H00101010,&H00101010,0,0,0,0,100,100,0,0,1,1.6,0,2,110,110,28,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
    rows = []
    for cue in CUES:
        body = text(cue, lang).replace('\n', r'\N')
        rows.append(f"Dialogue: 0,{ass_time(cue['start'])},{ass_time(cue['end'])},Dialogue,{cue['speaker']},0,0,0,,{body}")
    path = OUT / f'JENSEN-HUANG-R02-{lang.upper()}.ass'
    path.write_text(header + '\n'.join(rows) + '\n', encoding='utf-8-sig')

# Validation: ordered cues, no overlaps, and every cue remains inside its DX event.
previous = None
for cue in CUES:
    assert cue['id'] not in (previous or '')
    assert cue['end'] > cue['start'], cue['id']
    event = EVENTS[cue['dx']]
    assert cue['start'] >= event['start'] - 1e-6, (cue['id'], 'before DX')
    assert cue['end'] <= event['start'] + event['duration'] + 1e-6, (cue['id'], 'after DX')
    if previous:
        assert cue['start'] >= previous['end'] - 1e-6, (previous['id'], cue['id'], 'overlap')
    previous = cue

DATA['subtitle_events'] = CUES
DATA['meta']['subtitle_version'] = 'TIMING-R2 / official-transcript-corrected / 22 cues'
TL_PATH.write_text(json.dumps(DATA, ensure_ascii=False, indent=2), encoding='utf-8')
for lang in ('en', 'zh'):
    write_srt(lang)
    write_ass(lang)

with (ROOT / 'SUBTITLE-EVIDENCE.csv').open('w', encoding='utf-8-sig', newline='') as f:
    fields = ['cue_id', 'dx_event', 'record_in', 'record_out', 'speaker', 'english', 'chinese',
              'source_in_av02_seconds', 'evidence', 'official_url']
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader()
    for cue in CUES:
        event = EVENTS[cue['dx']]
        w.writerow({
            'cue_id': cue['id'], 'dx_event': cue['dx'],
            'record_in': f"{cue['start']:.3f}", 'record_out': f"{cue['end']:.3f}",
            'speaker': cue['speaker'], 'english': cue['en'], 'chinese': cue['zh'],
            'source_in_av02_seconds': f"{event['source_in'] + cue['start'] - event['start']:.3f}",
            'evidence': SOURCE.get(cue['dx'], 'AV-02 + expanded-window faster-whisper ASR'),
            'official_url': URL.get(cue['dx'], ''),
        })

report = {
    'valid': True, 'cue_count': len(CUES), 'languages': ['en', 'zh'],
    'first_cue': CUES[0]['start'], 'last_cue_end': CUES[-1]['end'],
    'timeline_revision': DATA['meta']['revision'],
    'checks': ['ordered', 'non_overlapping', 'inside_linked_DX_event', 'SRT_and_ASS_generated'],
    'verbatim_corrections': {
        'opening': 'many people / but ultimately, yes',
        'closing_question': 'you or Donald Trump?',
        'closing_answer': 'In a statement made by them, it is their assessment.',
        'early_cofounding': 'here in the United States',
        'final_rules': 'Look, this is exactly why ...; next sentence excluded',
    },
}
(ROOT / 'research' / 'subtitle-validation.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps(report, ensure_ascii=False, indent=2))
