from __future__ import annotations
import hashlib, html, json, re, urllib.request, urllib.error
from pathlib import Path
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "sources" / "recovery"
UA = "AI-Studio-Research/1.0 (public primary-source verification)"
results = []

def fetch(url: str, rel: str) -> tuple[bytes, str]:
    path = OUT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    item = {"url": url, "path": str(path.relative_to(ROOT))}
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            data = r.read()
            item.update(status=r.status, final_url=r.geturl(), content_type=r.headers.get("Content-Type"), bytes=len(data))
        path.write_bytes(data)
        item["sha256"] = hashlib.sha256(data).hexdigest().upper()
        results.append(item)
        return data, item["final_url"]
    except urllib.error.HTTPError as e:
        item.update(status=e.code, error=str(e))
        results.append(item)
        return b"", url
    except Exception as e:
        item.update(error=repr(e))
        results.append(item)
        return b"", url

def links(data: bytes, base: str) -> list[str]:
    text = data.decode("utf-8", errors="replace")
    found = []
    for href in re.findall(r"(?is)href\s*=\s*['\"]([^'\"]+)['\"]", text):
        href = html.unescape(href)
        absolute = urljoin(base, href)
        if ".pdf" in absolute.lower() or "transcript" in absolute.lower():
            found.append(absolute)
    return list(dict.fromkeys(found))

personal_url = "https://nvidianews.nvidia.com/news/a-message-to-our-company"
personal, personal_final = fetch(personal_url, "personal-statement/nvidia-a-message-to-our-company.html")
personal_links = links(personal, personal_final)
print("PERSONAL LINKS", json.dumps(personal_links, indent=2))
for i, url in enumerate([u for u in personal_links if ".pdf" in u.lower()], 1):
    fetch(url, f"personal-statement/attachment-{i}.pdf")

house_url = "https://foreignaffairs.house.gov/news/press-releases/chairmen-mast-and-moolenaar-release-complete-transcript-of-jensen-huang-transcribed-interview"
house, house_final = fetch(house_url, "house-interview/press-release.html")
house_links = links(house, house_final)
print("HOUSE LINKS", json.dumps(house_links, indent=2))
pdfs = [u for u in house_links if ".pdf" in u.lower()]
for i, url in enumerate(pdfs, 1):
    name = "jensen-huang-transcribed-interview-redacted.pdf" if i == 1 else f"attachment-{i}.pdf"
    fetch(url, f"house-interview/{name}")

sec_docs = {
    "1998-s1": "https://www.sec.gov/Archives/edgar/data/1045810/000101287098000618/0001012870-98-000618.txt",
    "1999-s1a-0113": "https://www.sec.gov/Archives/edgar/data/1045810/000101287099000100/0001012870-99-000100.txt",
    "1999-s1a-0120": "https://www.sec.gov/Archives/edgar/data/1045810/000089843099000180/0000898430-99-000180.txt",
}
context_report = []
for name, url in sec_docs.items():
    data, final = fetch(url, f"sega-sec/{name}.txt")
    text = data.decode("utf-8", errors="replace")
    lines = text.splitlines()
    hits = [i for i, line in enumerate(lines) if "sega" in line.lower()]
    context_report.append(f"\n\n===== {name} | {url} | hits={len(hits)} =====")
    selected = []
    last_end = -1
    for i in hits:
        start, end = max(0, i - 5), min(len(lines), i + 8)
        if start <= last_end:
            continue
        selected.extend(lines[start:end])
        selected.append("\n---\n")
        last_end = end
    context_report.extend(selected)
(OUT / "sega-sec" / "sega-contexts.txt").write_text("\n".join(context_report), encoding="utf-8")

(OUT / "fetch-results.json").write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
print("RECOVERY FETCH", json.dumps([{"url": r["url"], "status": r.get("status"), "bytes": r.get("bytes"), "error": r.get("error")} for r in results], ensure_ascii=False, indent=2))
