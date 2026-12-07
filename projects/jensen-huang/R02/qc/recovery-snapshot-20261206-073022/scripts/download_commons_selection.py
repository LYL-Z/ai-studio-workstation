from pathlib import Path
import hashlib, json, urllib.request

ROOT = Path(r'D:\AI-Studio\projects\jensen-huang\R02')
SRC = ROOT / 'research' / 'commons'
OUT = ROOT / 'assets' / 'licensed'
UA = {'User-Agent': 'JensenHuangR02/1.0 local film production'}
selection = [
    ('water_glass', 7, 'symbolic/hands-pour-water.ccby2.jpg'),
    ('restaurant_dishes', 0, 'symbolic/restaurant-dishes.ccbysa4.jpg'),
    ('classroom_chair', 0, 'symbolic/classroom-chair.pd.jpg'),
    ('nv1', 2, 'technical/nv1-die.cc0.jpg'),
    ('nv1', 6, 'technical/nv1-top-metal.cc0.jpg'),
    ('nv1', 7, 'technical/nv1-close.cc0.jpg'),
    ('riva128', 1, 'technical/riva128-gpu.pd.jpg'),
    ('dgx1', 0, 'technical/dgx-netapp.ccbysa4.jpg'),
    ('dgx1', 5, 'technical/datarmor-hpc.ccby4.jpg'),
    ('dgx1', 6, 'technical/dgx-gb200-rack.ccbysa4.jpg'),
    ('dgx1', 7, 'technical/dgx-spark-comparison.ccbysa4.jpg'),
    ('server_cooling', 0, 'technical/server-immersion-cooling.ccbysa4.jpg'),
]
records = []
for key, index, rel in selection:
    data = json.loads((SRC / f'{key}.json').read_text(encoding='utf-8'))
    item = data[index]
    path = OUT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    url = item['url'].split('?')[0]
    if path.exists() and path.stat().st_size > 1000:
        rec = dict(item)
        rec.update({'download_url': url, 'path': str(path), 'bytes': path.stat().st_size,
                    'sha256': hashlib.sha256(path.read_bytes()).hexdigest().upper(), 'status': 'OK_EXISTING'})
        records.append(rec)
        print('EXISTS', path.name, path.stat().st_size, flush=True)
        continue
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=30) as r, path.open('wb') as f:
            while True:
                block = r.read(1024 * 1024)
                if not block:
                    break
                f.write(block)
        rec = dict(item)
        rec.update({'download_url': url, 'path': str(path), 'bytes': path.stat().st_size,
                    'sha256': hashlib.sha256(path.read_bytes()).hexdigest().upper(), 'status': 'OK'})
        print('OK', path.name, path.stat().st_size, flush=True)
    except Exception as e:
        rec = dict(item)
        rec.update({'download_url': url, 'path': str(path), 'status': 'ERROR', 'error': repr(e)})
        print('ERROR', key, repr(e), flush=True)
    records.append(rec)
(ROOT / 'research' / 'commons-selected-downloads.json').write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding='utf-8')
