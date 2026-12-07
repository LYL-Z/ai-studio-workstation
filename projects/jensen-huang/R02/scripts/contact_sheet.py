from pathlib import Path
import argparse, math
from PIL import Image, ImageDraw, ImageFont, ImageOps

p = argparse.ArgumentParser()
p.add_argument('inputs', nargs='+')
p.add_argument('--out', required=True)
p.add_argument('--cols', type=int, default=4)
p.add_argument('--thumb-w', type=int, default=480)
p.add_argument('--thumb-h', type=int, default=270)
a = p.parse_args()
font = ImageFont.truetype(r'C:\Windows\Fonts\arial.ttf', 18)
rows = math.ceil(len(a.inputs) / a.cols)
label_h = 48
sheet = Image.new('RGB', (a.cols * a.thumb_w, rows * (a.thumb_h + label_h)), '#111315')
d = ImageDraw.Draw(sheet)
for n, item in enumerate(a.inputs):
    path = Path(item)
    x = (n % a.cols) * a.thumb_w
    y = (n // a.cols) * (a.thumb_h + label_h)
    try:
        im = Image.open(path).convert('RGB')
        im = ImageOps.fit(im, (a.thumb_w, a.thumb_h), method=Image.Resampling.LANCZOS)
        sheet.paste(im, (x, y))
        label = path.name
    except Exception as e:
        label = f'{path.name}: {e}'
    d.rectangle((x, y + a.thumb_h, x + a.thumb_w, y + a.thumb_h + label_h), fill='#111315')
    d.text((x + 8, y + a.thumb_h + 10), label[:48], fill='#ece9e2', font=font)
out = Path(a.out)
out.parent.mkdir(parents=True, exist_ok=True)
sheet.save(out, quality=92)
print(out)
