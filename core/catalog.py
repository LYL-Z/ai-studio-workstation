"""Curated tool catalog. Status is measured by diagnose.py, not assumed here."""

from __future__ import annotations

from .paths import BLENDER, COMFY_DESKTOP, OLLAMA, VENV_PYTHON

PY = str(VENV_PYTHON)


def entries() -> list[dict]:
    return [
        cmd("ffmpeg", "FFmpeg 8.1.1", "video-post", "GPL-3.0-or-later (Gyan full build)", "https://ffmpeg.org", ["ffmpeg", "-version"], "ffmpeg version"),
        cmd("ffprobe", "FFprobe", "video-post", "GPL-3.0-or-later (same build as FFmpeg)", "https://ffmpeg.org", ["ffprobe", "-version"], "ffprobe version"),
        path_version("blender", "Blender", "3d", "GPL-2.0-or-later", "https://www.blender.org", BLENDER, ["--version"], "Blender"),
        path_only("comfy-desktop", "Comfy Desktop", "image-video", "Comfy Desktop installer; ComfyUI is GPL-3.0", "https://github.com/Comfy-Org/ComfyUI", COMFY_DESKTOP, "GUI present. Generation was not launched, so this is not a verified inference run."),
        path_only("ollama-binary", "Ollama", "local-model", "MIT", "https://github.com/ollama/ollama", OLLAMA, "Binary location only. API readiness is a separate probe."),
        http("ollama-api", "Ollama API", "local-model", "MIT", "http://127.0.0.1:11434", "http://127.0.0.1:11434/api/tags"),
        cmd("git", "Git", "engineering", "GPL-2.0", "https://git-scm.com", ["git", "--version"], "git version"),
        cmd("gh", "GitHub CLI", "engineering", "MIT", "https://cli.github.com", ["gh", "--version"], "gh version"),
        cmd("node", "Node.js", "engineering", "MIT", "https://nodejs.org", ["node", "-v"], "v"),
        cmd("npm", "npm", "engineering", "Artistic-2.0", "https://www.npmjs.com", [r"C:\Program Files\nodejs\npm.cmd", "-v"], "."),
        cmd("uv", "uv", "engineering", "Apache-2.0 OR MIT", "https://github.com/astral-sh/uv", ["uv", "--version"], "uv"),
        cmd("rustc", "Rustc", "engineering", "Apache-2.0 OR MIT", "https://www.rust-lang.org", ["rustc", "--version"], "rustc"),
        cmd("docker", "Docker", "engineering", "Apache-2.0", "https://www.docker.com", ["docker", "version", "--format", "{{.Server.Version}}"], "."),
        cmd("nvidia-smi", "NVIDIA driver", "compute", "NVIDIA proprietary driver", "https://www.nvidia.com", ["nvidia-smi", "--query-gpu=name,memory.total,driver_version", "--format=csv,noheader"], "NVIDIA"),
        venv_import("numpy", "NumPy", "BSD-3-Clause"),
        venv_import("scipy", "SciPy", "BSD-3-Clause"),
        venv_import("sympy", "SymPy", "BSD-3-Clause"),
        venv_import("pandas", "pandas", "BSD-3-Clause"),
        venv_import("polars", "Polars", "MIT"),
        venv_import("duckdb", "DuckDB", "MIT"),
        venv_import("PIL", "Pillow", "MIT-CMU"),
        venv_import("matplotlib", "Matplotlib", "PSF-based"),
        venv_import("opentimelineio", "OpenTimelineIO", "Apache-2.0"),
        venv_import("scenedetect", "PySceneDetect", "BSD-3-Clause"),
        file_stat(
            "minimax-h3-ref2va",
            "MiniMax H3 ref2va int8",
            "local-model",
            "weight file present; license must be re-read before redistribution",
            r"D:\视频大模型\MiniMaxH3模型和工作流\models\diffusion_models\minimax_h3_ref2va_int8_convrot.safetensors",
            "31.7 GB int8 weight is larger than the 24 GB laptop VRAM. Inference was not run.",
        ),
        file_stat(
            "minimax-h3-pruned",
            "MiniMax H3 pruned int8",
            "local-model",
            "weight file present; license must be re-read before redistribution",
            r"D:\视频大模型\MiniMaxH3模型和工作流\models\diffusion_models\minimax_h3_fl2va_pruned_int8_convrot.safetensors",
            "19.5 GB weight may fit only when the desktop is not already using several GB. Inference was not run.",
        ),
        file_stat(
            "lmstudio-qwen36-35b",
            "LM Studio Qwen3.6 35B A3B Q4",
            "local-model",
            "local weight; model license stays with the publisher",
            r"D:\LM\lmstudio-community\Qwen3.6-35B-A3B-GGUF\Qwen3.6-35B-A3B-Q4_K_M.gguf",
            "Weight is installed. LM Studio inference was not launched in this phase.",
        ),
        path_only(
            "matlab",
            "MATLAB R2026a",
            "science",
            "MathWorks commercial license already installed",
            "https://www.mathworks.com",
            r"D:\matlab\bin\matlab.exe",
            "Executable presence only. MATLAB was not started.",
        ),
        path_only(
            "wolframscript",
            "WolframScript",
            "science",
            "Wolfram commercial license already installed",
            "https://www.wolfram.com",
            r"C:\Program Files\Wolfram Research\WolframScript\wolframscript.exe",
            "Executable presence only. Wolfram was not started.",
        ),
        absent(
            "resolve",
            "DaVinci Resolve",
            "video-post",
            "Blackmagic free edition is free to install; studio features are paid",
            "https://www.blackmagicdesign.com/products/davinciresolve",
            "Not found on PATH or in the install census.",
        ),
        absent(
            "jianying-client",
            "剪映桌面客户端",
            "video-post",
            "ByteDance product; plugin use can spend points",
            "https://www.capcut.cn",
            "JianyingHubMCP folder exists, but the editor executable was not found. No points were spent.",
        ),
        absent(
            "hyperframes-cli",
            "HyperFrames CLI",
            "video-post",
            "Apache-2.0",
            "https://github.com/heygen-com/hyperframes",
            "Skill documents are installed for Grok and Codex. The CLI package was not installed in this phase.",
        ),
        rejected(
            "remotion-runtime",
            "Remotion runtime",
            "video-post",
            "Source-available; company use can require a paid license",
            "https://www.remotion.dev",
            "Not installed. Skill documents exist, but the license is not an unconditional free production runtime.",
        ),
        rejected(
            "fal-api",
            "fal generation API",
            "image-video",
            "Commercial API",
            "https://fal.ai",
            "Plugin skills exist. No fal API call was made.",
        ),
        rejected(
            "elevenlabs-api",
            "ElevenLabs API",
            "audio",
            "Commercial API",
            "https://elevenlabs.io",
            "Plugin exists. No ElevenLabs call was made.",
        ),
        rejected(
            "descript-api",
            "Descript publish/edit API",
            "video-post",
            "Commercial SaaS",
            "https://www.descript.com",
            "Plugin exists. No Descript job was started.",
        ),
        deferred(
            "ace-step",
            "ACE-Step",
            "audio",
            "MIT code; model weights are a separate download",
            "https://github.com/ace-step/ACE-Step",
            "Not downloaded. Weight size conflicts with the no-large-download rule for this phase.",
        ),
        deferred(
            "kokoro",
            "Kokoro TTS",
            "audio",
            "Apache-2.0",
            "https://github.com/hexgrad/kokoro",
            "Not downloaded. The technical sample uses a procedural soundtrack instead.",
        ),
        deferred(
            "faster-whisper",
            "faster-whisper",
            "audio",
            "MIT",
            "https://github.com/SYSTRAN/faster-whisper",
            "Package and model were not installed. FFmpeg was compiled with whisper support, which is not a model.",
        ),
        deferred(
            "demucs",
            "Demucs",
            "audio",
            "MIT",
            "https://github.com/facebookresearch/demucs",
            "Not installed. No source stems required a separation pass.",
        ),
        deferred(
            "comfy-mcp",
            "comfy-mcp",
            "mcp",
            "AGPL-3.0-or-later OR commercial",
            "https://github.com/Comfy-Org/comfy-mcp",
            "Not installed. AGPL network obligations and a live Comfy generation were out of scope for this phase.",
        ),
        deferred(
            "playwright-mcp",
            "Playwright MCP",
            "browser",
            "Apache-2.0",
            "https://github.com/microsoft/playwright-mcp",
            "Not installed. Grok already has a browser MCP namespace; that namespace was not exercised as a product test in this phase.",
        ),
    ]


