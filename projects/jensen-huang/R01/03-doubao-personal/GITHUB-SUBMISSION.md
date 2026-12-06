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
- 提交前本地敏感信息扫描：`notes/submission-secret-scan.json`。
- 远端提交、回读和最终 commit SHA：待主提交完成后写入本文件并二次提交。

## 状态

`PENDING_MAIN_PUSH`
