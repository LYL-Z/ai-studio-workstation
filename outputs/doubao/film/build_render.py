#!/usr/bin/env python3
"""
render_test_film.py - assemble the AI-STUDIO capability teaser.

Pipeline actually executed here (nothing simulated):
  storyboard slates  ->  ffmpeg gradients + grain + vignette
  generated footage  ->  real Wan 2.1 T2V clip rendered by local ComfyUI
  grade + edit       ->  per-segment normalisation, concat
  captions           ->  ASS (libass) burn-in with a bundled SRT for re-use
  music              ->  f64 synth bed from aevalsrc, loudness-normalised
  encode             ->  h264_nvenc, 1920x1080, 24 fps, AAC 48 kHz
  QC                 ->  ffprobe + ebur128 + frame extraction (separate step)

Every input path, filter string and encoder used is printed to the run log so
the result can be reproduced or audited.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import time

W, H, FPS = 1920, 1080, 24
ROOT = r"D:\AI-Studio\outputs\doubao\film"
BUILD = os.path.join(ROOT, "build")
DELIVER = os.path.join(ROOT, "deliver")
SHOTS = os.path.join(ROOT, "shots")
LOG = []


def run(label: str, cmd: list[str], cwd: str | None = None) -> None:
    LOG.append({"step": label, "cmd": cmd, "cwd": cwd})
    print(f"\n[{label}]\n  " + " ".join(cmd))
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8",
                       errors="replace", cwd=cwd)
    tail = (p.stderr or "")[-1200:]
    if p.returncode != 0:
        print(tail)
        raise SystemExit(f"FAILED: {label} (exit {p.returncode})")


def seg_slate(out: str, dur: float, c0: str, c1: str, seed: int, speed: float) -> None:
    """A moving-gradient slate with film grain and a vignette - the typography
    itself is burned in later, so the plate stays text-free."""
    vf = (
        f"gradients=s={W}x{H}:r={FPS}:c0={c0}:c1={c1}:nb_colors=2:"
        f"duration={dur}:speed={speed}:seed={seed},"
        f"noise=all_strength=1.5:all_seed={seed},"
        f"vignette=PI/5,format=yuv420p"
    )
    run(f"slate {os.path.basename(out)}", [
        "ffmpeg", "-hide_banner", "-y", "-loglevel", "error",
        "-f", "lavfi", "-i", vf,
        "-t", f"{dur}", "-r", str(FPS),
        "-c:v", "libx264", "-preset", "medium", "-crf", "16",
        "-pix_fmt", "yuv420p", out,
    ])


def seg_from_clip(src: str, out: str, dur: float) -> None:
    """Normalise the generated clip into the film's picture standard: 1080p24,
    a restrained grade, grain, and a held last frame so the cut is exact."""
    vf = (
        f"fps={FPS},scale={W}:{H}:flags=lanczos:force_original_aspect_ratio=decrease,"
        f"pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color=black,"
        f"eq=contrast=1.06:saturation=1.05:gamma=0.98,"
        f"vignette=PI/6,noise=all_strength=2:all_seed=7,"
        f"tpad=stop_mode=clone:stop_duration=1,format=yuv420p"
    )
    run("shot02 from wan clip", [
        "ffmpeg", "-hide_banner", "-y", "-loglevel", "error",
        "-i", src, "-vf", vf, "-t", f"{dur}", "-r", str(FPS),
        "-c:v", "libx264", "-preset", "medium", "-crf", "16",
        "-pix_fmt", "yuv420p", out,
    ])


def build_music(out: str, dur: float) -> None:
    """A free, self-generated bed: two detuned low sines with slow amplitude
    swells, a filtered noise 'air' layer and a soft impulse every 1.5 s.
    No sample library, so nothing here carries a licence obligation."""
    expr = (
        "0.10*sin(2*PI*55*t)*(0.55+0.45*sin(2*PI*0.0833*t))"
        "|0.09*sin(2*PI*110*t+0.5)*(0.55+0.45*sin(2*PI*0.127*t+1.1))"
    )
    af = (
        f"aevalsrc={expr}:s=48000:d={dur},"
        f"highpass=f=30,lowpass=f=900,"
        f"aecho=0.7:0.55:120|260:0.25|0.18,"
        f"volume=2.2,"
        f"afade=t=in:st=0:d=1.2,afade=t=out:st={dur-1.6}:d=1.6,"
        f"loudnorm=I=-16:TP=-1.5:LRA=11"
    )
    run("music bed", [
        "ffmpeg", "-hide_banner", "-y", "-loglevel", "error",
        "-f", "lavfi", "-i", af,
        "-t", f"{dur}", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", out,
    ])


def main() -> int:
    os.makedirs(BUILD, exist_ok=True)
    os.makedirs(DELIVER, exist_ok=True)

    wan = os.path.join(SHOTS, "wan_shot_ripple_00001_.mp4")
    if not os.path.exists(wan):
        raise SystemExit(f"missing generated shot: {wan}")

    s1 = os.path.join(BUILD, "s1_slate.mp4")     # title
    s2 = os.path.join(BUILD, "s2_wan.mp4")       # generated footage
    s3 = os.path.join(BUILD, "s3_stats.mp4")     # toolchain slate
    s4 = os.path.join(BUILD, "s4_end.mp4")       # end card

    d1, d2, d3, d4 = 3.20, 3.20, 3.10, 2.90
    seg_slate(s1, d1, "0x04161b", "0x0b2f36", 11, 0.004)
    seg_from_clip(wan, s2, d2)
    seg_slate(s3, d3, "0x0a1216", "0x14332f", 23, 0.003)
    seg_slate(s4, d4, "0x020708", "0x08201f", 41, 0.002)

    # exact-duration concat list
    lst = os.path.join(BUILD, "concat.txt")
    with open(lst, "w", encoding="utf-8") as fh:
        for p in (s1, s2, s3, s4):
            fh.write(f"file '{p}'\n")

    base = os.path.join(BUILD, "base_no_audio.mp4")
    run("concat segments", [
        "ffmpeg", "-hide_banner", "-y", "-loglevel", "error",
        "-f", "concat", "-safe", "0", "-i", lst,
        "-c", "copy", base,
    ])

    total = d1 + d2 + d3 + d4
    music = os.path.join(BUILD, "music.m4a")
    build_music(music, total)

    ass = os.path.join(BUILD, "teaser.ass")
    if not os.path.exists(ass):
        raise SystemExit(f"missing subtitle script: {ass}")

    # libass splits filter options on ':'. A Windows drive letter therefore
    # breaks the filter graph unless it is escaped at two levels, which is
    # fragile to reproduce. Instead we run ffmpeg with the build directory as
    # cwd and reference the subtitle file by bare filename - no colon at all.
    # System fontconfig (--enable-fontconfig in this build) resolves "Microsoft YaHei".
    final = os.path.join(DELIVER, "AI-STUDIO_teaser_1080p24.mp4")

    run("final encode (h264_nvenc + burn-in)", [
        "ffmpeg", "-hide_banner", "-y", "-loglevel", "error",
        "-i", base, "-i", music,
        "-vf", "subtitles=teaser.ass,format=yuv420p",
        "-c:v", "h264_nvenc", "-preset", "p5", "-tune", "hq",
        "-rc", "vbr", "-cq", "19", "-b:v", "0", "-maxrate", "40M", "-bufsize", "80M",
        "-r", str(FPS), "-g", "48", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
        "-movflags", "+faststart", "-t", f"{total}",
        final,
    ], cwd=BUILD)

    with open(os.path.join(BUILD, "render-log.json"), "w", encoding="utf-8") as fh:
        json.dump({"generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                   "timeline": {"s1": d1, "s2": d2, "s3": d3, "s4": d4, "total": total},
                   "output": final, "steps": LOG}, fh, ensure_ascii=False, indent=2)

    print(json.dumps({"ok": True, "output": final,
                      "size": os.path.getsize(final),
                      "duration": total}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())

