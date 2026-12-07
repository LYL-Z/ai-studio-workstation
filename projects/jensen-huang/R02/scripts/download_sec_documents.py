from pathlib import Path
import hashlib, json, urllib.request

ROOT = Path(r'D:\AI-Studio\projects\jensen-huang\R02')
OUT = ROOT / 'assets' / 'documents' / 'html'
OUT.mkdir(parents=True, exist_ok=True)
items = [
    ('sec-resignation-20261111-filed-20261112', 'https://www.sec.gov/Archives/edgar/data/1045810/000104581026000082/nvda-20261111.htm'),
    ('sec-reinstatement-20261122-filed-20261123', 'https://www.sec.gov/Archives/edgar/data/1045810/000104581026000090/nvda-20261122.htm'),
    ('sec-reinstatement-release-20261123', 'https://www.sec.gov/Archives/edgar/data/1045810/000104581026000090/nov23pressrelease.htm'),
    ('sega-s1-19980306', 'https://www.sec.gov/Archives/edgar/data/1045810/000101287098000618/0001012870-98-000618.txt'),
]
records = []
for name, url in items:
    suffix = '.txt' if url.endswith('.txt') else '.html'
    path = OUT / f'{name}{suffix}'
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'JensenHuangR02/1.0 local-film-research'})
        with urllib.request.urlopen(req, timeout=60) as r:
            data = r.read()
        path.write_bytes(data)
        records.append({'url': url, 'path': str(path), 'bytes': len(data), 'status': 'OK',
                        'sha256': hashlib.sha256(data).hexdigest().upper()})
        print('OK', name, len(data), flush=True)
    except Exception as e:
        records.append({'url': url, 'path': str(path), 'status': 'ERROR', 'error': repr(e)})
        print('ERROR', name, repr(e), flush=True)
(ROOT / 'research' / 'document-downloads.json').write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding='utf-8')
