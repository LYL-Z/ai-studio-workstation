# JH-R01-04 RC3: timestamped contact sheets from the Commons Senate webcast.
# Single decode pass (fps=1/120) instead of 104 seeks: one thumbnail per 2 minutes,
# 6x6 grid per sheet with the timestamp burned in, so a 3.5-hour hearing can be
# eyeballed as a few images.
import os, subprocess, json, glob
from PIL import Image, ImageDraw, ImageFont

SRC = r'D:\AI-Studio\projects\jensen-huang\R01\04-doubao-work\sources\commons-hearing-av02.webm'
TMP = r'D:\AI-Studio\projects\jensen-huang\R01\04-doubao-work\sources\av02-thumbs'
OUT = r'D:\AI-Studio\projects\jensen-huang\R01\04-doubao-work\sources\av02-sheets'
STEP = 120
DUR = 12442.333
os.makedirs(TMP, exist_ok=True); os.makedirs(OUT, exist_ok=True)

def hms(s):
    return '%d:%02d:%02d' % (s // 3600, (s % 3600) // 60, s % 60)

subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-i', SRC,
                '-vf', 'fps=1/%.0f,scale=384:-2' % STEP,
                '-q:v', '3', '-y', os.path.join(TMP, 't%05d.jpg')], check=True) if False else None
# Per-frame fast seek is ~0.16 s/frame on this AV1 file, far cheaper than decoding 3.5 h.
for i in range(0, int(DUR), STEP):
    fn = os.path.join(TMP, 't%05d.jpg' % i)
    if not os.path.exists(fn):
        subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-ss', str(i), '-i', SRC,
                        '-frames:v', '1', '-vf', 'scale=384:-2', '-q:v', '3', '-y', fn], check=True)
files = sorted(glob.glob(os.path.join(TMP, 't*.jpg')))
print('thumb count', len(files))

try:
    font = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 22)
except Exception:
    font = ImageFont.load_default()

TW, TH, COLS, ROWS, PAD, BAR = 384, 216, 6, 6, 6, 26
index = []
for s in range(0, len(files), COLS * ROWS):
    batch = files[s:s + COLS * ROWS]
    sheet = Image.new('RGB', (COLS * TW + (COLS + 1) * PAD, ROWS * (TH + BAR) + (ROWS + 1) * PAD), 'black')
    d = ImageDraw.Draw(sheet)
    for k, fn in enumerate(batch):
        t = (s + k) * STEP
        r, c = divmod(k, COLS)
        x = PAD + c * (TW + PAD)
        y = PAD + r * (TH + BAR + PAD)
        try:
            im = Image.open(fn).convert('RGB').resize((TW, TH))
            sheet.paste(im, (x, y + BAR))
        except Exception:
            pass
        d.text((x + 4, y + 2), hms(t), fill=(0, 255, 120), font=font)
    first_t, last_t = s * STEP, min((s + len(batch) - 1) * STEP, DUR)
    name = 'sheet_%s-%s.jpg' % (hms(first_t).replace(':', ''), hms(last_t).replace(':', ''))
    fn = os.path.join(OUT, name)
    sheet.save(fn, quality=85)
    index.append({'file': fn, 'from_s': first_t, 'to_s': last_t, 'tiles': len(batch)})

with open(os.path.join(OUT, 'sheets-index.json'), 'w', encoding='utf-8') as f:
    json.dump({'step_s': STEP, 'duration_s': DUR, 'sheets': index}, f, ensure_ascii=False, indent=1)
for i in index:
    print(os.path.basename(i['file']), i['from_s'], i['to_s'], i['tiles'])
