from pathlib import Path
import subprocess

SRC = Path(r'D:\AI-Studio\projects\jensen-huang\R01\04-doubao-work\sources\commons-hearing-av02.webm')
OUT = Path(r'D:\AI-Studio\projects\jensen-huang\R02\research\final-source-frames')
OUT.mkdir(parents=True, exist_ok=True)
for t in [1722, 1728, 1734, 1744, 1839, 2081, 2090, 4484.8, 4485.5, 4487.0, 4490.0, 4495.0, 11942, 11950, 11955, 11958, 11962, 12100, 12105, 12110]:
    out = OUT / f'av02-{t:010.3f}.jpg'
    subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-ss', str(t), '-i', str(SRC),
                    '-frames:v', '1', '-vf', 'scale=960:-2', '-y', str(out)], check=True)
    print(out.name, flush=True)
