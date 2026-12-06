#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Deterministic, fully local trailer renderer. No API keys, no paid services.

Inputs : storyboard.json
Outputs: frames/shot_XX.mp4, subtitles/trailer.zh.ass, audio/bgm.wav,
         output/workbuddy/trailer-v1.mp4, ../../logs/trailer-render.log
"""
import json
import os
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.abspath(__file__))
STORY = os.path.join(ROOT, "storyboard.json")
LOG = os.path.join(os.path.dirname(ROOT), "logs", "trailer-render.log")
os.makedirs(os.path.dirname(LOG), exist_ok=True)

_fh = open(LOG, "a", encoding="utf-8")


def log(msg):
    line = "[%s] %s" % (time.strftime("%Y-%m-%dT%H:%M:%S"), msg)
    print(line)
    _fh.write(line + "\n")
    _fh.flush()


def run(cmd, desc, check=True):
    log("RUN %s :: %s" % (desc, " ".join(cmd)))
    p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    tail = (p.stderr or "")[-1200:]
    log("EXIT %s rc=%s stderr_tail=%s" % (desc, p.returncode, tail.replace("\n", " | ")))
    if check and p.returncode != 0:
        raise RuntimeError("%s failed: %s" % (desc, tail))
    return p


def esc(text):
    return text.replace("\\", "\\\\").replace(":", "\\:").replace("'", "")


def make_ass(subtitles):
    path = os.path.join(ROOT, "subtitles", "trailer.zh.ass")
    os.makedirs(os.path.dirname(path), exist_ok=True)

    def ts(sec):
        h = int(sec // 3600)
        m = int((sec % 3600) // 60)
        s = sec % 60
        return "%d:%02d:%05.2f" % (h, m, s)

    lines = [
        "[Script Info]", "ScriptType: v4.00+", "PlayResX: 1920", "PlayResY: 1080",
        "WrapStyle: 2", "ScaledBorderAndShadow: yes", "",
        "[V4+ Styles]",
        "Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding",
        "Style: Default,Noto Sans SC,46,&H00FFFFFF,&H000000FF,&H00101820,&H80000000,-1,0,0,0,100,100,0,0,1,2,1,2,120,120,70,1",
        "", "[Events]",
        "Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text",
    ]
    for item in subtitles:
        lines.append("Dialogue: 0,%s,%s,Default,,0,0,0,,%s" %
                     (ts(item["start"]), ts(item["end"]), item["text"]))
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    log("ASS written: %s (%d cues)" % (path, len(subtitles)))
    return path


def render_shots(shots, spec):
    outdir = os.path.join(ROOT, "frames")
    os.makedirs(outdir, exist_ok=True)
    paths = []
    for shot in shots:
        src = shot["source"]
        title = esc(shot["title"])
        sub = esc(shot["subtitle"])
        vf = (
            "drawtext=fontfile=assets/font.ttf:text='%s':fontsize=88:fontcolor=white:"
            "x=(w-text_w)/2:y=(h-text_h)/2-70:enable='between(t,0.3,3.9)',"
            "drawtext=fontfile=assets/font.ttf:text='%s':fontsize=40:fontcolor=0xD8E6F2:"
            "x=(w-text_w)/2:y=(h-text_h)/2+45:enable='between(t,0.5,3.9)',"
            "noise=alls=3:allf=t,format=yuv420p"
        ) % (title, sub)
        out = os.path.join(outdir, "shot_%02d.mp4" % shot["id"])
        cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
               "-f", "lavfi", "-i", src,
               "-vf", vf, "-t", str(spec["shot_duration_sec"]),
               "-r", str(spec["fps"]), "-c:v", "libx264", "-preset", "veryfast",
               "-crf", "18", "-pix_fmt", "yuv420p", out]
        run(cmd, "shot_%02d" % shot["id"])
        paths.append(out)
    return paths


def composite(paths, ass_path, spec):
    n = len(paths)
    dur = spec["shot_duration_sec"]
    tr = spec["transition_sec"]
    total = n * dur - (n - 1) * tr
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"]
    for p in paths:
        cmd += ["-i", p]
    expr = (
        "0.10*sin(2*PI*55*t)+0.06*sin(2*PI*82.41*t)+0.035*sin(2*PI*110*t)"
        "+0.09*sin(2*PI*220*t)*exp(-mod(t,1.0)*8)"
    )
    cmd += ["-f", "lavfi", "-i", "aevalsrc='%s':s=48000:d=%.3f" % (expr, total)]

    fc = []
    prev = "0:v"
    for i in range(1, n):
        offset = i * (dur - tr)
        out = "v%02d" % i
        fc.append("[%s][%d:v]xfade=transition=fade:duration=%.2f:offset=%.2f[%s]" %
                  (prev, i, tr, offset, out))
        prev = out
    fc.append("[%s]eq=saturation=0.72:contrast=1.08:brightness=-0.02,"
              "vignette=PI/5,ass=%s[vout]" % (prev, "subtitles/trailer.zh.ass"))
    fc.append("[%d:a]loudnorm=I=-16:TP=-3:LRA=11,atrim=0:%.3f,"
              "asetpts=PTS-STARTPTS,aresample=48000[aout]" % (n, total))

    outdir = os.path.join(ROOT, "output", "workbuddy")
    os.makedirs(outdir, exist_ok=True)
    out = os.path.join(outdir, "trailer-final.mp4")
    cmd += ["-filter_complex", ";".join(fc), "-map", "[vout]", "-map", "[aout]",
            "-c:v", "h264_nvenc", "-preset", "p4", "-cq", "20", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
            "-t", "%.3f" % total, out]
    try:
        run(cmd, "composite-nvenc")
    except RuntimeError:
        log("NVENC path failed; falling back to libx264")
        cmd[cmd.index("h264_nvenc")] = "libx264"
        cmd[cmd.index("p4")] = "medium"
        cmd[cmd.index("cq")] = "crf"
        cmd[cmd.index("20")] = "18"
        run(cmd, "composite-libx264")
    return out, total


def main():
    with open(STORY, encoding="utf-8") as fh:
        story = json.load(fh)
    log("START trailer build: %s" % story["title"])
    paths = render_shots(story["shots"], story["spec"])
    make_ass(story["subtitles"])
    out, total = composite(paths, None, story["spec"])
    log("DONE %s expected_duration=%.3f" % (out, total))
    print(json.dumps({"output": out, "expected_duration": total}, ensure_ascii=False))


if __name__ == "__main__":
    main()
