from pathlib import Path
import csv, hashlib, json
import soundfile as sf

ROOT = Path(r'D:\AI-Studio\projects\jensen-huang\R02')
DATA = json.loads((ROOT / 'timeline' / 'r02-timeline.json').read_text(encoding='utf-8'))

def rows(name):
    with (ROOT / name).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(4 * 1024 * 1024), b''):
            h.update(block)
    return h.hexdigest().upper()

assets = rows('ASSET-MANIFEST.csv')
rights = rows('RIGHTS-CLEARANCE.csv')
problems = []
for row in assets:
    p = Path(row['local_path'])
    if not p.is_file():
        problems.append({'asset': str(p), 'problem': 'missing'})
        continue
    actual_hash = sha(p)
    if actual_hash != row['sha256']:
        problems.append({'asset': str(p), 'problem': 'sha256_mismatch', 'expected': row['sha256'], 'actual': actual_hash})
    if p.stat().st_size != int(row['bytes']):
        problems.append({'asset': str(p), 'problem': 'byte_count_mismatch'})
    if p.suffix.lower() == '.wav' and row['duration_seconds']:
        info = sf.info(str(p))
        duration = info.frames / info.samplerate
        if abs(duration - float(row['duration_seconds'])) > 0.0001:
            problems.append({'asset': str(p), 'problem': 'duration_mismatch', 'actual': duration})

shots = {s['id']: s for s in DATA['shots']}
def stext(shot_id):
    return json.dumps(shots[shot_id], ensure_ascii=False).upper()
cues = DATA['subtitle_events']
text_by_dx = {}
for cue in cues:
    text_by_dx.setdefault(cue['dx'], []).append(cue['en'].replace('\n', ' '))
checks = {
    '38_shots': len(shots) == 38,
    '10_real_dialogue_events': len(DATA['audio_events']) == 10,
    '22_subtitle_cues': len(cues) == 22,
    'alexnet_1_2_million_images': '1.2 MILLION TRAINING IMAGES' in stext('S020'),
    'alexnet_60_million_parameters': '60 MILLION PARAMETERS' in stext('S020'),
    'geforce_hardware_t_and_l': 'HARDWARE TRANSFORM & LIGHTING' in stext('S016'),
    'dgx_b200_and_gb200_distinct': 'DGX B200' in stext('S022') and 'GB200 NVL72' in stext('S024') and shots['S022']['asset'] != shots['S024']['asset'],
    'no_dgx_spark_mislabel': not any('SPARK' in json.dumps(s, ensure_ascii=False).upper() for s in DATA['shots']),
    'reinstatement_not_investigation_end': 'REINSTATEMENT DECISION' in stext('S031') and 'INVESTIGATION CONTINUES' in stext('S032'),
    'opening_many_people_and_yes': 'many people' in text_by_dx['DX01'][-1] and 'ultimately, yes' in text_by_dx['DX01'][-1],
    'closing_question_or_structure': 'you or Donald Trump?' in ' '.join(text_by_dx['DX09']),
    'closing_answer_official_structure': 'In a statement made by them' in ' '.join(text_by_dx['DX09']) and 'it is their assessment.' in ' '.join(text_by_dx['DX09']),
    'cofounding_complete': 'here in the United States.' in ' '.join(text_by_dx['DX06']),
    'all_dx_same_av02_source_family': all('AV-02' in str(next(a for a in assets if a['local_path'] == e['asset'])['source_locator']) for e in DATA['audio_events']),
    'no_ai_generated_media': all(a['ai_generated'] == 'NO' for a in assets),
    'asset_hashes_and_durations_match': not problems,
    'all_assets_local_review_only': all(a['release_status'] == 'LOCAL REVIEW ONLY' for a in assets),
    'rights_release_pending': len(rights) == len(assets) and all(r['clearance_status'] == 'PENDING / LOCAL DIRECTOR ASSEMBLY ONLY' for r in rights),
}
report = {
    'factual_checks': checks,
    'factual_pass': all(checks.values()),
    'asset_count': len(assets),
    'asset_hash_problems': problems,
    'rights_clearance_complete': False,
    'public_release_authorized': False,
    'rights_reason': f'All {len(assets)} assets remain explicitly pending final source/license/likeness/embedded-content review; local director assembly only.',
    'required_before_public_release': [
        'Verify CC BY / CC BY-SA author, title, source and license attribution.',
        'Resolve share-alike obligations for adaptations and final distribution.',
        'Review SenateGov, NVIDIA, SEC, paper, portrait and embedded-content use terms.',
        'Confirm music and each FX source record, not merely its local proxy filename.',
        'Obtain director/legal clearance; do not infer permission from public availability.',
    ],
}
(ROOT / 'research' / 'factual-rights-verification.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps(report, ensure_ascii=False, indent=2))
if not report['factual_pass']:
    raise SystemExit(1)
