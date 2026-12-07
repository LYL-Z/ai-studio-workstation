from pathlib import Path
import json, fitz

R02 = Path(r'D:\AI-Studio\projects\jensen-huang\R02')
OUT = R02 / 'assets' / 'documents'
OUT.mkdir(parents=True, exist_ok=True)
items = [
    ('employee-letter-20261108', Path(r'D:\AI-Studio\projects\jensen-huang\R01\03-doubao-personal\sources\recovery\personal-statement\nvidia-a-message-to-our-company.pdf'), [0]),
    ('personal-statement-20261117', Path(r'D:\AI-Studio\projects\jensen-huang\R01\04-doubao-work\sources\huang-statement-20261117.pdf'), [0]),
    ('senate-written-testimony-20261203', Path(r'D:\AI-Studio\projects\jensen-huang\R01\04-doubao-work\sources\huang-senate-testimony-20261203.pdf'), [0, 1]),
    ('house-interview-20261201', Path(r'D:\AI-Studio\projects\jensen-huang\R01\03-doubao-personal\sources\recovery\house-interview\jensen-huang-full-transcribed-interview-redacted.pdf'), [16, 18]),
    ('alexnet-2012', Path(r'D:\AI-Studio\projects\jensen-huang\R01\03-doubao-personal\sources\rc2\alexnet-2012.pdf'), [0]),
]
records = []
for name, path, pages in items:
    doc = fitz.open(path)
    if name == 'alexnet-2012':
        for i, page in enumerate(doc):
            if 'Figure 3' in page.get_text() and i not in pages:
                pages.append(i)
                break
    for i in pages:
        page = doc[i]
        pix = page.get_pixmap(matrix=fitz.Matrix(2.5, 2.5), alpha=False)
        out = OUT / f'{name}-page-{i+1:03d}.png'
        pix.save(out)
        records.append({'document': str(path), 'page': i + 1, 'image': str(out),
                        'width': pix.width, 'height': pix.height})
        print(out.name, flush=True)
(R02 / 'research' / 'document-page-index.json').write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding='utf-8')
