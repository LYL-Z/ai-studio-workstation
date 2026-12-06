from __future__ import annotations
import hashlib, json, re, time, urllib.error, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "sources" / "recovery" / "sega-sec"
OUT.mkdir(parents=True, exist_ok=True)
UA = "AI-Studio-Research/1.0 (public primary-source verification)"
accs = [
    ("1998-03-06_S-1", "0001012870-98-000618"),
    ("1998-04-24_S-1A", "0001012870-98-001089"),
    ("1998-06-08_S-1A", "0001012870-98-001519"),
    ("1998-07-27_S-1A", "0000929624-98-001285"),
    ("1998-11-20_S-1A", "0001012870-98-003021"),
    ("1998-12-23_S-1A", "0001012870-98-003234"),
    ("1999-01-13_S-1A", "0001012870-99-000100"),
    ("1999-01-20_S-1A", "0000898430-99-000180"),
    ("1999-01-22_S-1MEF", "0001012870-99-000186"),
]
existing = {
    "1998-03-06_S-1": OUT / "1998-s1.txt",
    "1999-01-13_S-1A": OUT / "1999-s1a-0113.txt",
    "1999-01-20_S-1A": OUT / "1999-s1a-0120.txt",
}
results = []
for name, acc in accs:
    digits = acc.replace("-", "")
    url = f"https://www.sec.gov/Archives/edgar/data/1045810/{digits}/{acc}.txt"
    path = existing.get(name, OUT / f"{name}.txt")
    try:
        if not path.exists():
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
            with urllib.request.urlopen(req, timeout=90) as r:
                data = r.read()
                status = r.status
            path.write_bytes(data)
            time.sleep(0.3)
        else:
            data = path.read_bytes(); status = 200
    except urllib.error.HTTPError as e:
        results.append({"filing": name, "accession": acc, "url": url, "status": e.code, "error": str(e)})
        print(name, "HTTP", e.code)
        continue
    text = data.decode("utf-8", errors="replace")
    lines = text.splitlines()
    hits = [i for i, line in enumerate(lines) if "sega" in line.lower()]
    contexts = []
    for i in hits:
        contexts.append("\n".join(lines[max(0,i-3):min(len(lines),i+5)]))
    item = {"filing": name, "accession": acc, "url": url, "status": status, "bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest().upper(), "sega_occurrences": len(hits),
            "has_development_agreement_phrase": "development agreement" in text.lower(),
            "contexts": contexts}
    results.append(item)
    print(name, "bytes", len(data), "sega", len(hits), "development_phrase", item["has_development_agreement_phrase"])
(OUT / "s1-sega-scan.json").write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
print("S1 SCAN COMPLETE filings=9 downloaded=", sum("sega_occurrences" in r for r in results), "total_sega=", sum(r.get("sega_occurrences", 0) for r in results))
