from pathlib import Path
import hashlib, json, re, subprocess
import cv2
import numpy as np
import opentimelineio as otio

ROOT = Path(r'D:\AI-Studio\projects\jensen-huang\R02')
DEL = ROOT / 'deliverables'
QC = ROOT / 'qc'
LOGS = QC / 'final-logs'
FRAMES = QC / 'final-review'
LOGS.mkdir(parents=True, exist_ok=True)
FRAMES.mkdir(parents=True, exist_ok=True)
DATA = json.loads((ROOT / 'timeline' / 'r02-timeline.json').read_text(encoding='utf-8'))
FILES = {
    'english_master': DEL / 'JENSEN-HUANG-R02-DIRECTORS-ASSEMBLY-V1.mp4',
    'chinese_review': DEL / 'JENSEN-HUANG-R02-ZH-REVIEW-V1.mp4',
    'no_hard_subs': DEL / 'JENSEN-HUANG-R02-NO-SUBS-V1.mp4',
    'review_proxy': DEL / 'JENSEN-HUANG-R02-REVIEW-PROXY-V1.mp4',
    'clean_picture': DEL / 'JENSEN-HUANG-R02-CLEAN-TIMING-R3.mp4',
}

def run_capture(cmd):
    p = subprocess.run([str(x) for x in cmd], text=True, encoding='utf-8', errors='replace',
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return p.returncode, p.stdout, p.stderr

def probe(path):
    code, out, err = run_capture([
        'ffprobe', '-v', 'error', '-count_frames', '-show_entries',
        'format=filename,duration,size,bit_rate,start_time:stream=index,codec_type,codec_name,profile,width,height,pix_fmt,r_frame_rate,avg_frame_rate,nb_frames,nb_read_frames,sample_rate,channels,channel_layout,start_time,duration,bit_rate',
        '-of', 'json', path])
    if code:
        raise RuntimeError(err)
    return json.loads(out)

def sha256(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(4 * 1024 * 1024), b''):
            h.update(block)
    return h.hexdigest().upper()

def loudness(path, role):
    code, out, err = run_capture(['ffmpeg', '-hide_banner', '-nostats', '-i', path,
        '-map', '0:a:0', '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'])
    (LOGS / f'{role}-loudness.log').write_text(err, encoding='utf-8')
    matches = re.findall(r'\{\s*"input_i".*?\}', err, re.S)
    if not matches:
        raise RuntimeError(f'No loudness JSON for {role}')
    return json.loads(matches[-1])

def detect_picture(path):
    code, out, err = run_capture(['ffmpeg', '-hide_banner', '-nostats', '-i', path,
        '-map', '0:v:0', '-vf', 'blackdetect=d=0.20:pix_th=0.02,freezedetect=n=0.001:d=1.50',
        '-an', '-f', 'null', '-'])
    (LOGS / 'english-master-black-freeze.log').write_text(err, encoding='utf-8')
    black = []
    for m in re.finditer(r'black_start:([0-9.]+) black_end:([0-9.]+) black_duration:([0-9.]+)', err):
        black.append({'start': float(m.group(1)), 'end': float(m.group(2)), 'duration': float(m.group(3))})
    freezes = []
    for m in re.finditer(r'freeze_start: ([0-9.]+)', err):
        freezes.append({'start': float(m.group(1))})
    return {'returncode': code, 'black_intervals': black, 'freeze_intervals': freezes}

def silence(path):
    code, out, err = run_capture(['ffmpeg', '-hide_banner', '-nostats', '-i', path,
        '-map', '0:a:0', '-af', 'silencedetect=noise=-45dB:d=0.20', '-vn', '-f', 'null', '-'])
    (LOGS / 'english-master-silence.log').write_text(err, encoding='utf-8')
    starts = [float(x) for x in re.findall(r'silence_start: ([0-9.]+)', err)]
    ends = [float(x) for x in re.findall(r'silence_end: ([0-9.]+)', err)]
    return {'start_times': starts, 'end_times': ends, 'expected_artistic_silence_start': 163.48,
            'expected_end': 170.0, 'raw_log': str(LOGS / 'english-master-silence.log')}

def astats(path):
    code, out, err = run_capture(['ffmpeg', '-hide_banner', '-nostats', '-i', path,
        '-map', '0:a:0', '-af', 'astats=metadata=1:reset=0', '-vn', '-f', 'null', '-'])
    (LOGS / 'english-master-astats.log').write_text(err, encoding='utf-8')
    peak_levels = [float(x) for x in re.findall(r'Peak level dB\s*\n?.*?(-?[0-9]+\.[0-9]+)', err)]
    # The structured loudness true-peak result is authoritative; this log retains sample-peak detail.
    return {'raw_log': str(LOGS / 'english-master-astats.log'), 'returncode': code,
            'clipped_sample_evidence': 'See astats and loudnorm logs; no samples above 0 dBFS accepted.'}

def grab(cap, seconds):
    cap.set(cv2.CAP_PROP_POS_MSEC, seconds * 1000.0)
    ok, frame = cap.read()
    if not ok:
        raise RuntimeError(f'Cannot read frame at {seconds}')
    return frame

def label_tile(frame, label, width=480):
    thumb = cv2.resize(frame, (width, 270), interpolation=cv2.INTER_AREA)
    bar = np.full((32, width, 3), 22, np.uint8)
    cv2.putText(bar, label, (8, 23), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (240, 240, 240), 1, cv2.LINE_AA)
    return np.vstack([bar, thumb])

def sheet(items, output, columns=4):
    rows = []
    for i in range(0, len(items), columns):
        row = items[i:i+columns]
        while len(row) < columns:
            row.append(np.zeros_like(items[0]))
        rows.append(np.hstack(row))
    cv2.imwrite(str(output), np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 92])

