from pathlib import Path
import csv, json, subprocess
import numpy as np

ROOT = Path(r'D:\AI-Studio\projects\jensen-huang\R02')
MASTER = ROOT / 'deliverables' / 'JENSEN-HUANG-R02-DIRECTORS-ASSEMBLY-V1.mp4'
SR = 48000
raw = subprocess.check_output(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-i', str(MASTER),
                               '-map', '0:a:0', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'])
interleaved = np.frombuffer(raw, dtype='<f4')
x = interleaved.reshape(-1, 2)
seconds = len(x) / SR
chapters = [('I 证人', 0, 18), ('II 来处', 18, 46), ('III 错误', 46, 69),
            ('IV 机器', 69, 100), ('V 失去与归来', 100, 130),
            ('VI 回答', 130, 163.48), ('VII 未决', 163.48, 170)]

def db(v):
    return round(20 * np.log10(max(float(v), 1e-12)), 3)

report = {'source': str(MASTER), 'decoded_seconds': seconds, 'sample_rate': SR,
          'decoded_peak_dbfs': db(np.max(np.abs(x))),
          'samples_at_or_above_full_scale': int(np.count_nonzero(np.abs(x) >= 1.0)),
          'samples_at_or_above_minus_0_0008_dbfs': int(np.count_nonzero(np.abs(x) >= 0.9999)),
          'chapters': []}
for name, start, end in chapters:
    seg = x[int(round(start * SR)):int(round(end * SR))]
    report['chapters'].append({'chapter': name, 'start': start, 'end': end,
                               'rms_dbfs': db(np.sqrt(np.mean(seg * seg))),
                               'peak_dbfs': db(np.max(np.abs(seg)))})
tail = x[int(round(163.48 * SR)):]
report['planned_silence'] = {'start': 163.48, 'end': 170.0, 'rms_dbfs': db(np.sqrt(np.mean(tail * tail))),
                             'peak_dbfs': db(np.max(np.abs(tail))),
                             'expected': 'Near digital silence after AAC decode; small codec noise is acceptable.'}
report['note'] = 'RMS is an editorial envelope diagnostic, not integrated LUFS. Final loudness and true peak are in TECHNICAL-QC.json.'
(ROOT / 'research' / 'final-audio-envelope.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
with (ROOT / 'qc' / 'final-audio-envelope.csv').open('w', encoding='utf-8-sig', newline='') as f:
    w = csv.writer(f)
    w.writerow(['second', 'rms_dbfs', 'peak_dbfs'])
    for sec in range(170):
        seg = x[sec * SR:min((sec + 1) * SR, len(x))]
        w.writerow([sec, db(np.sqrt(np.mean(seg * seg))), db(np.max(np.abs(seg)))])
print(json.dumps(report, ensure_ascii=False, indent=2))
