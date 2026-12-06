from __future__ import annotations
import json, re
from pathlib import Path
import pymupdf

ROOT = Path(__file__).resolve().parents[1]
pdf = ROOT / "sources" / "recovery" / "house-interview" / "jensen-huang-full-transcribed-interview-redacted.pdf"
terms = ["Blackwell", "good for America", "delete", "fake news", "smuggl", "export control", "I do not recall", "I don't know"]
index = {t: [] for t in terms}
contexts = []
extra_pages = {2,10,11,12,13,17,18,19,72,74,210,211,214,215,237,239}
with pymupdf.open(pdf) as doc:
    texts = {i: p.get_text("text", sort=True) for i, p in enumerate(doc, 1)}
for term in terms:
    for i, text in texts.items():
        if term.lower() in text.lower():
            index[term].append(i)
            if term in {"Blackwell", "good for America", "delete", "fake news"}:
                contexts.append(f"\n===== TERM {term} | PDF PAGE {i} =====\n{text}")
                extra_pages.add(i)
for i in sorted(extra_pages):
    contexts.append(f"\n===== ADDITIONAL PDF PAGE {i} =====\n{texts[i]}")
out = pdf.parent
(out / "house-term-index.json").write_text(json.dumps(index, ensure_ascii=False, indent=2), encoding="utf-8")
(out / "house-term-contexts.txt").write_text("\n".join(contexts), encoding="utf-8")
print(json.dumps(index, ensure_ascii=False, indent=2))
print("ADDITIONAL PAGES", sorted(extra_pages))
