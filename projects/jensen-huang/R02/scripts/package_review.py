from pathlib import Path
import hashlib, zipfile

ROOT = Path(r'D:\AI-Studio\projects\jensen-huang\R02')
ZIP_PATH = ROOT / 'CHATGPT-R02-REVIEW-PACK.zip'

def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(4 * 1024 * 1024), b''):
            h.update(block)
    return h.hexdigest().upper()

review_rel = [
    'DIRECTOR-TREATMENT.md', 'NARRATION-AND-TITLES.md', 'TRAILER-BEATS-170S.md',
    'VISUAL-MOTIF-MAP.md', 'EDIT-SCRIPT.csv', 'SHOT-LIST.csv',
    'ASSET-MANIFEST.csv', 'QUOTE-AND-CLAIM-MAP.csv', 'RIGHTS-CLEARANCE.csv',
    'SUBTITLE-EVIDENCE.csv', 'timeline/r02-timeline.json', 'timeline.otio',
    'subtitles/JENSEN-HUANG-R02-EN.srt', 'subtitles/JENSEN-HUANG-R02-ZH.srt',
    'subtitles/JENSEN-HUANG-R02-EN.ass', 'subtitles/JENSEN-HUANG-R02-ZH.ass',
    'R02-RECOVERY-STATE.md', 'TECHNICAL-QC.json', 'ARTISTIC-SELF-REVIEW.md',
    'FACTUAL-AND-RIGHTS-QC.md', 'AI-USAGE-REPORT.md', 'REVISION-LOG.md',
    'HANDOFF.md', 'R02-CHECKPOINT.json',
    'research/assembly-manifest.json', 'research/otio-validation.json',
    'research/subtitle-validation.json', 'research/factual-rights-verification.json',
    'research/sound-mix-report.json', 'research/master-media-selections.json',
    'research/final-audio-envelope.json',
    'qc/FINAL-SHOT-CONTACT-SHEET.jpg',
    'qc/FINAL-SUBTITLES-EN-CONTACT-SHEET.jpg',
    'qc/FINAL-SUBTITLES-ZH-CONTACT-SHEET.jpg',
    'scripts/render_master.py', 'scripts/build_sound.py', 'scripts/generate_subtitles.py',
    'scripts/generate_timeline_documents.py', 'scripts/assemble_deliverables.py',
    'scripts/qc_master.py', 'scripts/verify_factual_rights.py',
    'scripts/analyze_final_audio.py', 'scripts/finalize_qc.py',
    'scripts/revise_timing_v1.py', 'scripts/prepare_master_media.py',
]
review_files = [ROOT / rel for rel in review_rel]
missing = [str(p) for p in review_files if not p.is_file()]
if missing:
    raise FileNotFoundError('Review-pack inputs missing: ' + '; '.join(missing))

contents_path = ROOT / 'qc' / 'REVIEW-PACK-CONTENTS.sha256'
contents_path.write_text('\n'.join(f'{sha(p)} *{p.relative_to(ROOT).as_posix()}' for p in review_files) + '\n', encoding='utf-8')
readme = '''JENSEN HUANG R02 — CHATGPT DIRECTOR REVIEW PACK

TIMING-R3 / 170 seconds / 24 fps / 4080 frames / 38 shots.
Independent, unofficial concept trailer. Internal director review only. Rights pending.

This lightweight package contains the original script/treatment, second-by-second edit
script, editable timeline, evidence and rights maps, subtitles, QC reports, reproducible
scripts and low-resolution review contact sheets. It deliberately excludes full third-party
media, original hearing recordings, reference films, WAV stems, credentials and final MP4s.
The actual MP4s remain in the local R02 deliverables directory.

Read HANDOFF.md first, then TECHNICAL-QC.json and ARTISTIC-SELF-REVIEW.md.
'''
with zipfile.ZipFile(ZIP_PATH, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=7) as z:
    z.writestr('README.txt', readme)
    z.write(contents_path, contents_path.relative_to(ROOT).as_posix())
    for path in review_files:
        z.write(path, path.relative_to(ROOT).as_posix())

final_rel = [
    'deliverables/JENSEN-HUANG-R02-DIRECTORS-ASSEMBLY-V1.mp4',
    'deliverables/JENSEN-HUANG-R02-ZH-REVIEW-V1.mp4',
    'deliverables/JENSEN-HUANG-R02-NO-SUBS-V1.mp4',
    'deliverables/JENSEN-HUANG-R02-REVIEW-PROXY-V1.mp4',
    'deliverables/JENSEN-HUANG-R02-CLEAN-TIMING-R3.mp4',
    'deliverables/audio/DX.wav', 'deliverables/audio/FX.wav', 'deliverables/audio/MX.wav',
    'deliverables/audio/JENSEN-HUANG-R02-PREMASTER-V1.wav',
    'deliverables/audio/JENSEN-HUANG-R02-MIX-V1.wav',
    'R02-RECOVERY-STATE.md', 'R02-CHECKPOINT.json', 'TECHNICAL-QC.json',
    'ARTISTIC-SELF-REVIEW.md', 'FACTUAL-AND-RIGHTS-QC.md', 'AI-USAGE-REPORT.md',
    'REVISION-LOG.md', 'HANDOFF.md', 'DIRECTOR-TREATMENT.md', 'NARRATION-AND-TITLES.md',
    'TRAILER-BEATS-170S.md', 'VISUAL-MOTIF-MAP.md', 'EDIT-SCRIPT.csv', 'SHOT-LIST.csv',
    'ASSET-MANIFEST.csv', 'QUOTE-AND-CLAIM-MAP.csv', 'RIGHTS-CLEARANCE.csv',
    'SUBTITLE-EVIDENCE.csv', 'timeline/r02-timeline.json', 'timeline.otio',
    'subtitles/JENSEN-HUANG-R02-EN.srt', 'subtitles/JENSEN-HUANG-R02-ZH.srt',
    'subtitles/JENSEN-HUANG-R02-EN.ass', 'subtitles/JENSEN-HUANG-R02-ZH.ass',
    'qc/FINAL-SHOT-CONTACT-SHEET.jpg', 'qc/FINAL-SUBTITLES-EN-CONTACT-SHEET.jpg',
    'qc/FINAL-SUBTITLES-ZH-CONTACT-SHEET.jpg', 'qc/STORYBOARD-CONTACT-SHEET.jpg',
    'research/assembly-manifest.json', 'research/otio-validation.json',
    'research/subtitle-validation.json', 'research/factual-rights-verification.json',
    'research/sound-mix-report.json', 'research/master-media-selections.json',
    'research/final-audio-envelope.json',
    'CHATGPT-R02-REVIEW-PACK.zip',
]
final_rel += [p.relative_to(ROOT).as_posix() for p in sorted((ROOT / 'scripts').glob('*.py'))]
seen = set()
final_files = []
for rel in final_rel:
    if rel not in seen:
        seen.add(rel)
        p = ROOT / rel
        if not p.is_file():
            raise FileNotFoundError(p)
        final_files.append(p)
manifest = ROOT / 'MANIFEST.sha256'
manifest.write_text('\n'.join(f'{sha(p)} *{p.relative_to(ROOT).as_posix()}' for p in final_files) + '\n', encoding='utf-8')
print(f'REVIEW PACK: {ZIP_PATH} ({ZIP_PATH.stat().st_size} bytes, {len(review_files)+2} entries)')
print(f'MANIFEST: {manifest} ({len(final_files)} files)')
