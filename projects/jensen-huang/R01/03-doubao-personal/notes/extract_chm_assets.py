import json, re, sys
from pathlib import Path

p = Path(sys.argv[1])
s = p.read_text(encoding="utf-8", errors="replace")
m = re.search(r"const HTTPS_RESPONSE = (\{.*?\});\s*</script>", s, re.S)
if not m:
    print("NO_HTTPS_RESPONSE")
    raise SystemExit(2)
data = json.loads(m.group(1))
hits = []
def walk(x, path="$"):
    if isinstance(x, dict):
        for k, v in x.items():
            walk(v, path + "." + str(k))
    elif isinstance(x, list):
        for i, v in enumerate(x):
            walk(v, path + f"[{i}]")
    elif isinstance(x, str):
        low = x.lower()
        if ".pdf" in low or "102809034" in low or "download" in low:
            hits.append((path, x))
walk(data)
for path, value in hits:
    print(path, "=", value[:2000])