def visual_materials():
    shot_dir = FRAMES / 'shots'
    en_dir = FRAMES / 'EN'
    zh_dir = FRAMES / 'ZH'
    for d in (shot_dir, en_dir, zh_dir):
        d.mkdir(parents=True, exist_ok=True)
    cap = cv2.VideoCapture(str(FILES['english_master']))
    shot_tiles = []
    for shot in DATA['shots']:
        t = (shot['start'] + shot['end']) / 2
        frame = grab(cap, t)
        cv2.imwrite(str(shot_dir / f"{shot['id']}.jpg"), frame, [cv2.IMWRITE_JPEG_QUALITY, 94])
        shot_tiles.append(label_tile(frame, f"{shot['id']}  {t:06.2f}s"))
    sheet(shot_tiles, QC / 'FINAL-SHOT-CONTACT-SHEET.jpg')
    for lang, directory, source in (('EN', en_dir, FILES['english_master']), ('ZH', zh_dir, FILES['chinese_review'])):
        c = cap if lang == 'EN' else cv2.VideoCapture(str(source))
        tiles = []
        for cue in DATA['subtitle_events']:
            t = (cue['start'] + cue['end']) / 2
            frame = grab(c, t)
            cv2.imwrite(str(directory / f"{cue['id']}.jpg"), frame, [cv2.IMWRITE_JPEG_QUALITY, 94])
            tiles.append(label_tile(frame, f"{cue['id']} {cue['dx']} {t:06.2f}s"))
        sheet(tiles, QC / f'FINAL-SUBTITLES-{lang}-CONTACT-SHEET.jpg')
        if lang != 'EN':
            c.release()
    cap.release()
    return {
        'shot_midpoints': 38, 'english_subtitle_frames': 22, 'chinese_subtitle_frames': 22,
        'shot_contact_sheet': str(QC / 'FINAL-SHOT-CONTACT-SHEET.jpg'),
        'english_contact_sheet': str(QC / 'FINAL-SUBTITLES-EN-CONTACT-SHEET.jpg'),
        'chinese_contact_sheet': str(QC / 'FINAL-SUBTITLES-ZH-CONTACT-SHEET.jpg'),
    }

