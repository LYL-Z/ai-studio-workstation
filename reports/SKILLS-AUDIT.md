# Skills 审计

## 计数（本轮目录枚举）

| 位置 | 目录数 | 其中 junction | 含义 |
| --- | ---: | ---: | --- |
| `C:\Users\Lenovo\.agents\skills` | 173 | 0 | 源码库。状态是 SOURCE_AVAILABLE |
| WorkBuddy | 92 | 69 | 多数视频技能指向源码库 |
| Grok `~\.grok\skills` | 100 | 99 | HOST_VISIBLE 只表示目录在，不表示本会话调用过 |
| Claude | 101 | 100 | 同上 |
| Codex | 115 | 41 | 同上 |
| 豆包个人 `~\.doubao\skills` | 94 | 69 | 同上 |
| `D:\AI-Studio\skills` | 5（含本轮新增） | 0 | 工作站自有技能 |

173 不是 173 次调用成功。本轮没有任何技能被标成 INVOCATION_VERIFIED。

抽查范围是技能源、WorkBuddy、Grok 的 junction。168 个目标存在，0 个失效。Claude、Codex、豆包个人的 junction 没有逐条打开。

## 三个剪辑技能

`caption-styling`、`audio-ducking`、`pacing` 已在源码库，并被 WorkBuddy junction 指到同一目录。正文许可证写明：文本 CC-BY-4.0，脚本 Apache-2.0。状态：SOURCE_AVAILABLE。本轮没有跑它们的检查脚本。

## 安全扫描

在 173 个源技能的 `SKILL.md` 中检索 `ignore previous instructions`、`SkillPay`、`sk-proj-`，命中文件数为 0。这不是完整恶意代码审计。

`high-quality-video-generation` 仍依赖未安装的 `skill-auto-router`、`ppt-narrated-video`、`deai-promax`、`infimind-video-generation`。本轮在该技能末尾写明：这些依赖缺失时使用 `D:\AI-Studio\skills\deterministic-video-pipeline`，不为此去接付费市场。该技能状态保持 BLOCKED（原链路），降级技能为 SOURCE_AVAILABLE。

## 未接入

没有新增克隆。没有把 173 项复制到 C 盘。
