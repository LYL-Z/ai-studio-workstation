from pathlib import Path
import subprocess

R02 = Path(r'D:\AI-Studio\projects\jensen-huang\R02')
SRC = Path(r'D:\AI-Studio\projects\jensen-huang\R01\04-doubao-work\sources\commons-hearing-av02.webm')
OUT = R02 / 'research' / 'audio-selections'
OUT.mkdir(parents=True, exist_ok=True)
selections = [
    ('opening-long-0690-3300', 690, 2610),
    ('warren-doj-11800-12039', 11800, 239),
    ('warren-alibaba-close-12039-12134', 12039, 95),
    ('opening-oath-0710-0755', 710, 45),
]
for name, start, duration in selections:
    path = OUT / f'{name}.wav'
    cmd = ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-ss', str(start), '-i', str(SRC),
           '-t', str(duration), '-vn', '-ac', '1', '-ar', '16000', '-c:a', 'pcm_s16le', '-y', str(path)]
    print('EXTRACT', name, flush=True)
    subprocess.run(cmd, check=True)
print('AUDIO SELECTIONS READY', flush=True)
