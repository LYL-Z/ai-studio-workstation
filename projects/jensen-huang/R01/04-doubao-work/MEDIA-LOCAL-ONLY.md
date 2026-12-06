# 本组大体积媒体：只在本机，不进 Git

| 文件 | 体积（B） | 校验 | 说明 |
|---|---|---|---|
| `sources/commons-hearing-av02.webm` | 2,265,951,809 | SHA1 `6F5AF8A4CC301745B67ACC5000AE57BF226B6093`（与 Commons 官方一致） | 参院听证全场公有领域原件，AV-02；已用于帧级/逐字核验 |
| `sources/hearing-warner-clip2.mp4` | 924,525,345 | SHA1 `80BDFC59324BF7BD1BD9CA0087739DCE82626EE4`（与 Box 一致）；SHA256 `3EA43C3581F04EFEBC75054ED5C35E5B25F64B2ED7B44C70D241932A1D5EA821` | Warner 办公室口播 4K，97.097 s |
| `sources/hearing-warner-clip3.mp4` | 269,697,657 | SHA1 `ADA40946EBB8CA63012FD7FB63AEBAEEE901D6A0`（一致）；SHA256 `B9E4A51F7E22496E96B96A5594E599B843DB0A9BFBB17189EDDC989FA262D4D9` | 办公室口播 4K，34.910 s |
| `sources/hearing-warner-clip4.mp4` | 387,257,545（目标值） | SHA1 目标 `F807B771BC65987287B9F005B330DF41B4DBBD44` | 办公室口播 4K，50.092 s；本轮下载中断，续传中，未完成前不得引用 |
| `sources/hearing-warner-clip1.mp4` | 314,742,843 | SHA256 `7A899B4850DF4ACDEFA5066C753C9DC71746113F3DDADF5C16ED92AE0C6AE35D` | 已在 RC2 阶段提交（LFS 规则见仓库 `.gitattributes`） |
| `sources/av02-warren-turn.wav`／`av02-warner-turn.wav`／`av02-warren-main.wav`／`probe-warren.wav` | 24.9／13.8／15.2 MB 等 | — | 16 kHz 单声道派生音轨，可由 webm 用 ffmpeg 重建 |
| `sources/av02-thumbs/*.jpg`、`sources/av02-sheets/*.jpg`、`sources/av02-keys/*.jpg`、`sources/clip2-frames/*`、`sources/clip3-frames/*`、`sources/verify-pages/*.png` | 合计约 15 MB | — | 帧抽取与目视产物；重建命令见 `rc3_contact_sheets.py`、`render_final_pages.py` |

理由：单文件 2.1 GiB 与 924 MB 远超 GitHub 普通文件上限，全部走 LFS 会迅速耗尽配额，且它们都能由公开 URL 重新取得（Commons / Box 分享页）。文本证据、逐字稿、时间码、哈希与帧索引均已入库，媒体本体留在本机。

重建一条命令即可复现抽样帧：

```
python rc3_contact_sheets.py     # 104 帧 + 3 张接触表
python rc3_locate_clip1.py       # Clip1 在 AV-02 中的互相关定位
```
