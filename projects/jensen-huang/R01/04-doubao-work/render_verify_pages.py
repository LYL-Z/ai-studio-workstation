# JH-R01-04 RC2: render selected House transcript pages for VISUAL verification.
# Printed page number == PDF page index (1-based) for this document (verified RC1).
import pymupdf, os, json
SRC = r'D:\AI-Studio\projects\jensen-huang\R01\04-doubao-work\sources\huang-house-interview-20261201-full.pdf'
OUT = r'D:\AI-Studio\projects\jensen-huang\R01\04-doubao-work\sources\verify-pages'
os.makedirs(OUT, exist_ok=True)
pages = [14, 15, 16, 17, 27, 30, 35, 66, 67, 68, 75, 76, 88, 134, 198, 234]
doc = pymupdf.open(SRC)
meta = []
for p in pages:
    pg = doc[p - 1]
    pix = pg.get_pixmap(dpi=170)
    fn = os.path.join(OUT, 'p%03d.png' % p)
    pix.save(fn)
    meta.append({'printed_page': p, 'pdf_page': p, 'file': fn, 'width': pix.width, 'height': pix.height})
with open(os.path.join(OUT, 'render-index.json'), 'w', encoding='utf-8') as f:
    json.dump(meta, f, ensure_ascii=False, indent=1)
print('rendered', len(meta), 'pages at 170dpi')