"""Optional local completion. Refuses when free VRAM cannot hold the 32B weight."""

from __future__ import annotations

import json
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from core.gpu_queue import nvidia_smi
from core.logutil import utc_now, write_json

REPORT = ROOT / "reports" / "ollama-smoke.json"
REQUIRED_FREE_MB = 20000


def main() -> int:
    gpu = nvidia_smi()
    free = gpu.get("memory_free_mb", 0)
    if not gpu.get("available") or free < REQUIRED_FREE_MB:
        report = {
            "measured_at": utc_now(),
            "status": "CONDITIONAL",
            "model": "qwen2.5:32b",
            "reason": (
                f"free VRAM is {free} MB; this smoke test requires {REQUIRED_FREE_MB} MB "
                "so a 19 GB Q4 weight is not loaded over the desktop session"
            ),
            "gpu": gpu,
            "generation": None,
        }
        write_json(REPORT, report)
        print(json.dumps(report, ensure_ascii=False))
        return 0
    payload = {
        "model": "qwen2.5:32b",
        "prompt": "只回答数字，不要解释。17+4=",
        "stream": False,
        "options": {"num_predict": 8, "temperature": 0},
    }
    request = urllib.request.Request(
        "http://127.0.0.1:11434/api/generate",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=140) as response:
        body = json.loads(response.read().decode("utf-8"))
    report = {
        "measured_at": utc_now(),
        "status": "VERIFIED",
        "model": "qwen2.5:32b",
        "response": body.get("response"),
        "eval_count": body.get("eval_count"),
        "gpu": gpu,
    }
    write_json(REPORT, report)
    print(json.dumps(report, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
