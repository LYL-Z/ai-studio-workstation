# 阶段状态

测量时间以 `reports\verification.json` 和 `reports\ollama-smoke.json` 为准。下文不把未运行的能力写成已完成。

## 已完成

- 硬件、已装软件、四个客户端进程和本地权重的普查。
- `D:\AI-Studio` 工作站、任务锁、GPU 租约和 stdio MCP。MCP 握手、工具列表和 `studio_gpu_status` 已在本机子进程里跑通。
- Python 3.12 运行时。NumPy、SymPy、DuckDB、Pillow 的烟雾测试通过，800×800 矩阵乘用时 0.006738 秒。
- Blender 5.2.2 渲染 192 帧。FFmpeg NVENC 输出通过质检。
- OpenTimelineIO 写出 `timeline.otio`。PySceneDetect 对成片执行完成，内容检测没有切点，符合这一条连续镜头。
- 三份交接文件和对应技能包已放在磁盘上。它们还没有被另外三个客户端执行。

最近一次工具探针计数：VERIFIED 24，INSTALLED 7，AVAILABLE 3，CONDITIONAL 6，REJECTED 4。

## 技术样片

| 项 | 测量值 |
| --- | --- |
| 文件 | `projects\trailer-tech-sample\deliverables\ai-studio-signal-tech-sample.mp4` |
| 大小 | 1,813,767 字节 |
| 时长 | 20.0 秒 |
| 画面 | H.264，1920×1080，24/1 |
| 声音 | AAC，48000 Hz，立体声 |
| 响度观察 | FFmpeg volumedetect：mean -12.8 dB，max -5.0 dB。这不是 BS.1770 LUFS |
| 画面来源 | Blender Workbench，35 mm，192 帧后定格 12 秒并叠加字幕 |
| 未使用 | 付费生成、Comfy 工作流、语音合成、下载的音乐模型 |

任务 `trailer-tech-sample` 已由 grok-build 认领并标成 done。

## 有意未做

- 没有调用 fal、ElevenLabs、Descript、即梦或剪映。
- 没有把 31.7 GB 的 MiniMax H3 权重送去推理。24 GB 显存装不下完整权重。
- Ollama 的 `/api/tags` 已确认 `qwen2.5:32b` 和 `qwen3.6:latest`。生成测试被拒绝：当时空闲显存只有 6106 MB，门槛是 20000 MB。
- 没有安装 HyperFrames CLI、Playwright MCP、comfy-mcp、ACE-Step、Kokoro、faster-whisper 或 Demucs。
- Remotion 运行时没有安装。它的公司使用条款不是无条件免费。
- DaVinci Resolve 和剪映主程序没有在安装清单或约定路径里找到。`C:\Users\Lenovo\AppData\Local\JianyingHubMCP` 存在，其中的密钥文件没有读取。
- MATLAB 和 WolframScript 只确认了可执行文件，没有启动。
- 全局 Cursor MCP 里已有 math、MATLAB、engineering-desktop、armorbreak 配置。这些服务器本次没有逐个握手。
- 项目级 `mcp.json` 已写入，当前会话的工具列表没有重新加载，所以不能声称 IDE 已经把它显示出来。stdio 子进程握手是独立证据。
- WorkBuddy、豆包个人和豆包企业的内部数据库没有修改。

## 下一阶段

1. WorkBuddy、豆包个人、豆包企业各自按交接文件做本端安装和回传。
2. 显存空闲超过 20 GB 后再跑 `scripts\ollama_smoke.py`。
3. 若要做生成式镜头，先确认 Comfy 工作流不会自动下载权重，并且显存租约可用。
4. HyperFrames CLI 可以随后装到 D 盘；安装前复查 Apache-2.0 和依赖体积。
