# JH-R01-04 RC2: render follow-up page 89 (preservation-commitment answer).
import pymupdf, os, json
SRC = r'D:\AI-Studio\projects\jensen-huang\R01\04-doubao-work\sources\huang-house-interview-20261201-full.pdf'
OUT = r'D:\AI-Studio\projects\jensen-huang\R01\04-doubao-work\sources\verify-pages'
doc = pymupdf.open(SRC)
meta = []
for p in [89]:
    pg = doc[p - 1]
    pix = pg.get_pixmap(dpi=170)
    fn = os.path.join(OUT, 'p%03d.png' % p)
    pix.save(fn)
    meta.append({'printed_page': p, 'pdf_page': p, 'file': fn, 'width': pix.width, 'height': pix.height})
with open(os.path.join(OUT, 'render-index-2.json'), 'w', encoding='utf-8') as f:
    json.dump(meta, f, ensure_ascii=False, indent=1)
print('rendered', meta)