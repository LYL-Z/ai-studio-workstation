# 后期路径

本轮没有剪 170 秒预告片。下面是下一次可以接着用的路径。原片仍在 `D:\Jensenhuang\奥本海默`，没有被替换。

## 现有工具

| 工具 | 状态 | 证据 |
| --- | --- | --- |
| FFmpeg 8.1.1 | 可解码两支参考片，可输出 1920×1080、24 fps 的测试片 | `tool_evidence\tech-test-not-trailer.mp4` |
| ffprobe | 两支参考片的 JSON 已保存 | `tool_evidence\REF-*-ffprobe.json` |
| PySceneDetect 0.7.4 | 已对两支全片跑完 content 阈值 27 | `tool_evidence\REF-*-scenes.csv` |
| OpenTimelineIO 0.18.1 | 写出 8 秒测试时间线 | `tool_evidence\tech-test.otio` |
| Blender 5.2.2 | 本机已安装。本项目本轮没有用它渲染 | 第一轮样片不在本目录 |
| GPU 锁 | 本轮没有申请，因为没有推理 | `D:\AI-Studio\locks\gpu.lock` 未占用 |

## 目录

- 原片：只读，保留 50 fps 和 bt470bg。
- 审片代理：`frames\` 里的每 4 秒 JPEG。它们是观察用的缩小画面，不能回拼成母版。
- 时间码：参考片时间基是 50 fps。`in_frame / 50` 等于秒。测试片时间基是 24 fps。两套不能直接混帧号。
- 24 fps：只有在单独测试确认口型不被误导之后，才把证据镜头变速或抽帧。本轮没有做这个转换。
- 2.39:1：测试片加了上下黑边，只证明导出可行。新闻画面若有下标题，下一轮不要默认裁掉。
- 4K：源是屏幕录制，不允许把它们超分成 4K 母版。

## 8 秒技术测试

`tool_evidence\tech-test-not-trailer.mp4` 为 8.000 秒、1920×1080、24 fps、H.264、AAC。画面是 SMPTE 彩条和 “TECH TEST NOT A TRAILER”。440 Hz 正弦被压低，用来确认有声轨，不是配乐。

D 盘实测剩余约 266.7 GB。没有往 C 盘写缓存。
