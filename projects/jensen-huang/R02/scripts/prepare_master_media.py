from pathlib import Path
import hashlib, json, subprocess

R02 = Path(r'D:\AI-Studio\projects\jensen-huang\R02')
SRC = Path(r'D:\AI-Studio\projects\jensen-huang\R01\04-doubao-work\sources\commons-hearing-av02.webm')
DX = R02 / 'assets' / 'proxies' / 'dx'
VOUT = R02 / 'assets' / 'proxies' / 'hearing'
for p in [DX, VOUT]:
    p.mkdir(parents=True, exist_ok=True)
selections = [
    ('opening', 4305.55, 12.08, True),
    ('early-parents', 1722.45, 5.80, True),
    ('early-kentucky', 1728.95, 3.97, False),
    ('early-dennys', 1734.95, 4.50, False),
    ('early-math', 1740.30, 2.94, False),
    ('early-cofounding', 1744.15, 6.90, False),
    ('policy', 1839.35, 9.95, True),
    ('reflection', 2081.45, 16.70, True),
    ('final-truth', 11944.15, 19.98, True),
    ('final-rules', 12110.07, 13.43, True),
]
records = []
for name, start, duration, video in selections:
    preseek = max(0.0, start-30.0)
    accurate_seek = start-preseek
    audio = DX / f'{name}.wav'
    subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-ss', str(preseek), '-i', str(SRC),
                    '-ss', str(accurate_seek), '-t', str(duration), '-vn', '-af', 'apad',
                    '-ac', '1', '-ar', '48000', '-c:a', 'pcm_s24le', '-y', str(audio)], check=True)
    rec = {'id': name, 'source': str(SRC), 'source_in': start, 'duration': duration,
           'audio_proxy': str(audio), 'audio_sha256': hashlib.sha256(audio.read_bytes()).hexdigest().upper()}
    if video:
        vp = VOUT / f'{name}.mp4'
        subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-ss', str(preseek), '-i', str(SRC),
                        '-ss', str(accurate_seek), '-t', str(duration), '-an', '-vf', 'scale=1280:720:flags=lanczos,fps=24',
                        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p',
                        '-movflags', '+faststart', '-y', str(vp)], check=True)
        rec.update({'video_proxy': str(vp), 'video_sha256': hashlib.sha256(vp.read_bytes()).hexdigest().upper()})
    records.append(rec)
    print('OK', name, flush=True)
# 16 kHz opening copy for independent ASR.
subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-i', str(DX / 'opening.wav'),
                '-ac', '1', '-ar', '16000', '-c:a', 'pcm_s16le', '-y',
                str(R02 / 'research' / 'audio-selections' / 'opening-final-16k.wav')], check=True)
(R02 / 'research' / 'master-media-selections.json').write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding='utf-8')
print('MASTER MEDIA READY', flush=True)
