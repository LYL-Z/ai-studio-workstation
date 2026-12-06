"""Small, local checks for the scientific runtime. No model download."""

from __future__ import annotations

import json
import subprocess

from .logutil import utc_now, write_json
from .paths import BENCHMARKS, VENV_PYTHON


def run() -> dict:
    code = r"""
import json, time
import duckdb
import numpy as np
import sympy as sp
from PIL import Image, ImageDraw

size = 800
rng = np.random.default_rng(20261206)
left = rng.random((size, size))
right = rng.random((size, size))
started = time.perf_counter()
product = left @ right
numpy_seconds = time.perf_counter() - started

x = sp.symbols("x")
factored = str(sp.factor(x**3 - x))
query = duckdb.sql("select sum(range) as total from range(1000000)").fetchall()[0][0]

image = Image.new("RGB", (640, 360), (12, 16, 20))
draw = ImageDraw.Draw(image)
draw.rectangle((48, 48, 592, 312), outline=(232, 220, 196), width=2)
draw.text((72, 150), "AI-STUDIO benchmark", fill=(244, 240, 230))
image.save(r"D:\AI-Studio\benchmarks\bench-card.png")

print(json.dumps({
    "numpy": np.__version__,
    "numpy_mm_800_seconds": round(numpy_seconds, 6),
    "numpy_checksum": float(product[0, 0]),
    "sympy_factor": factored,
    "duckdb_sum": int(query),
}))
"""
    completed = subprocess.run(
        [str(VENV_PYTHON), "-c", code],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=180,
        check=False,
    )
    if completed.returncode != 0:
        report = {
            "measured_at": utc_now(),
            "status": "BLOCKED",
            "stdout": completed.stdout[-1000:],
            "stderr": completed.stderr[-1000:],
        }
    else:
        payload = json.loads(completed.stdout.strip().splitlines()[-1])
        report = {"measured_at": utc_now(), "status": "VERIFIED", **payload}
    write_json(BENCHMARKS / "science-smoke.json", report)
    return report
