# -*- coding: utf-8 -*-
"""Extract text from FlateDecode PDF streams. Read-only. No new packages."""
import re
import zlib
from pathlib import Path

sources = [
    Path(r"D:\AI-Studio\projects\jensen-huang\R01\02-workbuddy\originals\2026-12-03_jensen-huang-written-testimony.pdf"),
    Path(r"D:\AI-Studio\projects\jensen-huang\R01\02-workbuddy\originals\2026-12-02_wyden-warren-letter.pdf"),
]
out_dir = Path(r"D:\AI-Studio\projects\jensen-huang\R01\01-grok\RC2\tool_evidence\pdf-text")
out_dir.mkdir(parents=True, exist_ok=True)


def extract(path: Path) -> str:
    data = path.read_bytes()
    parts = []
    for match in re.finditer(rb"stream\r?\n", data):
        start = match.end()
        end = data.find(b"endstream", start)
        if end < 0:
            continue
        raw = data[start:end].rstrip(b"\r\n")
        try:
            blob = zlib.decompress(raw)
        except zlib.error:
            continue
        if blob.startswith(b"\x89PNG") or blob.startswith(b"\xff\xd8"):
            continue
        text = blob.decode("latin1", errors="ignore")
        chunks = re.findall(r"\((?:\\.|[^\\)]){2,}\)", text)
        if len(chunks) < 3:
            visible = re.sub(rb"[^\x20-\x7e\n]", b" ", blob).decode("latin1")
            if visible.count(" ") > 40:
                parts.append(visible)
            continue
        line = []
        for chunk in chunks:
            inner = chunk[1:-1]
            inner = inner.replace(r"\(", "(").replace(r"\)", ")").replace(r"\\", "\\")
            line.append(inner)
        parts.append(" ".join(line))
    return "\n".join(parts)


for source in sources:
    text = extract(source)
    dest = out_dir / (source.stem + ".txt")
    dest.write_text(text, encoding="utf-8")
    print(source.name, "chars", len(text), "out", dest.name)
