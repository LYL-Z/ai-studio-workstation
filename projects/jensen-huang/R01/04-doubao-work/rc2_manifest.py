# JH-R01-04 RC2: validate RC2 CSV field counts, then rebuild MANIFEST.sha256 for the whole group dir.
import csv, os, hashlib, sys
BASE = r'D:\AI-Studio\projects\jensen-huang\R01\04-doubao-work'
expect = {'VERIFIED-EXCHANGES.csv': 19, 'PAGE-VISUAL-VERIFICATION.csv': 12, 'HEARING-AV-STATUS.csv': 13}
ok = True
for fn, n in expect.items():
    with open(os.path.join(BASE, fn), encoding='utf-8-sig', newline='') as f:
        rows = list(csv.reader(f))
    bad = [(i + 1, len(r)) for i, r in enumerate(rows) if len(r) != n]
    print(fn, 'rows=', len(rows) - 1, 'cols=', n, 'BAD=', bad)
    if bad:
        ok = False
if not ok:
    sys.exit('CSV field count mismatch; fix before manifest')
entries = []
for root, dirs, files in os.walk(BASE):
    dirs[:] = [d for d in dirs if d not in ('.git',)]
    for fn in sorted(files):
        if fn == 'MANIFEST.sha256':
            continue
        p = os.path.join(root, fn)
        rel = os.path.relpath(p, BASE).replace('\\', '/')
        h = hashlib.sha256()
        with open(p, 'rb') as f:
            for chunk in iter(lambda: f.read(1 << 20), b''):
                h.update(chunk)
        entries.append((h.hexdigest(), rel))
entries.sort(key=lambda x: x[1])
with open(os.path.join(BASE, 'MANIFEST.sha256'), 'w', encoding='utf-8', newline='\n') as f:
    for h, rel in entries:
        f.write(h + '  ' + rel + '\n')
print('MANIFEST entries:', len(entries))