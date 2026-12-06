# HANDOFF — R01 / 03-doubao-personal

更新时间：2026-12-06  
当前阶段：**P1–P5 全部完成；RC2 已结项。**

## 1. 交付物

| 文件 | 内容 | 状态 |
|---|---|---|
| `JENSEN-FACTBOOK.md` | 人生事实链、原话定位、冲突、2026 治理文件、导演截图审查、版权风险 | 完成 |
| `life_timeline.csv` | 31 个节点，含两条 BLOCKED 听证线索 | 完成 |
| `source_index.csv` | 30 个来源/输入，含本地路径、URL、用途与限制 | 完成 |
| `claim_ledger.csv` | 34 条主张，含支持、反证、定位、owner、created/modified UTC | 完成 |
| `MANIFEST.sha256` | 本目录研究文件哈希；排除虚拟环境与包缓存 | 生成后校验 |
| `TASK-R01-03.md` | 用户任务书原样保存 | 输入，不是事实证据 |
| `sources/chm-oral-history/` | CHM PDF、目录 HTML、YouTube 页面、caption 响应与文字提取 | 一手档案/派生物分开 |
| `notes/` | 可复现的表格生成、CHM 资产解析、caption 检查脚本 | 研究工具 |

## RC2：P2–P5 新增交付

| 文件 | 内容 | 状态 |
|---|---|---|
| `TECHNOLOGY-HISTORY.md` | 共同创业、NV1/RIVA、GPU、CUDA、AlexNet、DGX、AI基础设施；强调选择、团队、失败和不确定性 | 完成 |
| `quotes.csv` | 44条候选原话；含说话日期、主题年代、原文、译文、语境、URL、定位、类型和互文组 | 完成 |
| `UNVERIFIED-QUOTES.md` | 未证实网络名言、缺失的2026辞职原话、BLOCKED听证问答及禁用规则 | 完成 |
| `sources/rc2/alexnet-2012.pdf` | NeurIPS原文，1,418,820 bytes；SHA-256 `90137160C57217953D5F61857E64CA58E85F06E1B13B4F475C918B1B582B9771` | 已保存 |
| `sources/rc2/alexnet-2012-selected.txt` | 仅提取含GPU/训练细节的4页，不重读整篇 | 已保存 |
| `notes/build_rc2_quotes.py` | 生成quotes.csv，并对24条CHM引文做本地PDF逐段匹配 | 校验通过 |
| `notes/fetch_rc2_documents.py` | 定向取得AlexNet与2026声明，记录HTTP状态和哈希 | 可复现 |
| `SCENE-EVIDENCE-CARDS.md` | 18张候选场景；逐张列事实、选择、证据、可见/可听内容、原始媒体和虚构禁区 | 完成 |
| `BIOGRAPHICAL-TENSIONS.md` | 12组人物张力、6组关系、物件意象和开放问题；不是成功学或正式剧本 | 完成 |
| `ARCHIVAL-LEADS.csv` | 27条原始媒体/档案线索；含场景映射、访问状态、权利状态、下一步和核验说明 | 完成 |
| `notes/build_rc2_archival_leads.py` | 生成并校验27条档案线索 | 校验通过 |

P4/P5 已生成，未改动当前打开的 `quotes.csv`。原P1的AMD年份、Oneida地点等冲突未改动；参考片哈希冲突按RC2要求留给Grok统一复核，本轮未重复检查。

### RC2 可测消耗（P2–P5 总计）

- 新增外部检索/文档请求 **9次**：5次web_fetch、2次general_search、2次定向HTTP文档请求；P4/P5 全部复用已核证据，新增外部请求 **0次**。
- 两次general_search均无结果；DGX旧slug跳到归档，未继续扫站。
- 新下载原始PDF **1份**（AlexNet，约1.42MB）；只读取4个相关页面。
- 既有访谈全文重读 **0次**；CHM仅做本地精确文本匹配。
- GPU生成 **0次**；付费API/付费内容 **0次**；Git push/删除 **0次**。
- 当前环境没有账户点数或token计费读取接口，**不能报告伪造的点数**；以上为本轮可审计的实际消耗。

2026个人声明Bloomberg PDF直接请求404，已标BLOCKED；SEC辞任公告没有Jensen个人引语，不能补写。

## 2. 实际运行环境