def cmd(ident, name, category, license_name, source, command, expect):
    return {
        "id": ident,
        "name": name,
        "category": category,
        "license": license_name,
        "cost": "free-local" if "Commercial" not in license_name else "paid-api",
        "source": source,
        "probe": {"type": "command", "cmd": command, "expect": expect},
    }


def path_version(ident, name, category, license_name, source, path, args, expect):
    return {
        "id": ident,
        "name": name,
        "category": category,
        "license": license_name,
        "cost": "free-local",
        "source": source,
        "probe": {"type": "path-version", "path": str(path), "args": args, "expect": expect},
    }


def path_only(ident, name, category, license_name, source, path, note):
    return {
        "id": ident,
        "name": name,
        "category": category,
        "license": license_name,
        "cost": "already-installed",
        "source": source,
        "note": note,
        "probe": {"type": "path", "path": str(path)},
    }


def venv_import(module, name, license_name):
    return {
        "id": f"py-{module.lower()}",
        "name": name,
        "category": "science",
        "license": license_name,
        "cost": "free-local",
        "source": "PyPI via the D:\\AI-Studio\\runtimes\\py312 environment",
        "probe": {
            "type": "command",
            "cmd": [PY, "-c", f"import {module} as m; print(getattr(m, '__version__', 'ok'))"],
            "expect": ".",
        },
    }


def file_stat(ident, name, category, license_name, path, note):
    return {
        "id": ident,
        "name": name,
        "category": category,
        "license": license_name,
        "cost": "local-weight",
        "source": path,
        "note": note,
        "probe": {"type": "file", "path": path, "min_bytes": 1_000_000_000},
    }


def http(ident, name, category, license_name, source, url):
    return {
        "id": ident,
        "name": name,
        "category": category,
        "license": license_name,
        "cost": "free-local",
        "source": source,
        "probe": {"type": "http", "url": url},
    }


def absent(ident, name, category, license_name, source, note):
    return {
        "id": ident,
        "name": name,
        "category": category,
        "license": license_name,
        "cost": "not-installed",
        "source": source,
        "note": note,
        "probe": {"type": "manual", "status": "AVAILABLE", "evidence": note},
    }


def rejected(ident, name, category, license_name, source, note):
    return {
        "id": ident,
        "name": name,
        "category": category,
        "license": license_name,
        "cost": "paid-or-restricted",
        "source": source,
        "note": note,
        "probe": {"type": "manual", "status": "REJECTED", "evidence": note},
    }


def deferred(ident, name, category, license_name, source, note):
    return {
        "id": ident,
        "name": name,
        "category": category,
        "license": license_name,
        "cost": "free-if-downloaded",
        "source": source,
        "note": note,
        "probe": {"type": "manual", "status": "CONDITIONAL", "evidence": note},
    }
