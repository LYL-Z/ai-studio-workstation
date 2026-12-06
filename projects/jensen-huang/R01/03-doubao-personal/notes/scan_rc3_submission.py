from __future__ import annotations
import hashlib, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STAGE = ROOT / "notes" / "github-staging"
FILES = [
    "ARCHIVAL-LEADS.csv", "GITHUB-SUBMISSION.md", "HANDOFF.md", "RECOVERED-PRIMARY-SOURCES.md",
    "SCENE-EVIDENCE-CARDS.md", "UNVERIFIED-QUOTES.md", "claim_ledger.csv", "quotes.csv", "source_index.csv",
    "notes/recover_primary_sources.py", "notes/download_recovered_pdfs.py", "notes/analyze_house_transcript.py",
    "notes/scan_all_nvidia_s1.py", "notes/append_rc3_evidence.py", "notes/build_rc3_snapshot.py",
    "notes/scan_rc3_submission.py", "notes/quotes_recovery_append.json", "notes/archival_recovery_writes.json",
    "sources/recovery/fetch-results.json", "sources/recovery/pdf-results.json", "sources/recovery/sega-sec/s1-sega-scan.json",
]
PATTERNS = {
    "private_key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    "github_token": re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})\b"),
    "aws_access_key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "assigned_secret": re.compile(r"(?i)\b(?:api[_-]?key|secret|password|passwd|authorization|cookie|access[_-]?token)\b\s*[:=]\s*['\"][^'\"]{8,}"),
    "url_credentials": re.compile(r"https?://[^\s/:@]+:[^\s/@]+@"),
}
findings = []
manifest = []
for rel in FILES:
    path = STAGE / Path(rel).name if rel in {"quotes.csv", "ARCHIVAL-LEADS.csv"} else ROOT / rel
    data = path.read_bytes()
    text = data.decode("utf-8")
    manifest.append({"path": rel, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest().upper()})
    for name, pattern in PATTERNS.items():
        for match in pattern.finditer(text):
            findings.append({"path": rel, "pattern": name, "line": text.count("\n", 0, match.start()) + 1})
result = {
    "status": "PASS" if not findings else "FAIL",
    "files_scanned": len(FILES),
    "patterns": list(PATTERNS),
    "findings": findings,
    "files": manifest,
    "excluded": ["reference clips", "reference-check images", "user screenshots", "credentials", ".venv", "caches", "backups", "third-party binary originals", "other-agent files"],
}
out = ROOT / "notes" / "submission-secret-scan.json"
out.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
print("SECRET SCAN", result["status"], "files", len(FILES), "findings", len(findings))
if findings:
    print(json.dumps(findings, ensure_ascii=False, indent=2))
    raise SystemExit(1)
