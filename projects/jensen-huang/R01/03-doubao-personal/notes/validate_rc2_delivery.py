from __future__ import annotations
import csv, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
required = [
    "TECHNOLOGY-HISTORY.md", "quotes.csv", "UNVERIFIED-QUOTES.md",
    "SCENE-EVIDENCE-CARDS.md", "BIOGRAPHICAL-TENSIONS.md", "ARCHIVAL-LEADS.csv",
    "HANDOFF.md", "JENSEN-FACTBOOK.md", "life_timeline.csv", "source_index.csv", "claim_ledger.csv",
]
for name in required:
    p = ROOT / name
    assert p.is_file() and p.stat().st_size > 0, f"missing/empty: {name}"

scene_text = (ROOT / "SCENE-EVIDENCE-CARDS.md").read_text(encoding="utf-8")
parts = re.split(r"(?m)^## (SC-\d{2})｜", scene_text)
scene_ids = parts[1::2]
assert len(scene_ids) == 18 and len(set(scene_ids)) == 18, scene_ids
assert set(scene_ids) == {f"SC-{i:02d}" for i in range(1, 19)}
required_card_fields = ["真实发生了什么", "人物选择", "历史证据", "观众可见/可听", "原始媒体", "类型/禁区"]
for sid, body in zip(scene_ids, parts[2::2]):
    for field in required_card_fields:
        assert field in body, f"{sid} missing {field}"

bio = (ROOT / "BIOGRAPHICAL-TENSIONS.md").read_text(encoding="utf-8")
tensions = re.findall(r"(?m)^### (T\d{2})｜", bio)
assert len(tensions) == 12 and len(set(tensions)) == 12, tensions
for phrase in ["不得推断", "后续仍需追踪的问题", "不是正式剧本"]:
    assert phrase in bio

with (ROOT / "ARCHIVAL-LEADS.csv").open(encoding="utf-8-sig", newline="") as f:
    leads = list(csv.DictReader(f))
assert len(leads) == 27
assert len({r["lead_id"] for r in leads}) == 27
for r in leads:
    assert r["source_page_url"] and r["rights_status"] and r["next_action"]
    for sid in r["scene_ids"].split(";"):
        assert sid in scene_ids, (r["lead_id"], sid)

handoff = (ROOT / "HANDOFF.md").read_text(encoding="utf-8")
assert "P1–P5 全部完成；RC2 已结项" in handoff
assert "新增外部请求 **0次**" in handoff
assert "参考片哈希冲突按RC2要求留给Grok" in handoff

tech = (ROOT / "TECHNOLOGY-HISTORY.md").read_text(encoding="utf-8")
for phrase in ["共同创业", "NV1", "CUDA", "AlexNet", "DGX", "社会影响", "AMD 起始年"]:
    assert phrase in tech
unverified = (ROOT / "UNVERIFIED-QUOTES.md").read_text(encoding="utf-8")
assert "BLOCKED" in unverified and "没有 Jensen 个人引语" in unverified

print("RC2 STRUCTURE OK required=11 scenes=18 tensions=12 archival_leads=27")
print("OPEN FILE POLICY OK quotes.csv was not read or modified by this validation")
