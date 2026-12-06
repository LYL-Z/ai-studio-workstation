# GPU 与模型

测量时驱动 617.42，显存总量 24463 MiB。

| 时刻 | 已用 | 说明 |
| --- | ---: | --- |
| 本轮开始 | 7735 MiB | 利用率 1% |
| ComfyUI 启动后、未加载扩散模型 | 8674 MiB | 利用率 1% |

没有做扩散采样，因此没有推理耗时、显存峰值或 OOM 恢复数据。把别人报告里的 25.4 秒 SDXL 数字再写一遍，不会变成新的基准。

## 现场模型列表

ComfyUI `object_info/UNETLoader` 返回 5 个权重，其中包含：

- `wan2.1_t2v_1.3B_fp16.safetensors`
- `qwen_image_2512_fp8_e4m3fn.safetensors`
- `qwen_image_edit_2511_fp8mixed.safetensors`
- `flux-2-klein-4b-fp8.safetensors`

Qwen 能被列出来，是因为 `extra_model_paths.yaml` 增加了 `D:/Jiuxiao-Lab/Models/ComfyUI`。启动日志有对应的 `Adding extra search path`。Lightning 4-step LoRA 不在 `D:\AI_Models\loras`（0 个文件），所以依赖该 LoRA 的模板仍然不能跑。标准权重路径已经可见。

Wan 2.1 的三件套在 `D:\AI_Models`：扩散 2.64 GB、VAE 0.24 GB、umt5 fp8 6.27 GB。`scripts\comfy_generate.py` 可以提交，本轮没有执行它。

Ollama 生成仍受第一轮记录约束：空闲显存曾只剩 6106 MB。本轮没有加载 32B。

ComfyUI 进程留在 `127.0.0.1:8188`，使用原来的 `.venv`（Python 3.13.12，日志中的版本 0.30.1）。没有更换 PyTorch。GPU 锁已释放。
