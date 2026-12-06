from __future__ import annotations
import csv, hashlib, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STAGE = ROOT / "notes" / "github-staging"
STAGE.mkdir(parents=True, exist_ok=True)
EXCLUDED = {".venv", ".uv-cache", "backups", "github-staging", "reference-check"}
OVERRIDES = {"quotes.csv": STAGE / "quotes.csv", "ARCHIVAL-LEADS.csv": STAGE / "ARCHIVAL-LEADS.csv"}

def col_number(letters: str) -> int:
    n = 0
    for ch in letters:
        n = n * 26 + ord(ch) - 64
    return n - 1

def build_open_csv_snapshots():
    # Do not overwrite either open Canvas file. Reproduce only this task's successful writes.
    with (ROOT / "quotes.csv").open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f); qfields = reader.fieldnames; qrows = list(reader)
    payload = json.loads((ROOT / "notes" / "quotes_recovery_append.json").read_text(encoding="utf-8"))["sheets"][0]
    assert payload["columns"] == qfields
    ids = {r["quote_id"] for r in qrows}
    for values in payload["data"]:
        row = dict(zip(qfields, values))
        if row["quote_id"] not in ids:
            qrows.append(row); ids.add(row["quote_id"])
    assert len(qrows) == 50 and ids == {f"Q{i:03d}" for i in range(1,51)}
    with (STAGE / "quotes.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=qfields, lineterminator="\n"); w.writeheader(); w.writerows(qrows)

    with (ROOT / "ARCHIVAL-LEADS.csv").open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.reader(f); rows = list(reader)
    writes = json.loads((ROOT / "notes" / "archival_recovery_writes.json").read_text(encoding="utf-8"))
    for item in writes:
        m = re.fullmatch(r"([A-Z]+)(\d+)(?::([A-Z]+)(\d+))?", item["range"])
        assert m, item["range"]
        c1, r1 = col_number(m.group(1)), int(m.group(2)) - 1
        c2 = col_number(m.group(3)) if m.group(3) else c1
        r2 = int(m.group(4)) - 1 if m.group(4) else r1
        cells = item["cells"]
        assert len(cells) == r2-r1+1 and all(len(r) == c2-c1+1 for r in cells)
        while len(rows) <= r2:
            rows.append([""] * len(rows[0]))
        for ri, rowvals in enumerate(cells, r1):
            for ci, cell in enumerate(rowvals, c1):
                rows[ri][ci] = str(cell.get("value", ""))
    with (STAGE / "ARCHIVAL-LEADS.csv").open("w", encoding="utf-8", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows(rows)
    leads = list(csv.DictReader((STAGE / "ARCHIVAL-LEADS.csv").open("r", encoding="utf-8", newline="")))
    assert len(leads) == 29 and leads[-2]["lead_id"] == "A28" and leads[-1]["lead_id"] == "A29"
    assert leads[13]["access_status"] == "PARTIAL_PRIMARY_RECOVERY"
    assert leads[20]["access_status"] == "LOCAL_VERIFIED"
    print("OPEN CSV SNAPSHOTS OK quotes=50 archival_leads=29; originals untouched")

def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest().upper()

def source_for(rel: str) -> Path:
    return OVERRIDES.get(rel, ROOT / rel)

def manifest_files():
    return sorted((p for p in ROOT.rglob("*") if p.is_file() and p.name != "MANIFEST.sha256"
                   and not (set(p.relative_to(ROOT).parts) & EXCLUDED)
                   and p.name != "github-push-payload.json"),
                  key=lambda p: p.relative_to(ROOT).as_posix())

def build_manifest():
    lines = []
    for p in manifest_files():
        rel = p.relative_to(ROOT).as_posix()
        lines.append(f"{digest(source_for(rel))}  {rel}")
    (ROOT / "MANIFEST.sha256").write_text("\n".join(lines) + "\n", encoding="ascii")
    print(f"MANIFEST BUILT files={len(lines)} canvas_overrides=2")

def verify_manifest():
    bad = []
    lines = (ROOT / "MANIFEST.sha256").read_text(encoding="ascii").splitlines()
    for line in lines:
        expected, rel = line.split("  ", 1)
        p = source_for(rel)
        if not p.is_file(): bad.append(f"MISSING {rel}")
        elif digest(p) != expected: bad.append(f"HASH {rel}")
    if bad:
        print("\n".join(bad)); return 1
    print(f"MANIFEST SNAPSHOT OK files={len(lines)} canvas_overrides=2")
    return 0

if __name__ == "__main__":
    build_open_csv_snapshots()
    if "--verify" in sys.argv:
        raise SystemExit(verify_manifest())
    build_manifest()
    raise SystemExit(verify_manifest())
