# GITHUB-SUBMISSION — JH-R01-03-RC3

日期：2026-12-06  
目标：`LYL-Z/ai-studio-workstation`，分支 `master`  
目录：`projects/jensen-huang/R01/03-doubao-personal/`

## 提交范围

本次只更新 RC3 新增或发生变化的研究成果、表格、复现脚本和证据索引。P1–P5 其他文件已经存在于远端工作区快照中，不重复上传。

- 恢复报告、场景卡、未证实引语规则和交接文件；
- `quotes.csv` 50 条、`ARCHIVAL-LEADS.csv` 29 条、`source_index.csv` 33 项、`claim_ledger.csv` 39 条；
- RC3 下载、PDF 定向提取、Sega S-1 扫描、证据追加和清单生成脚本；
- 两份 Canvas 写入载荷，以及下载/页数/SHA-256 结果 JSON；
- `MANIFEST.sha256` 与本地敏感信息扫描结果。

## 明确排除

- 参考片、抽帧、用户截图、任何凭证、Cookie、Token、认证文件；
- `.venv`、包缓存、备份、GitHub staging 和其他 Agent 的文件；
- NVIDIA/Scribd/SEC 的第三方 HTML 与 SEC 原始文本批量镜像；
- 个人声明 PDF、253 页访谈 PDF、CHM/AlexNet PDF 等二进制原件。原件保留本地，在恢复报告和 MANIFEST 中登记官方 URL、页数、字节数和 SHA-256；文本连接器不以伪造文本内容冒充二进制上传。

## Canvas 同步说明

`quotes.csv` 与 `ARCHIVAL-LEADS.csv` 在 Canvas 中完成更新。按照本地表格协作规则，打开期间不直接用 Python 覆盖用户真实文件，也不通过 CLI 导出底层产物。GitHub 使用本轮成功写入载荷生成同内容快照；本地原路径需用户保存 Canvas 后与最新快照一致。

## 验证

- 主键与数量：50 quotes / 29 archival leads / 33 sources / 39 claims。
- 个人声明 PDF：1 页，14,223 bytes，SHA-256 `0E95AD6C4830A897B3BC6C00D81D9F342B580CA9B0CAFD01518290987E6A0C69`。
- 宣誓访谈 PDF：253 页，26,953,608 bytes，SHA-256 `2AC3B229D369875E938B4E3CED074E36AD006CFCE8083C8B6E0E7A4A83930818`。
- Sega：9 份 NVIDIA S-1 链文件扫描完成；只恢复投资者权利协议，开发合同和付款凭证仍缺失。
- 提交前本地敏感信息扫描：`notes/submission-secret-scan.json`，21 个文件、0 findings、PASS。
- GitHub Advanced Security 在该仓库未启用；Remote secret scanning 因此没有形成有效扫描结果，不能写成 GitHub 侧扫描通过。

## 远端提交与回读

| 内容 | Commit |
|---|---|
| 任务认领 | `841cf305b3a220c08d63fe28135eee09a1131b4a` |
| RC3 复现脚本 | `9d33c1875b0be4cd59a677c7525630640cda56cd` |
| 写入载荷与证据结果 JSON | `c68096eb933a1293ac0dd111a9ebb369c886f9c2` |
| 研究文档与交接文件 | `1d89779fec0867df4a2baa052570e7f456e47604` |
| 来源、主张和引语表 | `a7fa0935c73e2653c512a948b400f6a887576cf1` |
| 档案线索与 MANIFEST | `d92dc98d267012746f3f89909cccc5f44e605ae7` |

主提交后已回读确认：

- `quotes.csv`：Q001–Q050 连续，50 条；远端 blob SHA `e2a4febbb94331952bae01501ce7f09d59dbbadf`。
- `ARCHIVAL-LEADS.csv`：A01–A29 连续，29 条；远端 blob SHA `acb31623c93eaf8534de5c9ef9877a984ee75bd4`。
- `RECOVERED-PRIMARY-SOURCES.md`：恢复链、页码、哈希和限制完整；远端 blob SHA `9b4ca53e387093df04cef92de1ae344d4f5c18bf`。
- 收尾提交同时写入本文件、最终 HANDOFF、扫描结果、重建的 MANIFEST 和 `status=done` 的认领文件；该提交自身 SHA 以最终 `master` 回读为准，不在文件内自引用。

## 状态

`COMPLETE`
