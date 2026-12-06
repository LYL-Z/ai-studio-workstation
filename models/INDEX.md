# 模型索引

权重没有复制。生成式推理本次没有运行。

| 位置 | 观察 | 状态 |
| --- | --- | --- |
| Ollama `qwen2.5:32b` | API 返回约 19,851,349,669 字节，Q4_K_M | 已登记。生成被显存门槛拒绝 |
| Ollama `qwen3.6:latest` | `ollama list` 显示约 23 GB | 已登记，未加载 |
| `D:\视频大模型\...\minimax_h3_ref2va_int8_convrot.safetensors` | 34,038,894,550 字节 | 大于 24 GB 显存，未推理 |
| `D:\视频大模型\...\minimax_h3_fl2va_pruned_int8_convrot.safetensors` | 20,970,379,616 字节 | 未推理 |
| `D:\LM\lmstudio-community\...\Qwen3.6-35B-A3B-Q4_K_M.gguf` | 21,166,757,728 字节 | 未加载 |
| LM Studio 中另一个文件名宣传无审查或越狱变体的权重 | 存在于 `D:\LM` | 排除出默认路由，未加载 |

Ollama 程序在 `D:\Ollama\ollama.exe`，版本 0.40.19。清单接口在测量时可用。拒绝记录见 `reports\ollama-smoke.json`。

Comfy Desktop 在 `D:\视频大模型\Comfy Desktop`。另一个 ComfyUI 目录在 `D:\ComfyUI`，测量时有 `standalone-env\python.exe` 进程。没有向它提交工作流。
