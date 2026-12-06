from __future__ import annotations
import csv, shutil
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BACKUP = ROOT / "backups"
BACKUP.mkdir(exist_ok=True)
now = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")

def append_rows(name, id_field, rows, backup_name):
    path = ROOT / name
    shutil.copy2(path, BACKUP / backup_name)
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        fields = reader.fieldnames
        existing = list(reader)
    assert fields
    ids = {r[id_field] for r in existing}
    for row in rows:
        assert set(row) == set(fields), (name, set(fields)-set(row), set(row)-set(fields))
        if row[id_field] not in ids:
            existing.append(row)
            ids.add(row[id_field])
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        writer.writeheader(); writer.writerows(existing)
    print(name, "records", len(existing))

sources = [
    {"source_id":"RC3-S01","title":"A Message to Our Company","creator":"Jensen Huang / NVIDIA Newsroom","published_or_recorded":"2026-11-08","source_type":"WRITTEN_EMPLOYEE_EMAIL","url":"https://nvidianews.nvidia.com/news/a-message-to-our-company","local_path":"sources/recovery/personal-statement/nvidia-a-message-to-our-company.pdf","access_status":"VERIFIED","evidence_use":"个人书面声明与Q045–Q048","notes":"官方HTML与1页PDF一致；PDF SHA256 0E95AD6C…0C69；HTML canonical错指董事会声明页，保留异常"},
    {"source_id":"RC3-S02","title":"Jensen Huang Full Transcribed Interview (Redacted)","creator":"House Foreign Affairs / Select Committee on the CCP","published_or_recorded":"interview 2026-12-01; released 2026-12-04","source_type":"OFFICIAL_TRANSCRIBED_INTERVIEW","url":"https://foreignaffairs.house.gov/news/press-releases/chairmen-mast-and-moolenaar-release-complete-transcript-of-jensen-huang-transcribed-interview","local_path":"sources/recovery/house-interview/jensen-huang-full-transcribed-interview-redacted.pdf","access_status":"VERIFIED","evidence_use":"253页宣誓访谈、Q049–Q050、程序与页码证据","notes":"官网链接Scribd 1104073157；PDF 26953608 bytes；SHA256 2AC3B229…0818；文本层不完整，图像页需视觉核对"},
    {"source_id":"RC3-S03","title":"NVIDIA S-1 / Exhibit 4.3 Investors' Rights Agreement","creator":"NVIDIA / SEC / Sega and other investors","published_or_recorded":"agreement 1997-08-19; filed 1998-03-06","source_type":"REGULATORY_FILING","url":"https://www.sec.gov/Archives/edgar/data/1045810/000101287098000618/0001012870-98-000618.txt","local_path":"sources/recovery/sega-sec/1998-s1.txt","access_status":"PARTIAL_PRIMARY_EVIDENCE","evidence_use":"Sega投资者关系、信息与检查权；不支持开发合同或付款金额","notes":"全部9份S-1链文件已扫描；仅1998-03-06与1998-11-20各有4处Sega，均属同一协议"},
]
append_rows("source_index.csv", "source_id", sources, "source_index.pre-rc3.csv")

claims = [
    {"claim_id":"C035","topic":"个人声明","claim":"2026-11-08 Jensen向NVIDIA员工发出书面邮件，包含道歉、承担责任、配合独立调查和家属隐私请求。","status":"VERIFIED","supporting_source_ids":"RC3-S01","primary_locator":"官方HTML及PDF p.1","contrary_source_ids":"","note":"书面邮件不是现场原声，也不是辞职公告；不据此推定调查结论","created_utc":now,"modified_utc":now,"owner":"doubao-work-rc3"},
    {"claim_id":"C036","topic":"宣誓访谈","claim":"2026-12-01 Jensen参加两个众议院委员会联合宣誓访谈；委员会于12-04发布253页删节逐字稿。","status":"VERIFIED","supporting_source_ids":"RC3-S02","primary_locator":"官方发布页；Scribd/PDF p.1","contrary_source_ids":"S24;S25","note":"这是实际取得的联合访谈，不是仍404的Senate或Engine of Empire任务标题；certificate页空白","created_utc":now,"modified_utc":now,"owner":"doubao-work-rc3"},
    {"claim_id":"C037","topic":"芯片走私问答","claim":"被问及是否相信NVIDIA芯片被走私到中国时，Jensen回答看到相关报道且‘I'm not denying it’。","status":"VERIFIED","supporting_source_ids":"RC3-S02","primary_locator":"删节逐字稿PDF p.17 lines 1–2（图像页）","contrary_source_ids":"","note":"必须连同提问和‘看到报道’限定；不得改写为承认所有指控或独立证明走私事实","created_utc":now,"modified_utc":now,"owner":"doubao-work-rc3"},
    {"claim_id":"C038","topic":"Sega投资者关系","claim":"Sega Enterprises, Ltd.是1997-08-19 NVIDIA投资者权利协议签署方，并在协议中获得特定财务信息与检查权。","status":"VERIFIED","supporting_source_ids":"RC3-S03","primary_locator":"S-1 Exhibit 4.3 §§2.1–2.2及签字栏","contrary_source_ids":"","note":"只证明协议所载投资关系与权利，不证明开发合同条款或付款金额","created_utc":now,"modified_utc":now,"owner":"doubao-work-rc3"},
    {"claim_id":"C039","topic":"Sega合同与金额","claim":"NV2/Dreamcast开发合同、终止协议、付款金额及付款凭证仍未取得。","status":"UNRESOLVED","supporting_source_ids":"S01;RC3-S03","primary_locator":"CHM pp.10–11；9份S-1链文件定向扫描","contrary_source_ids":"","note":"未在当前SEC链发现不等于文件从不存在；不得采用3dfx的Sega合同或媒体金额替代","created_utc":now,"modified_utc":now,"owner":"doubao-work-rc3"},
]
append_rows("claim_ledger.csv", "claim_id", claims, "claim_ledger.pre-rc3.csv")
print("APPEND RC3 OK")
