"""Render the 20 second technical sample from Blender frames and FFmpeg."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
from pathlib import Path

from .logutil import log_event, utc_now, write_json
from .paths import (
    BLENDER,
    FONT_LATIN,
    FONT_UI,
    LOGS,
    TRAILER,
    TRAILER_DELIVERY,
    TRAILER_FRAMES,
    VENV_PYTHON,
    ensure_tree,
)

HOLD_SECONDS = 12
FPS = 24
FRAME_END = 192
OUTPUT_NAME = "ai-studio-signal-tech-sample.mp4"


def _run(command: list[str], log_name: str, timeout: int) -> subprocess.CompletedProcess[str]:
    LOGS.mkdir(parents=True, exist_ok=True)
    completed = subprocess.run(
        command,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
        check=False,
    )
    log_path = LOGS / log_name
    log_path.write_text(
        "$ " + " ".join(command) + "\n\n" + completed.stdout + "\n" + completed.stderr,
        encoding="utf-8",
    )
    return completed


def render_blender(frame_end: int = FRAME_END) -> dict:
    ensure_tree()
    TRAILER_FRAMES.mkdir(parents=True, exist_ok=True)
    script = TRAILER / "blender" / "render_signal.py"
    env = dict(os.environ)
    env["AI_STUDIO_FRAME_END"] = str(frame_end)
    env["AI_STUDIO_FRAMES"] = str(TRAILER_FRAMES)
    command = [str(BLENDER), "--background", "--python-exit-code", "1", "--python", str(script)]
    log_path = LOGS / "blender-tech-sample.log"
    completed = subprocess.run(
        command,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=1800,
        check=False,
        env=env,
    )
    log_path.write_text(completed.stdout + "\n" + completed.stderr, encoding="utf-8")
    expected = TRAILER_FRAMES / f"frame_{frame_end:04d}.png"
    return {
        "returncode": completed.returncode,
        "frame": str(expected),
        "frame_exists": expected.exists(),
        "frame_bytes": expected.stat().st_size if expected.exists() else 0,
        "log": str(log_path),
    }


def _drawtext(text: str, size: int, y: int, start: float, end: float, font: Path) -> str:
    fontfile = str(font).replace("\\", "/").replace(":", "\\:")
    safe = text.replace(":", "\\:").replace("%", "\\%")
    return (
        f"drawtext=fontfile='{fontfile}':text='{safe}':fontsize={size}:"
        "fontcolor=0xF4F0E6:x=(w-text_w)/2:y="
        f"{y}:enable='between(t\\,{start}\\,{end})'"
    )


def assemble(picture_source: str) -> Path:
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise RuntimeError("ffmpeg is not on PATH")
    output = TRAILER_DELIVERY / OUTPUT_NAME
    output.parent.mkdir(parents=True, exist_ok=True)
    duration = FRAME_END / FPS + HOLD_SECONDS
    titles = ",".join(
        [
            _drawtext("AI-STUDIO", 78, 760, 1.0, 7.6, FONT_LATIN),
            _drawtext("SIGNAL", 34, 860, 1.8, 7.6, FONT_LATIN),
            _drawtext("35mm    24 fps    2.39:1", 28, 790, 8.3, 14.4, FONT_LATIN),
            _drawtext("技术样片", 64, 760, 14.8, 19.4, FONT_UI),
            _drawtext("本地三维渲染与编码", 28, 850, 16.0, 19.4, FONT_UI),
        ]
    )
    filtergraph = (
        f"[0:v]tpad=stop_mode=clone:stop_duration={HOLD_SECONDS},fps={FPS},"
        "eq=contrast=1.05:saturation=0.88:brightness=-0.015,"
        "drawbox=x=0:y=0:w=iw:h=138:color=black:t=fill,"
        "drawbox=x=0:y=ih-138:w=iw:h=138:color=black:t=fill,"
        f"{titles},format=yuv420p[v];"
        "[1:a]volume=0.045[a1];"
        "[2:a]volume=0.02[a2];"
        "[3:a]lowpass=f=160,volume=0.025[a3];"
        "[a1][a2][a3]amix=inputs=3:normalize=0,"
        "afade=t=in:st=0:d=1.2,afade=t=out:st=18.2:d=1.8,"
        "loudnorm=I=-16:TP=-1.5:LRA=11,"
        "aformat=sample_rates=48000:channel_layouts=stereo[a]"
    )
    picture = [
        ffmpeg,
        "-y",
        "-hide_banner",
        "-framerate",
        str(FPS),
        "-start_number",
        "1",
        "-i",
        str(TRAILER_FRAMES / "frame_%04d.png"),
    ]
    audio = [
        "-f",
        "lavfi",
        "-t",
        f"{duration:.3f}",
        "-i",
        "sine=frequency=36.7:sample_rate=48000",
        "-f",
        "lavfi",
        "-t",
        f"{duration:.3f}",
        "-i",
        "sine=frequency=55:sample_rate=48000",
        "-f",
        "lavfi",
        "-t",
        f"{duration:.3f}",
        "-i",
        "anoisesrc=color=brown:sample_rate=48000:amplitude=0.2",
    ]
    encode = [
        "-filter_complex",
        filtergraph,
        "-map",
        "[v]",
        "-map",
        "[a]",
        "-c:v",
        "h264_nvenc",
        "-preset",
        "p5",
        "-tune",
        "hq",
        "-rc",
        "vbr",
        "-cq",
        "18",
        "-pix_fmt",
        "yuv420p",
        "-c:a",
        "aac",
        "-b:a",
        "192k",
        "-movflags",
        "+faststart",
        "-r",
        str(FPS),
        "-t",
        f"{duration:.3f}",
        str(output),
    ]
    completed = _run(picture + audio + encode, "ffmpeg-tech-sample.log", timeout=600)
    if completed.returncode != 0:
        encode[encode.index("h264_nvenc")] = "libx264"
        encode.insert(encode.index("libx264") + 1, "-crf")
        encode.insert(encode.index("-crf") + 1, "18")
        for flag in ("-preset", "p5", "-tune", "hq", "-rc", "vbr", "-cq", "18"):
            if flag in encode:
                index = encode.index(flag)
                del encode[index : index + 2]
        completed = _run(picture + audio + encode, "ffmpeg-tech-sample-x264.log", timeout=900)
        if completed.returncode != 0:
            raise RuntimeError(f"ffmpeg failed, see {LOGS / 'ffmpeg-tech-sample-x264.log'}")
    write_sidecar(output, picture_source, duration)
    return output


def write_sidecar(output: Path, picture_source: str, duration: float) -> None:
    brief = {
        "title": "SIGNAL",
        "purpose": "technical sample of the local picture, edit, grade, mix, and encode path",
        "picture_source": picture_source,
        "not_included": [
            "no paid image or video API",
            "no ComfyUI generation",
            "no speech synthesis",
            "soundtrack is a procedural drone, not a downloaded music model",
        ],
        "shot": {
            "lens_mm": 35,
            "sensor_width_mm": 36,
            "fps": FPS,
            "resolution": "1920x1080",
            "exhibition_aspect": "2.39:1 letterbox inside 16:9",
            "duration_seconds": duration,
            "animated_frames": FRAME_END,
            "hold_seconds": HOLD_SECONDS,
        },
        "created_at": utc_now(),
    }
    write_json(TRAILER / "creative-brief.json", brief)
    srt = TRAILER / "subtitles.srt"
    srt.write_text(
        "\n".join(
            [
                "1",
                "00:00:01,000 --> 00:00:07,600",
                "AI-STUDIO",
                "",
                "2",
                "00:00:08,300 --> 00:00:14,400",
                "35mm · 24 fps · 2.39:1",
                "",
                "3",
                "00:00:14,800 --> 00:00:19,400",
                "技术样片",
                "",
            ]
        ),
        encoding="utf-8",
    )


def probe(output: Path) -> dict:
    ffprobe = shutil.which("ffprobe")
    if not ffprobe:
        raise RuntimeError("ffprobe is not on PATH")
    completed = _run(
        [
            ffprobe,
            "-v",
            "error",
            "-show_entries",
            "format=duration,size,bit_rate:stream=codec_name,codec_type,width,height,avg_frame_rate,sample_rate,channels",
            "-of",
            "json",
            str(output),
        ],
        "ffprobe-tech-sample.log",
        timeout=60,
    )
    data = json.loads(completed.stdout or "{}")
    video = next(stream for stream in data.get("streams", []) if stream.get("codec_type") == "video")
    audio = next(stream for stream in data.get("streams", []) if stream.get("codec_type") == "audio")
    duration = float(data["format"]["duration"])
    rate = video.get("avg_frame_rate", "0/1")
    num, den = rate.split("/")
    fps = float(num) / float(den) if float(den) else 0
    checks = {
        "h264": video.get("codec_name") == "h264",
        "1920x1080": video.get("width") == 1920 and video.get("height") == 1080,
        "fps_24": abs(fps - 24) < 0.05,
        "duration_15_to_30": 15 <= duration <= 30,
        "aac": audio.get("codec_name") == "aac",
        "file_nonzero": output.stat().st_size > 100_000,
    }
    report = {
        "measured_at": utc_now(),
        "path": str(output),
        "bytes": output.stat().st_size,
        "duration_seconds": duration,
        "fps": fps,
        "video": video,
        "audio": audio,
        "checks": checks,
        "passed": all(checks.values()),
    }
    write_json(TRAILER / "qc-report.json", report)
    return report


def write_timeline(output: Path, duration: float) -> dict:
    if not VENV_PYTHON.exists():
        return {"status": "BLOCKED", "evidence": "venv python missing"}
    script = TRAILER / "make_timeline.py"
    script.write_text(
        "\n".join(
            [
                "import sys",
                "import opentimelineio as otio",
                "timeline = otio.schema.Timeline(name='AI-STUDIO SIGNAL')",
                "video = otio.schema.Track(name='picture', kind=otio.schema.TrackKind.Video)",
                "audio = otio.schema.Track(name='procedural-mix', kind=otio.schema.TrackKind.Audio)",
                "seconds = float(sys.argv[2])",
                "media = otio.schema.ExternalReference(target_url=sys.argv[1])",
                "span = otio.opentime.TimeRange(",
                "    start_time=otio.opentime.RationalTime(0, 24),",
                "    duration=otio.opentime.from_seconds(seconds, 24),",
                ")",
                "video.append(otio.schema.Clip(name='signal-picture', media_reference=media, source_range=span))",
                "audio.append(otio.schema.Clip(name='signal-mix', media_reference=media, source_range=span))",
                "timeline.tracks.append(video)",
                "timeline.tracks.append(audio)",
                "destination = sys.argv[3]",
                "otio.adapters.write_to_file(timeline, destination)",
                "print(destination)",
            ]
        ),
        encoding="utf-8",
    )
    destination = TRAILER / "timeline.otio"
    completed = _run(
        [str(VENV_PYTHON), str(script), str(output), f"{duration:.6f}", str(destination)],
        "opentimelineio.log",
        timeout=60,
    )
    return {
        "status": "VERIFIED" if completed.returncode == 0 and destination.exists() else "BLOCKED",
        "path": str(destination),
        "evidence": (completed.stdout + completed.stderr)[-500:],
    }


def detect_scenes(output: Path) -> dict:
    if not VENV_PYTHON.exists():
        return {"status": "BLOCKED", "evidence": "venv python missing"}
    script = TRAILER / "detect_scenes.py"
    script.write_text(
        "\n".join(
            [
                "import json, sys",
                "from scenedetect import ContentDetector, SceneManager, open_video",
                "video = open_video(sys.argv[1])",
                "manager = SceneManager()",
                "manager.add_detector(ContentDetector(threshold=27.0))",
                "manager.detect_scenes(video)",
                "scenes = manager.get_scene_list()",
                "print(json.dumps({'scene_count': len(scenes)}))",
            ]
        ),
        encoding="utf-8",
    )
    completed = _run([str(VENV_PYTHON), str(script), str(output)], "scenedetect.log", timeout=180)
    if completed.returncode != 0:
        return {"status": "BLOCKED", "evidence": (completed.stderr or completed.stdout)[-500:]}
    payload = json.loads(completed.stdout.strip().splitlines()[-1])
    payload["status"] = "VERIFIED"
    write_json(TRAILER / "scenes.json", payload)
    return payload


def extract_stills() -> None:
    ffmpeg = shutil.which("ffmpeg")
    stills = TRAILER / "stills"
    stills.mkdir(parents=True, exist_ok=True)
    for frame in (1, 96, 192):
        _run(
            [
                ffmpeg,
                "-y",
                "-hide_banner",
                "-i",
                str(TRAILER_FRAMES / f"frame_{frame:04d}.png"),
                str(stills / f"frame-{frame:04d}.jpg"),
            ],
            f"still-{frame}.log",
            timeout=60,
        )


def render() -> dict:
    ensure_tree()
    blender_result = render_blender(FRAME_END)
    if not blender_result["frame_exists"]:
        raise RuntimeError(f"Blender did not write the last frame: {blender_result}")
    output = assemble("blender-workbench+ffmpeg")
    qc = probe(output)
    timeline = write_timeline(output, qc["duration_seconds"])
    scenes = detect_scenes(output)
    extract_stills()
    report = {
        "output": str(output),
        "blender": blender_result,
        "qc": qc,
        "timeline": timeline,
        "scenes": scenes,
    }
    write_json(TRAILER / "render-report.json", report)
    log_event("trailer.render", passed=qc["passed"], output=str(output))
    return report
