# 并发测试

命令：

```powershell
powershell -NoProfile -File D:\AI-Studio\scripts\phase2_concurrency_test.ps1
```

第二次运行退出码 0。原始表在 `reports\concurrency-test-raw.json`。

| 测试 | 结果 | 返回 |
| --- | --- | --- |
| 两个进程同时申请 `phase2-race` | 通过 | 退出码 0 与 2 |
| 申请进程退出后租约仍在 | 通过 | 第三个进程退出码 2 |
| 非持有者释放 | 通过 | 退出码 2 |
| 非持有者续约 | 通过 | 退出码 2 |
| 持有者续约 | 通过 | 退出码 0 |
| 持有者释放 | 通过 | 退出码 0 |
| 过期租约被新持有者取走，旧持有者不能续约 | 通过 | take=0，old_renew=2 |
| 两个进程认领同一任务 | 通过 | 退出码 0 与 1 |

第一次认领测试曾因 `path` 未定义而双双退出 1。修复后重跑通过。测试锁已释放。

日志时间戳沿用 `studio.psm1` 的 UTC `Z` 后缀。没有修改 Windows 时区。
