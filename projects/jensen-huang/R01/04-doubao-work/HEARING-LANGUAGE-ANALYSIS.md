# HEARING-LANGUAGE-ANALYSIS — 听证话术的可观察语义审查

任务：JH-R01-04（doubao-work）｜对象：2026-12-01 众院闭门（S10）+ 2026-12-03 参院公开（S14–S17/S51–S57）
方法：只标注**记录中可观察**的语言行为（前提是否有证据、命题是否混同、是否打断/限时、是否强制二选一、概念层级是否混淆、证人是否解释/纠正/回避/承认）。**不裁定任何委员"无理"或任何拒答"有罪"**；合理监督与不利于主角的证据一律保留。单元编号对应 `hearing_exchanges.csv`；被移出 CSV 的单元（Scott 开场打断、Cortez Masto、Warren 捐赠链、Mast 打断争议）在本文件保留分析并以定位引用。

## 1. 前提证据审查（loaded premise）

| 单元 | 前提 | 记录内证据 | 判定 |
|---|---|---|---|
| S-02 Warren | "there is no way that you didn't know" | 仅头版报道存在性；无 Huang 知悉之直接证据 | 心智读取式断言；Huang 以内部调查范围回应 |
| S-04 Warren | 许可表写"no motive, no reason" | 无表格原件出示；Warren 称委员会可调取 | 前提 UNVERIFIED；Huang 自述措辞为 "unlikely"（强度不同） |
| S-08 Warner | 删句=承认违法 | 无；Huang 给出编辑性解释 | 非 sequitur 推断；两种解释并存 |
| S-11 Warner | DOJ 仍在调查 Huang 女士 | 无原件；Huang 仅知 Megaspeed 总体调查 | 前提 UNVERIFIED |
| S-21 Cramer | "secrets that she knows about you" | 无；S13 书面否认提供敏感信息 | 预设泄密；与书面证词对冲 |
| H-08 Staff | "memory disorder" | 无医学依据 | 人身/医学暗示；律师当场斥责（p.27 l.10）；**禁止诊断化使用** |
| S-15 Kennedy | "she wants to have sex with you" | 关系存在已自认；"红旗"为推断 | 亲密化 loaded 框架；Huang 承认谨慎不足（不利证据保留） |

## 2. 命题混同与层级混淆（conflation）

- **S-04**：把"许可表措辞"与"公开声明"与"是否撒谎"三命题压成一问；Huang 明确纠正："I don't understand the question because it conflates several things."（**证人主动指出混同，记录在案**）
- **S-03**：把"数过每一颗"+"知道去向"+"确知未转移"复合命题强制 yes/no；Huang 以语境限定回应（"In the context of your question…"）——属**精确化拒答二元**，不得直接标"撒谎"或"回避"二选一。
- **S-17 Rounds**："computers being smuggled with our chips" 为整机层级；委员会其余追问多为芯片层级；Huang 答 "Regretfully, I do believe…" 承认整机走私存在——**层级不同不构成矛盾**，剪辑时不得并列成"自相矛盾"。
- **S-09 Warner**："60 direct reports ⇒ everything ends with you" 为组织设计推断；Huang 答 "I rely on many people, but ultimately, yes" ——部分接受，保留。
- **S38 Mast**："controls like a video game chip-making company" 为类比修辞，非技术断言；不得作技术事实引用。
- 未发现证人侧可核实的技术概念错误；亦未发现提问侧可核实的硬技术错误——上述均为**范围/层级混同**，标签用 conflation 而非 "ignorance"。

## 3. 二元强制与修辞装置

| 装置 | 实例 | 可观察特征 |
|---|---|---|
| 强制 yes/no | S-03 "It's just an easy yes or no here"；S-16 Britt 系列；H-01 Mast 反复；H-15 "Yes or no?" | 复合命题被压成二元；证人多以语境限定回应 |
| 假二选一 | S-18 Scott "clean-up crew or the cover-up crew"；S-06 Warren "you or Donald Trump" | 排除第三可能（配合调查但异议指控／政府评估与公司调查并行）；Huang 分别纠正 |
| 假三难 | S-14 Warner Clip2 "recklessly negligent / turned a blind eye / accepted because of this affair" | 排除"公司调查未发现 Megaspeed 转移"之第四可能（H-04） |
| 时态重构 | S-07 "delighted" 今日 vs 成立时 | Huang 限定时间；Warren "We'll go back and check the record"（未决，保留双方） |
| 宣誓重复施压 | S-02/S-03/S-04 "you are under oath" 多次 | 程序性提醒合法；密度本身不构成指控证据 |
| 品格归因 | S-16 "arrogance"；S-20 "I don't believe a single word"；S14 "not some bumbling fool" | 立场/品格表达，非事实认定；上片须标为委员观点 |
| 先陈述后逼认 | H-01 Mast 引 2025 原话→逼问今日立场 | 属正当的先前不一致陈述弹劾技术；但委员会摘要"finally stops denying"截断于承认之前、且省略 H-04 限定→**选择性框架风险** |

