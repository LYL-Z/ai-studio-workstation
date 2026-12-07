from pathlib import Path
import hashlib, json, urllib.request

ROOT = Path(r'D:\AI-Studio\projects\jensen-huang\R02')
UA = {'User-Agent': 'JensenHuangR02/1.0 local film production'}
items = [
    ('https://upload.wikimedia.org/wikipedia/commons/a/a9/AlexNet_Original_block_diagram.svg', 'technical/alexnet-original-block-diagram.ccbysa4.svg'),
    ('https://upload.wikimedia.org/wikipedia/commons/0/09/Canopus_GeForce_256_DDR.png', 'technical/geforce256-canopus.pd.png'),
    ('https://upload.wikimedia.org/wikipedia/commons/9/9a/NVIDIA%40220nm%40Fixed-pipline%40NV10%40GeForce_256%40T5A3202220008_S1_Taiwan_A_DSC01375_%2829587991824%29.jpg', 'technical/geforce256-die-macro.cc0.jpg'),
    ('https://upload.wikimedia.org/wikipedia/commons/4/45/Nvidia_DGX-B200-HGX.jpg', 'technical/dgx-b200-hgx.ccbysa4.jpg'),
]
records = []
for url, rel in items:
    path = ROOT / 'assets' / 'licensed' / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(url, headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=120) as r, path.open('wb') as f:
            while True:
                block = r.read(1024 * 1024)
                if not block:
                    break
                f.write(block)
        records.append({'url': url, 'path': str(path), 'bytes': path.stat().st_size,
                        'sha256': hashlib.sha256(path.read_bytes()).hexdigest().upper(), 'status': 'OK'})
        print('OK', path.name, path.stat().st_size, flush=True)
    except Exception as e:
        records.append({'url': url, 'path': str(path), 'status': 'ERROR', 'error': repr(e)})
        print('ERROR', url, repr(e), flush=True)
(ROOT / 'research' / 'known-asset-downloads.json').write_text(json.dumps(records, indent=2), encoding='utf-8')
