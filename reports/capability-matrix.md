# AI-Studio 能力矩阵

测量时间：2026-12-06T07:07:35.707769+00:00

状态只来自本机探针。`INSTALLED` 表示文件或程序在，但没有完成本阶段要求的运行验证。

| 状态 | 数量 |
| --- | ---: |
| VERIFIED | 24 |
| INSTALLED | 7 |
| AVAILABLE | 3 |
| CONDITIONAL | 6 |
| BLOCKED | 0 |
| REJECTED | 4 |
| MISSING | 0 |

| ID | 工具 | 类别 | 状态 | 许可证 / 费用 | 证据 |
| --- | --- | --- | --- | --- | --- |
| ffmpeg | FFmpeg 8.1.1 | video-post | VERIFIED | GPL-3.0-or-later (Gyan full build) / free-local | ffmpeg version 8.1.1-full_build-www.gyan.dev Copyright (c) 2000-2026 the FFmpeg developers built with gcc 15.2.0 (Rev13, Built by MSYS2 project) configuration: --enable-gpl --enabl |
| ffprobe | FFprobe | video-post | VERIFIED | GPL-3.0-or-later (same build as FFmpeg) / free-local | ffprobe version 8.1.1-full_build-www.gyan.dev Copyright (c) 2007-2026 the FFmpeg developers built with gcc 15.2.0 (Rev13, Built by MSYS2 project) configuration: --enable-gpl --enab |
| blender | Blender | 3d | VERIFIED | GPL-2.0-or-later / free-local | Blender 5.2.2 LTS 	build date: 2026-09-15 	build time: 01:37:04 	build commit date: 2026-09-14 	build commit time: 15:14 	build hash: d13f752e3b9c 	build branch: blender-v5.2-relea |
| comfy-desktop | Comfy Desktop | image-video | INSTALLED | Comfy Desktop installer; ComfyUI is GPL-3.0 / already-installed | D:\视频大模型\Comfy Desktop\Comfy Desktop.exe |
| ollama-binary | Ollama | local-model | INSTALLED | MIT / already-installed | D:\Ollama\ollama.exe |
| ollama-api | Ollama API | local-model | VERIFIED | MIT / free-local | {"models":[{"name":"qwen2.5:32b","model":"qwen2.5:32b","modified_at":"2026-06-07T03:27:42.4724158-07:00","size":19851349669,"digest":"9f13ba1299afea09d9a956fc6a85becc99115a6d596fae |
| git | Git | engineering | VERIFIED | GPL-2.0 / free-local | git version 2.56.0.windows.4 |
| gh | GitHub CLI | engineering | VERIFIED | MIT / free-local | gh version 2.96.0 (2026-07-02) https://github.com/cli/cli/releases/tag/v2.96.0 |
| node | Node.js | engineering | VERIFIED | MIT / free-local | v24.16.0 |
| npm | npm | engineering | VERIFIED | Artistic-2.0 / free-local | 11.13.0 |
| uv | uv | engineering | VERIFIED | Apache-2.0 OR MIT / free-local | uv 0.11.32 (3010295ae 2026-07-23 x86_64-pc-windows-msvc) |
| rustc | Rustc | engineering | VERIFIED | Apache-2.0 OR MIT / free-local | rustc 1.98.1 (48a229cea 2026-09-01) |
| docker | Docker | engineering | VERIFIED | Apache-2.0 / free-local | 29.9.3 |
| nvidia-smi | NVIDIA driver | compute | VERIFIED | NVIDIA proprietary driver / free-local | NVIDIA GeForce RTX 5090 Laptop GPU, 24463 MiB, 617.42 |
| py-numpy | NumPy | science | VERIFIED | BSD-3-Clause / free-local | 2.5.5 |
| py-scipy | SciPy | science | VERIFIED | BSD-3-Clause / free-local | 1.18.1 |
| py-sympy | SymPy | science | VERIFIED | BSD-3-Clause / free-local | 1.14.0 |
| py-pandas | pandas | science | VERIFIED | BSD-3-Clause / free-local | 3.1.2 |
| py-polars | Polars | science | VERIFIED | MIT / free-local | 2.2.0 |
| py-duckdb | DuckDB | science | VERIFIED | MIT / free-local | 2.0.1 |
| py-pil | Pillow | science | VERIFIED | MIT-CMU / free-local | 13.0.0 |
| py-matplotlib | Matplotlib | science | VERIFIED | PSF-based / free-local | 3.11.2 |
| py-opentimelineio | OpenTimelineIO | science | VERIFIED | Apache-2.0 / free-local | 0.18.1 |
| py-scenedetect | PySceneDetect | science | VERIFIED | BSD-3-Clause / free-local | 0.7.4 |
| minimax-h3-ref2va | MiniMax H3 ref2va int8 | local-model | INSTALLED | weight file present; license must be re-read before redistribution / local-weight | D:\视频大模型\MiniMaxH3模型和工作流\models\diffusion_models\minimax_h3_ref2va_int8_convrot.safetensors bytes=34038894550 |
| minimax-h3-pruned | MiniMax H3 pruned int8 | local-model | INSTALLED | weight file present; license must be re-read before redistribution / local-weight | D:\视频大模型\MiniMaxH3模型和工作流\models\diffusion_models\minimax_h3_fl2va_pruned_int8_convrot.safetensors bytes=20970379616 |
| lmstudio-qwen36-35b | LM Studio Qwen3.6 35B A3B Q4 | local-model | INSTALLED | local weight; model license stays with the publisher / local-weight | D:\LM\lmstudio-community\Qwen3.6-35B-A3B-GGUF\Qwen3.6-35B-A3B-Q4_K_M.gguf bytes=21166757728 |
| matlab | MATLAB R2026a | science | INSTALLED | MathWorks commercial license already installed / already-installed | D:\matlab\bin\matlab.exe |
| wolframscript | WolframScript | science | INSTALLED | Wolfram commercial license already installed / already-installed | C:\Program Files\Wolfram Research\WolframScript\wolframscript.exe |
| resolve | DaVinci Resolve | video-post | AVAILABLE | Blackmagic free edition is free to install; studio features are paid / not-installed | Not found on PATH or in the install census. |
| jianying-client | 剪映桌面客户端 | video-post | AVAILABLE | ByteDance product; plugin use can spend points / not-installed | JianyingHubMCP folder exists, but the editor executable was not found. No points were spent. |
| hyperframes-cli | HyperFrames CLI | video-post | AVAILABLE | Apache-2.0 / not-installed | Skill documents are installed for Grok and Codex. The CLI package was not installed in this phase. |
| remotion-runtime | Remotion runtime | video-post | REJECTED | Source-available; company use can require a paid license / paid-or-restricted | Not installed. Skill documents exist, but the license is not an unconditional free production runtime. |
| fal-api | fal generation API | image-video | REJECTED | Commercial API / paid-or-restricted | Plugin skills exist. No fal API call was made. |
| elevenlabs-api | ElevenLabs API | audio | REJECTED | Commercial API / paid-or-restricted | Plugin exists. No ElevenLabs call was made. |
| descript-api | Descript publish/edit API | video-post | REJECTED | Commercial SaaS / paid-or-restricted | Plugin exists. No Descript job was started. |
| ace-step | ACE-Step | audio | CONDITIONAL | MIT code; model weights are a separate download / free-if-downloaded | Not downloaded. Weight size conflicts with the no-large-download rule for this phase. |
| kokoro | Kokoro TTS | audio | CONDITIONAL | Apache-2.0 / free-if-downloaded | Not downloaded. The technical sample uses a procedural soundtrack instead. |
| faster-whisper | faster-whisper | audio | CONDITIONAL | MIT / free-if-downloaded | Package and model were not installed. FFmpeg was compiled with whisper support, which is not a model. |
| demucs | Demucs | audio | CONDITIONAL | MIT / free-if-downloaded | Not installed. No source stems required a separation pass. |
| comfy-mcp | comfy-mcp | mcp | CONDITIONAL | AGPL-3.0-or-later OR commercial / free-if-downloaded | Not installed. AGPL network obligations and a live Comfy generation were out of scope for this phase. |
| playwright-mcp | Playwright MCP | browser | CONDITIONAL | Apache-2.0 / free-if-downloaded | Not installed. Grok already has a browser MCP namespace; that namespace was not exercised as a product test in this phase. |
| coordination | Task claim and file lock | coordination | VERIFIED | AI-Studio first-party / free-local | {"claimed": "claimed", "done": "done", "lock_released": true} |
| studio-mcp | AI-Studio stdio MCP | mcp | VERIFIED | AI-Studio first-party / free-local | {"ok": true, "server": {"name": "ai-studio", "version": "0.1.0"}, "tools": ["studio_gpu_status", "studio_create_task", "studio_claim_task", "studio_complete_task", "studio_get_task |
