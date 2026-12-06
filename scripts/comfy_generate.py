#!/usr/bin/env python3
"""
comfy_generate.py - submit a real Wan 2.1 text-to-video job to the local ComfyUI
and collect the rendered artefact.

Everything here is local and free: the workflow runs on D:\\ComfyUI with
wan2.1_t2v_1.3B_fp16.safetensors + umt5_xxl_fp8 text encoder + wan_2.1_vae.
No hosted partner model is called, so no credits are spent.

Usage:
    py -3.12 comfy_generate.py --prompt "..." --negative "..." \
        --width 832 --height 480 --length 49 --steps 20 --cfg 6 \
        --out D:\\AI-Studio\\outputs\\doubao\\film\\shots --prefix wan_shot02
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
import time
import urllib.error
import urllib.request
import uuid

HOST = "http://127.0.0.1:8188"


def post_json(path: str, payload: dict) -> dict:
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(HOST + path, data=data,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))


def get_json(path: str) -> dict:
    with urllib.request.urlopen(HOST + path, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))


def build_workflow(a) -> dict:
    """Wan 2.1 T2V graph. WanImageToVideo acts as the latent initialiser
    (no start_image supplied), which is the supported local T2V path."""
    return {
        "1": {"class_type": "UNETLoader",
              "inputs": {"unet_name": "wan2.1_t2v_1.3B_fp16.safetensors",
                         "weight_dtype": "default"}},
        "2": {"class_type": "CLIPLoader",
              "inputs": {"clip_name": "umt5_xxl_fp8_e4m3fn_scaled.safetensors",
                         "type": "wan"}},
        "3": {"class_type": "VAELoader",
              "inputs": {"vae_name": "wan_2.1_vae.safetensors"}},
        "4": {"class_type": "CLIPTextEncode",
              "inputs": {"text": a.prompt, "clip": ["2", 0]}},
        "5": {"class_type": "CLIPTextEncode",
              "inputs": {"text": a.negative, "clip": ["2", 0]}},
        "6": {"class_type": "WanImageToVideo",
              "inputs": {"positive": ["4", 0], "negative": ["5", 0], "vae": ["3", 0],
                         "width": a.width, "height": a.height,
                         "length": a.length, "batch_size": 1}},
        "7": {"class_type": "KSampler",
              "inputs": {"model": ["1", 0], "seed": a.seed, "steps": a.steps,
                         "cfg": a.cfg, "sampler_name": "euler", "scheduler": "simple",
                         "positive": ["6", 0], "negative": ["6", 1],
                         "latent_image": ["6", 2], "denoise": 1.0}},
        "8": {"class_type": "VAEDecode",
              "inputs": {"samples": ["7", 0], "vae": ["3", 0]}},
        "9": {"class_type": "CreateVideo",
              "inputs": {"images": ["8", 0], "fps": float(a.fps)}},
        "10": {"class_type": "SaveVideo",
               "inputs": {"video": ["9", 0], "filename_prefix": a.prefix,
                          "format": "auto", "codec": "h264"}},
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--prompt", required=True)
    ap.add_argument("--negative", default="blurry, low quality, watermark, text, distorted faces, jitter, static frame")
    ap.add_argument("--width", type=int, default=832)
    ap.add_argument("--height", type=int, default=480)
    ap.add_argument("--length", type=int, default=49)
    ap.add_argument("--fps", type=int, default=16)
    ap.add_argument("--steps", type=int, default=20)
    ap.add_argument("--cfg", type=float, default=6.0)
    ap.add_argument("--seed", type=int, default=20261206)
    ap.add_argument("--prefix", default="ai-studio/wan_t2v")
    ap.add_argument("--out", required=True)
    ap.add_argument("--timeout", type=int, default=900)
    args = ap.parse_args()

    wf = build_workflow(args)
    client_id = str(uuid.uuid4())
    t0 = time.time()
    try:
        resp = post_json("/prompt", {"prompt": wf, "client_id": client_id})
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        print(json.dumps({"stage": "submit", "ok": False, "http": e.code,
                          "body": body[:2000]}, ensure_ascii=False, indent=2))
        return 2

    prompt_id = resp.get("prompt_id")
    if not prompt_id:
        print(json.dumps({"stage": "submit", "ok": False, "response": resp}, ensure_ascii=False, indent=2))
        return 2
    print(f"[submit] prompt_id={prompt_id}")

    deadline = t0 + args.timeout
    hist = {}
    while time.time() < deadline:
        time.sleep(3)
        try:
            hist = get_json(f"/history/{prompt_id}")
        except Exception:
            continue
        if prompt_id in hist:
            entry = hist[prompt_id]
            status = entry.get("status", {})
            if status.get("status_str") == "success" or entry.get("outputs"):
                break
            if status.get("status_str") == "error":
                print(json.dumps({"stage": "execute", "ok": False, "status": status},
                                 ensure_ascii=False, indent=2)[:3000])
                return 3

    elapsed = round(time.time() - t0, 1)
    entry = hist.get(prompt_id, {})
    outputs = entry.get("outputs", {})
    produced = []
    for node_out in outputs.values():
        for key in ("videos", "gifs", "images"):
            for item in node_out.get(key, []) or []:
                produced.append(item)

    if not produced:
        print(json.dumps({"stage": "collect", "ok": False, "elapsed_s": elapsed,
                          "outputs": outputs, "status": entry.get("status")},
                         ensure_ascii=False, indent=2)[:3000])
        return 4

    os.makedirs(args.out, exist_ok=True)
    saved = []
    for item in produced:
        fname = item["filename"]
        sub = item.get("subfolder", "")
        src = os.path.join("D:\\ComfyUI\\ComfyUI\\output".replace("\\", os.sep), sub, fname)
        dst = os.path.join(args.out, fname)
        if os.path.exists(src):
            shutil.copy2(src, dst)
            saved.append({"file": dst, "bytes": os.path.getsize(dst)})
        else:
            saved.append({"file": src, "missing": True})

    print(json.dumps({"stage": "done", "ok": True, "prompt_id": prompt_id,
                      "elapsed_s": elapsed, "files": saved},
                     ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
