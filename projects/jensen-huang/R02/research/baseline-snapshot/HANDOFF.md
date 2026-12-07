# HANDOFF — R01 / 03-doubao-personal

更新时间：2026-12-06  
当前阶段：**P1–P5、RC3 原件恢复、成果同步与 GitHub 归档均已完成。**

## 1. 当前交付物

| 文件 | 内容 | 状态 |
|---|---|---|
| `JENSEN-FACTBOOK.md` | P1 人生事实链、冲突与2026治理文件 | 保持原成果 |
| `life_timeline.csv` | 31个节点；原两条任务书听证线索仍为BLOCKED | 保持原成果 |
| `source_index.csv` | **33项**来源：原30项 + RC3-S01–S03 | 已更新 |
| `claim_ledger.csv` | **39条**主张：原34条 + C035–C039 | 已更新 |
| `TECHNOLOGY-HISTORY.md` | P2技术史；强调团队、选择、失败和不确定性 | 完成 |
| `quotes.csv` | **50条**候选原话；新增Q045–Q050 | Canvas已更新 |
| `UNVERIFIED-QUOTES.md` | 个人声明改为已恢复；区分实际联合访谈与仍404任务标题 | 已更新 |
| `SCENE-EVIDENCE-CARDS.md` | **19张**场景卡；新增SC-19联合宣誓访谈 | 已更新 |
| `BIOGRAPHICAL-TENSIONS.md` | P5人物复杂性与矛盾研究 | 完成 |
| `ARCHIVAL-LEADS.csv` | **29条**线索；更新A14/A21/A25/A26，新增A28/A29 | Canvas已更新 |
| `RECOVERED-PRIMARY-SOURCES.md` | 员工信、253页宣誓访谈、9份S-1链扫描的证据链与限制 | 新增 |
| `GITHUB-SUBMISSION.md` | GitHub范围、排除项、扫描、commit和远端核验记录 | 已完成 |
| `MANIFEST.sha256` | RC3本地证据集哈希；两个打开CSV使用同内容快照 | 重建并验证 |

## 2. RC3 恢复结果

### 2.1 个人声明：已恢复

- NVIDIA官方HTML：<https://nvidianews.nvidia.com/news/a-message-to-our-company>
- 官方PDF：<https://nvidianews.nvidia.com/_gallery/download_pdf/6af0e34b3d63329de545324b/>
- 本地：`sources/recovery/personal-statement/nvidia-a-message-to-our-company.pdf`
- 1页，14,223 bytes；SHA-256 `0E95AD6C4830A897B3BC6C00D81D9F342B580CA9B0CAFD01518290987E6A0C69`。
- 类型是发给员工的书面邮件，不是现场原声或辞职公告。
- 旧Bloomberg链接404不再是唯一入口；HTML canonical错指董事会声明页的异常已登记。
- Q045–Q048已核验：道歉、承担责任、配合调查、家属隐私边界。

### 2.2 宣誓访谈：已恢复实际联合访谈

- 众议院2026-12-04官方发布页：<https://foreignaffairs.house.gov/news/press-releases/chairmen-mast-and-moolenaar-release-complete-transcript-of-jensen-huang-transcribed-interview>
- 官网链接Scribd `1104073157`：<https://www.scribd.com/document/1104073157/Jensen-Huang-Full-Transcribed-Interview-Redacted>
- 同ID PDF：<https://prod-i.a.dj.com/public/resources/documents/1104073157-Jensen-Huang-Full-Transcribed-Interview-Redacted.pdf>
- 本地：`sources/recovery/house-interview/jensen-huang-full-transcribed-interview-redacted.pdf`
- 253页，26,953,608 bytes；SHA-256 `2AC3B229D369875E938B4E3CED074E36AD006CFCE8083C8B6E0E7A4A83930818`。
- 访谈日期为2026-12-01；首页载明两个委员会、地点、8:59 a.m.及出席者。
- PDF部分页面只有图像；p.17/p.19已视觉核字。`.full.txt`仅是派生文本层，不替代PDF。
- 第253页证书栏空白；不得声称取得签署完成的认证证书。
- 新闻稿部分高亮页码与当前PDF不一致；所有引语按PDF实际页码。
- Q049：p.17 “I see reports of it… And I’m not denying it.” 必须连同提问与限定使用。
- Q050：p.19 “I guess so. Yes, sir.” 必须与“the buck stops with you”提问同段使用。

### 2.3 仍未解决的任务书听证入口

- Senate任务URL仍404，没有取得对应正式逐字稿。
- House “Engine of Empire”任务URL仍404，没有取得该标题正式逐字稿。
- 上述两个BLOCKED条目不由12月1日联合访谈替代，不虚构议员问答。
- CRS IF13460仍受robots限制，未绕过。

### 2.4 Sega：部分原始证据恢复

