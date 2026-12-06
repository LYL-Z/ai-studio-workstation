# 许可证与费用

本次没有购买服务，没有调用按量 API，没有消耗即梦或剪映积分。

## 已安装并测量的免费本地组件

| 组件 | 许可证 | 费用 |
| --- | --- | --- |
| FFmpeg 8.1.1 Gyan full | GPL-3.0-or-later 构建 | 已安装，本地调用 |
| Blender 5.2.2 | GPL-2.0-or-later | 已安装 |
| Ollama 0.40.19 | MIT | 已安装；生成未跑 |
| uv | Apache-2.0 OR MIT | 已安装 |
| NumPy 2.5.5、SciPy 1.18.1、SymPy 1.14.0、pandas 3.1.2 | BSD | 装入 D 盘运行时 |
| Polars 2.2.0、DuckDB 2.0.1、Pillow 13.0.0 | MIT 或历史 MIT 许可 | 装入 D 盘运行时 |
| Matplotlib 3.11.2 | PSF-based | 装入 D 盘运行时 |
| OpenTimelineIO 0.18.1 | Apache-2.0 | 已写出时间线 |
| PySceneDetect 0.7.4 与 OpenCV 5.1.0.95 | BSD-3 与 Apache-2.0 | 已对成片运行 |

完整钉扎版本见 `runtimes\requirements.lock.txt`。

## 已存在但本次不调用的商业或受限项

| 项 | 处理 |
| --- | --- |
| fal、ElevenLabs、Descript | 插件或技能文件在 Cursor 缓存中。REJECTED，未发请求 |
| Remotion 运行时 | 技能文档在，运行时未装。公司场景可能需要付费许可 |
| MATLAB R2026a、WolframScript 15.0.1 | 商业软件已安装。只检查了文件，没有启动 |
| 即梦、剪映积分 | 未调用 |
| MiniMax、Qwen 权重 | 只登记路径和大小。再分发前要单独核对模型许可证 |

## 明确推迟

ACE-Step、Kokoro、faster-whisper、Demucs、comfy-mcp、Playwright MCP、HyperFrames CLI。前四项主要是为了避免大权重或大依赖下载。comfy-mcp 还涉及 AGPL。HyperFrames 代码本身是 Apache-2.0，CLI 留到下一阶段再装。
