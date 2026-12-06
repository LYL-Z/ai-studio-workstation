"""Shared paths for the AI-Studio workstation.

The workstation lives on D: because C: had roughly 11 GB free during the
initial census. Model weights stay in their existing folders; this tree
stores indexes, tools, tasks, and generated evidence.
"""

from __future__ import annotations

import os
from pathlib import Path

ROOT = Path(r"D:\AI-Studio")
CORE = ROOT / "core"
TOOLS = ROOT / "tools"
RUNTIMES = ROOT / "runtimes"
VENV_PYTHON = RUNTIMES / "py312" / "Scripts" / "python.exe"
MODELS = ROOT / "models"
SKILLS = ROOT / "skills"
MCP_SERVERS = ROOT / "mcp-servers"
WORKFLOWS = ROOT / "workflows"
KNOWLEDGE = ROOT / "knowledge"
ADAPTERS = ROOT / "adapters"
AGENT_PROFILES = ROOT / "agent-profiles"
PROJECTS = ROOT / "projects"
ASSETS = ROOT / "assets"
BENCHMARKS = ROOT / "benchmarks"
COORDINATION = ROOT / "coordination"
TASKS = COORDINATION / "tasks"
LOCKS = COORDINATION / "locks"
GPU = COORDINATION / "gpu"
SECURITY = ROOT / "security"
LOGS = ROOT / "logs"
REPORTS = ROOT / "reports"
HANDOFFS = ROOT / "handoffs"
INBOX = HANDOFFS / "inbox"
RECOVERY = ROOT / "recovery"
CACHE = ROOT / ".cache"

PYTHON312 = Path(r"C:\Users\Lenovo\AppData\Local\Programs\Python\Python312\python.exe")
BLENDER = Path(r"C:\Program Files\Blender Foundation\Blender 5.2\blender.exe")
COMFY_DESKTOP = Path(r"D:\视频大模型\Comfy Desktop\Comfy Desktop.exe")
OLLAMA = Path(r"D:\Ollama\ollama.exe")
FFMPEG_HINT = Path(
    r"C:\Users\Lenovo\AppData\Local\Microsoft\WinGet\Packages"
    r"\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe"
    r"\ffmpeg-8.1.1-full_build\bin\ffmpeg.exe"
)
FONT_UI = Path(r"C:\Windows\Fonts\msyh.ttc")
FONT_LATIN = Path(r"C:\Windows\Fonts\arial.ttf")

TRAILER = PROJECTS / "trailer-tech-sample"
TRAILER_FRAMES = TRAILER / "frames"
TRAILER_DELIVERY = TRAILER / "deliverables"


def agent_id() -> str:
    value = os.environ.get("AI_STUDIO_AGENT", "").strip()
    return value or "grok-build"


def ensure_tree() -> None:
    for path in (
        TOOLS,
        RUNTIMES,
        MODELS,
        SKILLS,
        MCP_SERVERS,
        WORKFLOWS,
        KNOWLEDGE,
        ADAPTERS,
        AGENT_PROFILES,
        PROJECTS,
        ASSETS,
        BENCHMARKS,
        TASKS,
        LOCKS,
        GPU,
        SECURITY,
        LOGS,
        REPORTS,
        HANDOFFS,
        INBOX,
        RECOVERY,
        CACHE,
        TRAILER,
        TRAILER_FRAMES,
        TRAILER_DELIVERY,
    ):
        path.mkdir(parents=True, exist_ok=True)
