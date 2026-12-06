from __future__ import annotations
import hashlib, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "MANIFEST.sha256"
EXCLUDED_DIRS = {".venv", ".uv-cache"}

def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest().upper()

def files():
    return sorted(
        (p for p in ROOT.rglob("*") if p.is_file() and p != MANIFEST and not (set(p.relative_to(ROOT).parts) & EXCLUDED_DIRS)),
        key=lambda p: p.relative_to(ROOT).as_posix(),
    )

def build():
    lines = [f"{digest(p)}  {p.relative_to(ROOT).as_posix()}" for p in files()]
    MANIFEST.write_text("\n".join(lines) + "\n", encoding="ascii")
    print(f"MANIFEST BUILT files={len(lines)}")

def verify():
    bad = []
    count = 0
    for line in MANIFEST.read_text(encoding="ascii").splitlines():
        expected, rel = line.split("  ", 1)
        p = ROOT / rel
        count += 1
        if not p.is_file():
            bad.append(f"MISSING {rel}")
        elif digest(p) != expected:
            bad.append(f"HASH {rel}")
    if bad:
        print("\n".join(bad))
        return 1
    print(f"MANIFEST OK files={count}")
    return 0

if __name__ == "__main__":
    if "--verify" in sys.argv:
        raise SystemExit(verify())
    build()
