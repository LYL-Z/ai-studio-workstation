# 维护

## 每次扩展之前

1. 看 C 盘剩余空间。低于 15 GB 时，把 `TEMP` 和包缓存指到 `D:\AI-Studio\.cache`。
2. 运行 `D:\AI-Studio\studio.cmd diagnose`。
3. 运行 `D:\AI-Studio\studio.cmd gpu-status`。空闲显存不够就不要加载大权重。
4. 新的 PyPI 包只装进 `runtimes\py312`，然后更新 `requirements.lock.txt`。

重装运行时：

```powershell
powershell -NoProfile -File D:\AI-Studio\scripts\install-runtime.ps1
```

## 回滚

默认只打印将删除的路径：

```powershell
powershell -NoProfile -File D:\AI-Studio\scripts\rollback.ps1
powershell -NoProfile -File D:\AI-Studio\scripts\rollback.ps1 -Apply
powershell -NoProfile -File D:\AI-Studio\scripts\rollback.ps1 -Apply -IncludeSample
```

`-Apply` 删除运行时和缓存。`-IncludeSample` 才会删除样片帧和成片。脚本不删除 Ollama、Comfy、Blender 或模型权重。

## 更新原则

- 一个工具先进入 `core\catalog.py`，再由 diagnose 测量。
- 没有新的探针输出，就不要把状态改成 VERIFIED。
- 付费接口、超过数 GB 的新权重、以及会监听网络的服务，先写影响再征求同意。
- 四个 Agent 的账号数据继续留在各自的用户目录。
