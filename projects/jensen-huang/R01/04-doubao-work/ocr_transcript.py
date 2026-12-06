# Local CPU OCR of the publicly released House transcribed interview (253 pp).
# Purpose: make the image-only pages searchable so phrase counts and page/line
# locators can be independently checked. No GPU, no network, no paid service.
import json, re, sys, time
import pymupdf
from rapidocr_onnxruntime import RapidOCR

SRC = r"D:\AI-Studio\projects\jensen-huang\R01\04-doubao-work\sources\huang-house-interview-20261201-full.pdf"
OUT = r"D:\AI-Studio\projects\jensen-huang\R01\04-doubao-work\sources\house-interview-ocr-fulltext.txt"
STATS = r"D:\AI-Studio\projects\jensen-huang\R01\04-doubao-work\sources\ocr-stats.json"

ocr = RapidOCR()
doc = pymupdf.open(SRC)
pages = []
t0 = time.time()
for i, page in enumerate(doc):
    native = page.get_text().strip()
    if len(native) >= 100:
        text = native
        mode = "native"
    else:
        pix = page.get_pixmap(dpi=200)
        img = pix.tobytes("png")
        res, _ = ocr(img)
        text = "\n".join(r[1] for r in res) if res else ""
        mode = "ocr"
    pages.append({"pdf_page": i + 1, "mode": mode, "chars": len(text), "text": text})
    if (i + 1) % 25 == 0:
        print(f"progress {i+1}/{len(doc)} elapsed={time.time()-t0:.0f}s", flush=True)

with open(OUT, "w", encoding="utf-8") as f:
    for p in pages:
        f.write(f"\n===== PDF_PAGE {p['pdf_page']} ({p['mode']}) =====\n{p['text']}\n")

# Counting rules (explicit, reproducible):
# - case-insensitive; curly apostrophe normalized to ASCII
# - all whitespace collapsed to single space (phrases may span line breaks)
# - line-number digits in the left margin are NOT removed; they do not contain
#   the counted phrases, so they cannot create false positives
# - exact phrase match only; variants counted separately
body = "\n".join(p["text"] for p in pages)
norm = re.sub(r"\s+", " ", body.lower().replace("\u2019", "'"))
phrases = ["i do not recall", "i don't recall", "not that i recall",
           "i don't know", "i do not know", "i cannot recall", "i can't recall",
           "i'm not sure", "i don't remember", "i do not remember"]
counts = {ph: norm.count(ph) for ph in phrases}
stats = {
    "pages": len(doc),
    "native_pages": sum(1 for p in pages if p["mode"] == "native"),
    "ocr_pages": sum(1 for p in pages if p["mode"] == "ocr"),
    "ocr_empty_pages": [p["pdf_page"] for p in pages if p["mode"] == "ocr" and p["chars"] < 50],
    "elapsed_sec": round(time.time() - t0, 1),
    "counts": counts,
    "recall_family_total": counts["i do not recall"] + counts["i don't recall"] + counts["not that i recall"] + counts["i cannot recall"] + counts["i can't recall"],
    "know_family_total": counts["i don't know"] + counts["i do not know"],
}
with open(STATS, "w", encoding="utf-8") as f:
    json.dump(stats, f, ensure_ascii=False, indent=2)
print(json.dumps(stats, ensure_ascii=False))