- 当前执行端是**豆包工作 MainAgent**，不是任务书指定的“豆包个人端”；本次由用户直接把同一任务交给当前会话执行。
- 不虚构底层模型名或版本；未声称实际运行 Kimi K3。
- 未启动子 Agent；未使用 GPU；未调用付费生成服务。
- 所有研究产出只写入 `D:\AI-Studio\projects\jensen-huang\R01\03-doubao-personal\`。
- 检查时磁盘：C 盘约 14.1 GB 可用，D 盘约 252.4 GB 可用；没有向 C 盘搬运参考片。
- 为读取官方 PDF，在本目录 `.venv` 安装锁定的 `PyMuPDF==1.28.0`，uv 缓存也在本目录；未改系统 Python 或其他 Agent 环境。
- 未推送、未删除、未修改 GitHub 仓库；仅做公开 API、LFS 指针 GET 与媒体 HEAD 检查。

## 3. 核心证据状态

### 已闭环

- CHM `102809034` 为 16 页官方口述史 PDF，`102809035` 为视频对象；PDF 已保存并提取全文。
- Stanford GSB 2024 有完整文字稿；OSU 2013、OSU 2022、Oneida、NPR 2012、CBS 2024 更正版均已读取。
- 1993 共同创业、NV1 路线错误、Sega 转折、RIVA 128、CUDA、AlexNet 作者归属、DGX-1 交付均建立了来源链。
- 2026-11-08 调查、11-11 辞任、11-22 复职、12-04 NT 10-Q 均回到董事会/SEC 原文。

### 仍有冲突

- AMD 起始年：当前 NVIDIA 页面为 1984，2019 10-K 为 1983。
- Oneida 县名：CHM PDF 为 Clark County，NPR/校方支持 Clay County。
- Sega 付款金额与合同日期：没有原件，不写具体金额。
- 参考片任务书哈希：与本地和公开 LFS 指针均不一致；RC2 已移交 Grok 统一复核，本 Agent 不再重复检查。

### BLOCKED

- Senate 听证 URL：自动抓取失败，直接请求 404。
- House 听证 URL：自动抓取失败，直接请求 404。
- CRS IF13460：robots.txt 禁止自动访问，未绕过。
- 上述条目已在 `life_timeline.csv` 和 `claim_ledger.csv` 标 BLOCKED；**不得进入自动分镜或虚构问答。**

## 4. 公开版权风险 — 需用户立即处理

`LYL-Z/ai-studio-workstation` 为 public。`imports/奥本海默/` 中两条 Git LFS 指针公开可见，且对应 `media.githubusercontent.com` 媒体 HEAD 均返回 HTTP 200 和完整字节数，说明媒体端点可公开访问。

本地抽帧仅用于内部审核，画面支持其为《奥本海默》电影片段。建议立即：

1. 将仓库转为私有，或移除公开仓库中的参考片指针与公开 LFS 对象；
2. 检查 Git/LFS 历史及其他公开分支，确认没有继续暴露；
3. 版权与肖像审核通过前，不把电影片段交付公网，不当作 Jensen 历史影像，不作为未来生成训练的默认输入。

本次未擅自执行上述仓库变更。

## 5. 复现与校验

在本目录执行：

```powershell
# 重建三张表（会刷新 created_utc/modified_utc；正式修改请先备份）
py -3.12 notes\build_p1_tables.py

# 提取 CHM PDF 文本（使用本目录隔离环境）
.\.venv\Scripts\python.exe `
  "C:\Users\Lenovo\AppData\Local\DoubaoWork\User Data\Profile 2\.doubaowork\agent_mode\workspace\.skills\pdf\scripts\extract_pdf_text.py" `
  sources\chm-oral-history\102809034-05-01.src.pdf `
  sources\chm-oral-history\102809034-transcript.txt

# 校验清单（PowerShell）
$bad = @()
Get-Content MANIFEST.sha256 | ForEach-Object {
  if ($_ -match '^([0-9A-Fa-f]{64})  (.+)$') {
    $expected = $Matches[1].ToUpper()
    $path = $Matches[2] -replace '/', '\'
    if (-not (Test-Path -LiteralPath $path)) { $bad += "MISSING $path" }
    elseif ((Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash -ne $expected) { $bad += "HASH $path" }
  }
}
if ($bad.Count) { $bad; exit 1 } else { 'MANIFEST OK' }
```

表格校验结果：30 sources / 31 timeline / 34 claims；三张表主键唯一，CSV 可由 Python `csv.DictReader` 正常解析。

## 6. 后续 owner 注意事项

- 修改 `claim_ledger.csv` 时必须更新 `modified_utc` 与 `owner`，新增反证不得删除旧来源。
- `sources/chm-oral-history/102809034-05-01.src.pdf` 是原始保存文件；`102809034-transcript.txt` 是派生文本，二者不可混称。
- `sources/reference-check/` 的两张抽帧只用于内部版权审核，不属于可公开素材。
- 九张导演截图只能提供结构和检索线索；任何事实句必须回到 source_id。
- P2/P3/P4/P5 可并行，但都不得把 BLOCKED 行改写成 VERIFIED，除非补入可定位的正式来源。

## 7. 建议接续顺序

1. 先处理公开参考片暴露，再继续任何公开发布。
2. 03 技术链与 02 听证组共享各自 source_id，避免重复下载。
3. 听证正式逐字稿到位前，P4 只制作 1963–2024 档案线，不生成 2026 问答镜头。
4. P5 从 `life_timeline.csv` 读取事件，不从导演截图反向生成“事实”。