## 4. 打断与限时（可观察）

- **S15**：双向打断记录在案（Warren "So wait a minute —"／Huang "Excuse me, ma'am —"；Huang 句中被截 "Megaspeed — we investigated —"）。
- **S17 Clip1**：Warner 开场即预告 "I'm going to cut you off fairly regularly"——**程序性预承诺打断**，属主席/委员限时权行使，记录在案。
- **S65/S55（Scott 开场）**：两次打断超时开场（"还有约15秒"/"你的时间到了"）；Huang 请求读完最后一段获约 1 分钟。限时为程序权力；是否"无理"须结合议事规则，**不得预设**。
- **S10 p.45 l.6–8（Mast）**：Levy "you keep interrupting him" vs Mast "I think that was the first time"——**双方对打断事实各执一词**，保留冲突，不裁定。
- **S10 p.27 l.10**：Levy "That's not appropriate."（对 memory disorder 问）——律师介入之可观察记录。
- 结论：打断/限时在两场程序中**频繁且部分有程序依据**；可作"程序张力"素材，但不得剪成"委员集体失控"或"证人被无理围攻"之单一叙事。

## 5. 证人回应分类（保留全部四类）

1. **承认（不利证据，必须保留）**：个人错误与家庭伤害（H-12 p.30）；走私存在与系统不完备（H-01/H-02/S-17）；早 2026 一般知悉（H-03）；与 DOJ/SEC 有沟通（S-05）；25% 谈判自述（H-06）；谨慎不足+道歉（S-15）；消息例行删除（H-09）。
2. **纠正前提**：S-04 conflation；S-06 "it is their assessment"；S-07 时态；H-09 auto-delete（Levy 代为纠正）。
3. **语境限定/拒答二元**：S-02/S-03/S-16；"Not that I recall"/"I don't know" 族（本地计数 139/106，见 HOUSE-INTERVIEW-MAP §2）。
4. **否认**：违法（S-08）；持股知情（S-12）；设备无监督接触（H-07）；被勒索式索捐（H-15）；泄密（S13 书面）。

**纪律**：第 3 类不得自动等于第 1 类之反面（即"不记得≠有罪"），亦不得自动等于"诚实"（伪证警告 p.8 l.19–21 明确"事实上记得却称不记得"可构成伪证——**该警告是程序告知，不是对 Huang 的认定**）。

## 6. 合理监督清单（不得剪掉）

- 记录保全令（Scott S48，12-10 截止；Meeks S10 p.88）。
- 许可申请表措辞核查（S-04）——即使前提强度有争议，核查本身正当。
- 先前不一致陈述弹劾（H-01；S-02 引 Bloomberg/2025-05）。
- 利益冲突核查（S-12/S-13；Warren 捐赠链 S14：$1M+$1M+$25M，其中 $25M 与 H-15 前提吻合，其余待 FEC/原始核）。
- 安全许可与外国接触申报义务（S-21；S51→Boston Globe 链；S10 p.31–35/p.235 SF-86）。
- 政府分成谈判透明度（H-06；S24 Meeks 转述）。
- 合规负责人归属（H-11 vs S24/S38 Teter 否认）。

## 7. 剪辑断点与合成禁令

1. S15 与 S16 为同委员**两段**质询，不得拼接为连续问答。
2. S17 Clip1（会中）与 Clip2–4（会后）不得混剪为对话。
3. House 闭门**无录像**（S10 p.9 l.21–24 程序禁止）；任何"闭门画面/声音"均为伪造或误标。
4. S13 书面证词不得配音成现场发言；须文件镜头+字幕卡。
5. 二级转引单元（S-15/S-16/S-17/S-18/S-20/S-23）无官方逐字稿背书，上片前须 02 组对 S59 录像实测核对原话与时码；实测不符即降级或弃用。
6. 委员会 13 条摘录定位 9 条偏移（HOUSE-INTERVIEW-MAP §1）；引用页行一律以复核定位为准。