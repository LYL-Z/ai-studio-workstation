from __future__ import annotations
import hashlib, json, urllib.request
from pathlib import Path
import pymupdf

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "sources" / "recovery"
UA = "AI-Studio-Research/1.0 (public primary-source verification)"
items = [
    ("https://nvidianews.nvidia.com/_gallery/download_pdf/6af0e34b3d63329de545324b/", OUT / "personal-statement" / "nvidia-a-message-to-our-company.pdf"),
    ("https://prod-i.a.dj.com/public/resources/documents/1104073157-Jensen-Huang-Full-Transcribed-Interview-Redacted.pdf", OUT / "house-interview" / "jensen-huang-full-transcribed-interview-redacted.pdf"),
    ("https://www.scribd.com/document/1104073157/Jensen-Huang-Full-Transcribed-Interview-Redacted", OUT / "house-interview" / "scribd-document-1104073157.html"),
]
results = []
for url, path in items:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=120) as r:
        data = r.read()
        status, final_url, ctype = r.status, r.geturl(), r.headers.get("Content-Type")
    path.write_bytes(data)
    results.append({"url": url, "final_url": final_url, "status": status, "content_type": ctype,
                    "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest().upper(),
                    "path": str(path.relative_to(ROOT))})
    print("SAVED", status, len(data), path.name, ctype)

personal_pdf = items[0][1]
with pymupdf.open(personal_pdf) as doc:
    assert doc.page_count <= 3, doc.page_count
    text = "\n\n".join(f"===== PDF PAGE {i+1} =====\n{p.get_text('text', sort=True)}" for i, p in enumerate(doc))
    (personal_pdf.with_suffix(".txt")).write_text(text, encoding="utf-8")
    results.append({"extraction": "personal", "pages": doc.page_count})

house_pdf = items[1][1]
selected_pages = [1,14,15,16,20,21,30,32,33,34,35,39,42,43,73,148,149,212,213,238,253]
with pymupdf.open(house_pdf) as doc:
    assert doc.page_count == 253, doc.page_count
    full = []
    selected = []
    for i, page in enumerate(doc, 1):
        marker = f"===== PDF PAGE {i} =====\n"
        text = page.get_text("text", sort=True)
        full.append(marker + text)
        if i in selected_pages:
            selected.append(marker + text)
    house_pdf.with_suffix(".full.txt").write_text("\n\n".join(full), encoding="utf-8")
    house_pdf.with_suffix(".selected.txt").write_text("\n\n".join(selected), encoding="utf-8")
    results.append({"extraction": "house", "pages": doc.page_count, "selected_pages": selected_pages})

(OUT / "pdf-results.json").write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
print("PDF EXTRACTION OK personal_pages<=3 house_pages=253 selected=21")
