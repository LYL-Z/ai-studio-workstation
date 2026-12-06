from __future__ import annotations
import hashlib, json, urllib.request, urllib.error
from pathlib import Path
import pymupdf

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "sources" / "rc2"
OUT.mkdir(parents=True, exist_ok=True)
TARGETS = [
    {
        "id": "alexnet-2012",
        "url": "https://proceedings.neurips.cc/paper/2012/file/c399862d3b9d6b76c8436e924a68c-Paper.pdf",
        "terms": ["GTX 580", "3GB", "five", "six days", "60 million", "two GPUs"],
        "max_pages": 4,
    },
    {
        "id": "jensen-statement-2026-11-08",
        "url": "https://www.bloomberg.com/doc/2026-11-08-jensen-huang-statement/DyVUPBjvT_a0F4eUmQFE9g.pdf",
        "terms": ["NVIDIA", "Board", "cooperat", "responsib", "investigat"],
        "max_pages": 5,
    },
]
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36"
results = []
for t in TARGETS:
    item = {"id": t["id"], "url": t["url"]}
    try:
        req = urllib.request.Request(t["url"], headers={"User-Agent": UA, "Accept": "application/pdf,*/*"})
        with urllib.request.urlopen(req, timeout=60) as r:
            data = r.read()
            item["http_status"] = r.status
            item["content_type"] = r.headers.get("Content-Type")
        item["bytes"] = len(data)
        item["sha256"] = hashlib.sha256(data).hexdigest().upper()
        if not data.startswith(b"%PDF"):
            item["status"] = "NOT_PDF"
            item["preview"] = data[:200].decode("utf-8", "replace")
            results.append(item)
            continue
        pdf_path = OUT / f"{t['id']}.pdf"
        pdf_path.write_bytes(data)
        selected = []
        with pymupdf.open(pdf_path) as doc:
            item["pages"] = doc.page_count
            for i, page in enumerate(doc):
                text = page.get_text("text", sort=True)
                if any(term.lower() in text.lower() for term in t["terms"]):
                    selected.append(f"===== PAGE {i+1} =====\n{text}")
                if len(selected) >= t["max_pages"]:
                    break
        text_path = OUT / f"{t['id']}-selected.txt"
        text_path.write_text("\n\n".join(selected), encoding="utf-8")
        item["status"] = "VERIFIED"
        item["selected_pages"] = len(selected)
        item["local_pdf"] = str(pdf_path.relative_to(ROOT))
        item["selected_text"] = str(text_path.relative_to(ROOT))
    except Exception as e:
        item["status"] = "BLOCKED"
        item["error"] = f"{type(e).__name__}: {e}"
    results.append(item)
(OUT / "fetch-results.json").write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(results, ensure_ascii=False, indent=2))
