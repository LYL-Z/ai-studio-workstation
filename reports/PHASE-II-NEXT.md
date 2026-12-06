# 下一步

1. 在 `locks\gpu.lock` 空闲且 `nvidia-smi` 空闲显存大于约 16 GB 时，提交一次短 Wan 采样：

```bat
powershell -NoProfile -File D:\AI-Studio\scripts\studio-lock.ps1 -Resource gpu -Agent grok-build -Action acquire -TtlMinutes 40 -Purpose "wan smoke"
C:\Users\Lenovo\AppData\Local\Programs\Python\Python312\python.exe D:\AI-Studio\scripts\comfy_generate.py --prompt "cinematic rain alley, charcoal coat, amber neon, slow dolly" --width 832 --height 480 --length 33 --fps 16 --steps 16 --seed 20261206 --prefix phase2/wan_shot_a --out D:\AI-Studio\projects\phase2-signal\shots --timeout 480
```

成功后再做第二条同角色镜头，然后才剪 20–40 秒样片。失败就把 ComfyUI 返回体写入 `projects\phase2-signal`，不要改用静帧缩放顶替。

2. 四个客户端重启后，各自确认 filesystem / playwright / comfy 是否出现在自己的工具列表。未出现就保持“未连接”。

3. 若要启用收费守卫，把 comfy-mcp 的启动命令换成：

```text
python D:\AI-Studio\mcp-servers\comfy_guard.py
```

改之前备份该客户端的 mcp 配置。

4. Qwen Image 的 Lightning LoRA 仍缺。下载前先确认文件大小和许可证。不要在同一时刻再加载 32B 语言模型。

5. 本地提交只加入本轮审计文件和锁修复，不把全部未跟踪文件一次性入库，也不要 push。