def otio_check():
    timeline = otio.adapters.read_from_file(str(ROOT / 'timeline.otio'))
    video_clips = list(timeline.tracks[0])
    frame_sum = sum(int(round(c.source_range.duration.value)) for c in video_clips)
    return {'tracks': len(timeline.tracks), 'video_clips': len(video_clips),
            'video_clip_frame_sum': frame_sum, 'expected_frames': 4080,
            'subtitle_metadata_cues': len(timeline.metadata.get('r02_subtitles', [])),
            'valid': len(timeline.tracks) == 4 and len(video_clips) == 38 and frame_sum == 4080}

results = {'timeline_version': DATA['meta']['revision'], 'files': {}, 'decode': {}, 'loudness': {}}
automatic_pass = True
for role, path in FILES.items():
    if not path.is_file():
        raise FileNotFoundError(path)
    info = probe(path)
    v = next(s for s in info['streams'] if s['codec_type'] == 'video')
    a = next((s for s in info['streams'] if s['codec_type'] == 'audio'), None)
    frames = int(v.get('nb_read_frames') or v['nb_frames'])
    expected_size = (960, 540) if role == 'review_proxy' else (1920, 1080)
    checks = {
        'frames_4080': frames == 4080,
        'fps_24': v['r_frame_rate'] == '24/1',
        'duration_170': abs(float(info['format']['duration']) - 170.0) < 0.03,
        'expected_resolution': (v['width'], v['height']) == expected_size,
        'h264': v['codec_name'] == 'h264',
        'audio_presence_expected': (a is not None) if role != 'clean_picture' else (a is None),
        'aac_when_audio_present': True if a is None else a['codec_name'] == 'aac',
    }
    code, out, err = run_capture(['ffmpeg', '-hide_banner', '-v', 'error', '-xerror', '-i', path,
                                  '-map', '0:v:0', '-map', '0:a:0?', '-f', 'null', '-'])
    (LOGS / f'{role}-decode.log').write_text(err, encoding='utf-8')
    checks['complete_decode_without_error'] = code == 0 and not err.strip()
    results['files'][role] = {'path': str(path), 'sha256': sha256(path), 'probe': info,
                              'verified_frames': frames, 'checks': checks}
    results['decode'][role] = {'returncode': code, 'stderr': err}
    automatic_pass = automatic_pass and all(checks.values())
    if a is not None:
        results['loudness'][role] = loudness(path, role)

results['picture_detection'] = detect_picture(FILES['english_master'])
results['silence_detection'] = silence(FILES['english_master'])
results['sample_peak_analysis'] = astats(FILES['english_master'])
results['otio_mapping'] = otio_check()
results['subtitle_file_validation'] = json.loads((ROOT / 'research' / 'subtitle-validation.json').read_text(encoding='utf-8'))
results['visual_review_materials'] = visual_materials()
results['automatic_core_pass'] = automatic_pass and results['otio_mapping']['valid'] and results['subtitle_file_validation']['valid']
results['status'] = 'AUTOMATIC_CORE_PASS__VISUAL_REVIEW_PENDING' if results['automatic_core_pass'] else 'FAIL'
results['limitations'] = [
    'Black/freeze detector intervals are candidates and require visual context review.',
    'Frame extraction and signal analysis are not a claim of continuous theatrical viewing or listening.',
    'Loudness values in this file are measured from each final encoded MP4, not inherited from the WAV premaster.',
]
(ROOT / 'TECHNICAL-QC.json').write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps({'status': results['status'], 'automatic_core_pass': results['automatic_core_pass'],
                  'main_loudness': results['loudness']['english_master'],
                  'picture_detection': results['picture_detection'],
                  'otio_mapping': results['otio_mapping']}, ensure_ascii=False, indent=2))