- 已扫描NVIDIA全部9份S-1/S-1A/S-1MEF。
- 只有1998-03-06原始S-1与1998-11-20修订各出现4次Sega，全部属于1997-08-19 Second Amended and Restated Investors’ Rights Agreement。
- 原件支持Sega的投资者关系、财务信息权、检查权、签字栏和地址。
- 没有取得NV2/Dreamcast开发合同、终止协议、付款凭证或金额；3dfx—Sega合同属于另一家公司，已排除。
- 金额冲突继续保留；“当前SEC链未发现”不等于文件从不存在。后续应向NVIDIA/Sega档案请求具体开发、终止、付款和董事会批准记录。

## 3. 保留的冲突与边界

- AMD起始年：1983/1984两说继续保留。
- Oneida地点：Clark County/Clay County冲突继续保留。
- Sega金额：不写死500万/700万美元；投资者协议不能冒充开发合同。
- 参考片哈希：继续交给Grok统一复核，本任务不重复检查。
- 董事会、Jensen本人、委员会和提问者的表述各自归类；任何一方表述都不自动成为独立司法结论。
- 公开可下载不等于商业成片可自由使用；原件权利状态见`ARCHIVAL-LEADS.csv`。

## 4. 可复现脚本与消耗

RC3新增：

- `notes/recover_primary_sources.py`：官方HTML与首批SEC文件。
- `notes/download_recovered_pdfs.py`：两份PDF下载、页数验证、全文文本层与定向页提取。
- `notes/analyze_house_transcript.py`：访谈关键词页码索引。
- `notes/scan_all_nvidia_s1.py`：9份S-1链文件定向扫描。
- `notes/append_rc3_evidence.py`：新增3来源与5主张，先在`backups/`保留回滚快照。
- `notes/build_rc3_snapshot.py`：不覆盖打开CSV，生成同内容GitHub快照并重建/验证MANIFEST。

本轮取得新PDF 2份；Sega扫描复用本地文件并对缺失修订做定向下载。没有重读CHM或AlexNet全文，没有GPU生成、付费API或付费内容。当前环境没有账户点数/token计费读取接口，不报告虚构点数。

## 5. GitHub 提交规则

目标：`LYL-Z/ai-studio-workstation`，`master`，目录`projects/jensen-huang/R01/03-doubao-personal/`。

- 远端已有WorkBuddy的P1–P5快照和Grok后续参考片提交；本任务只更新RC3范围，不修改参考片或其他Agent文件。
- 任务认领：`.claims/jh-r01-03-rc3.json`，agent_id `doubao-work`。
- 提交RC3研究文本、CSV、脚本和结果JSON；排除参考片、抽帧、截图、凭证、虚拟环境、缓存、备份和其他Agent文件。
- 第三方二进制原件保留本地，以官方URL和SHA-256登记；不使用文本字段伪造二进制上传。
- 具体文件范围、扫描和commit记录见`GITHUB-SUBMISSION.md`。
- 主提交链：`9d33c187`（脚本）→ `c68096eb`（证据JSON）→ `1d89779f`（研究文档）→ `a7fa0935`（表格）→ `d92dc98d`（档案线索与MANIFEST）。
- 已回读确认50条quotes、29条archival leads及恢复报告全文；本地敏感信息扫描PASS。GitHub Advanced Security未启用，没有虚构远端扫描通过。
- 收尾提交包含最终提交记录、扫描结果、MANIFEST及`status=done`的认领释放。

## 6. 打开CSV与GitHub快照

`quotes.csv`和`ARCHIVAL-LEADS.csv`通过各自Canvas token更新。打开期间遵守协作规则：不直接用Python覆盖真实文件，不通过lark-cli导出底层产物。

GitHub使用本轮成功的写入载荷生成同内容快照：

- quotes：原44条 + `notes/quotes_recovery_append.json` 的6条 = 50条；
- archival leads：原27条 + `notes/archival_recovery_writes.json` 的定向更新与2条新增 = 29条。

用户保存Canvas后，本地原路径才与最新快照一致。`build_rc3_snapshot.py`只对这两个文件使用staging覆盖哈希，其他MANIFEST条目均按本地实际文件计算。

## 7. 验证命令

```powershell
# 追加RC3来源与主张（已执行；重复运行不会重复追加）
py -3.12 notes\append_rc3_evidence.py

# 重建两个打开CSV的GitHub快照并验证MANIFEST
py -3.12 notes\build_rc3_snapshot.py

# 单独复核MANIFEST
py -3.12 notes\build_rc3_snapshot.py --verify
```

最终验收目标：50 quotes / 29 archival leads / 33 sources / 39 claims；个人PDF 1页、访谈PDF 253页；9份S-1扫描记录完整；MANIFEST SNAPSHOT OK；GitHub远端回读一致。

## 8. 后续 owner

1. 用户保存两个打开的Canvas CSV，使本地文件与GitHub快照同步。
2. 若继续追Senate或“Engine of Empire”，必须找到对应官方记录，不得拿SC-19替代。
3. Sega下一步是公司/法律档案请求，不再无边界重复扫SEC。
4. 公开参考片风险仍按原HANDOFF建议处理；本任务没有执行仓库可见性、删除或LFS变更。
5. 任何新引语必须回到官方PDF实际页面；图像页视觉核验，不能用空文本层推断整页删节。
