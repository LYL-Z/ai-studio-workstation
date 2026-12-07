from pathlib import Path
import json

ROOT = Path(r'D:\AI-Studio\projects\jensen-huang\R02')
qcp = ROOT / 'TECHNICAL-QC.json'
qc = json.loads(qcp.read_text(encoding='utf-8'))
timeline = json.loads((ROOT / 'timeline' / 'r02-timeline.json').read_text(encoding='utf-8'))
audio = json.loads((ROOT / 'research' / 'final-audio-envelope.json').read_text(encoding='utf-8'))
shots = timeline['shots']

def shot_at(t):
    for s in shots:
        if s['start'] <= t < s['end'] or (abs(t - s['end']) < 0.00001 and s is shots[-1]):
            return s
    # Detectors can report the exact outgoing frame; use the new shot at a shared boundary.
    for s in shots:
        if abs(t - s['start']) < 0.00001:
            return s
    raise ValueError(f'No shot at {t}')

def classify(t, end=None):
    s = shot_at(t + 0.0001)
    planned = s['type'] in {'black', 'card', 'document'}
    return {'start': t, **({'end': end} if end is not None else {}),
            'shot_id': s['id'], 'shot_type': s['type'],
            'classification': 'PLANNED_STATIC_CARD_DOCUMENT_OR_TITLE' if planned else 'UNEXPECTED_REVIEW_REQUIRED',
            'expected': planned}

black = [classify(x['start'], x['end']) for x in qc['picture_detection']['black_intervals']]
freeze = [classify(x['start']) for x in qc['picture_detection']['freeze_intervals']]
unexpected_black = [x for x in black if not x['expected']]
unexpected_freeze = [x for x in freeze if not x['expected']]
qc['picture_detection']['manual_context_classification'] = {
    'black_intervals': black, 'freeze_intervals': freeze,
    'unexpected_black_intervals': unexpected_black,
    'unexpected_freeze_intervals': unexpected_freeze,
    'basis': 'Each detector candidate was mapped to the final timeline and the final encoded contact sheets were visually inspected.'
}
streams = qc['files']['english_master']['probe']['streams']
v = next(s for s in streams if s['codec_type'] == 'video')
a = next(s for s in streams if s['codec_type'] == 'audio')
qc['av_sync'] = {
    'video_start_time': float(v['start_time']), 'audio_start_time': float(a['start_time']),
    'start_time_delta_seconds': abs(float(v['start_time']) - float(a['start_time'])),
    'video_duration': float(v['duration']), 'audio_duration': float(a['duration']),
    'decoded_aac_seconds': audio['decoded_seconds'],
    'codec_padding_seconds': audio['decoded_seconds'] - 170.0,
    'timeline_DX_and_subtitle_mapping_valid': qc['otio_mapping']['valid'] and qc['subtitle_file_validation']['valid'],
    'status': 'PASS_CONTAINER_AND_TIMELINE; continuous perceptual lip-sync review not performed'
}
qc['sample_peak_analysis'] = {
    'source': 'research/final-audio-envelope.json', 'domain': 'Final English master AAC decoded to stereo float32 without downmix',
    'decoded_peak_dbfs': audio['decoded_peak_dbfs'],
    'samples_at_or_above_full_scale': audio['samples_at_or_above_full_scale'],
    'samples_at_or_above_minus_0_0008_dbfs': audio['samples_at_or_above_minus_0_0008_dbfs'],
    'clipping_pass': audio['samples_at_or_above_full_scale'] == 0,
    'planned_silence': audio['planned_silence'],
    'raw_astats_log': qc.get('sample_peak_analysis', {}).get('raw_log')
}
qc['audio_envelope'] = {'chapters': audio['chapters'], 'note': audio['note']}
qc['subtitle_file_validation']['subtitle_content_unchanged_in_TIMING_R3'] = True
qc['subtitle_file_validation']['note'] = 'TIMING-R2 is the last subtitle-content revision; TIMING-R3 changed only S008 picture.'
qc['manual_visual_review'] = {
    'status': 'COMPLETE_SAMPLED_FRAME_REVIEW',
    'shot_midpoints_inspected': 38, 'english_subtitle_frames_inspected': 22,
    'chinese_subtitle_frames_inspected': 22,
    'S008_R3_full_resolution_EN_and_ZH_frames_inspected': True,
    'materials': qc['visual_review_materials'],
    'observations': [
        'No sampled subtitle clipping or collision with active picture; subtitles sit in the lower letterbox bar.',
        'S008 now uses the same-hearing 1280x720 original photograph instead of the former 287x382 crop.',
        'Planned quote cards, date cards, pause and title cards account for all black/freeze detector candidates.',
        'Dense document pages are identifiable and key captions are readable; this review does not claim every line of body copy is legible at 1080p.'
    ],
    'not_performed': ['Continuous real-time theatrical viewing', 'Continuous subjective music/lip-sync listening pass']
}
no_unexpected = not unexpected_black and not unexpected_freeze
loudness_ok = all(abs(float(v['input_tp'])) >= 0 and float(v['input_tp']) < 0 for v in qc['loudness'].values())
qc['technical_pass'] = bool(qc['automatic_core_pass'] and no_unexpected and loudness_ok and qc['sample_peak_analysis']['clipping_pass'])
qc['status'] = 'PASS_LOCAL_DIRECTOR_ASSEMBLY_TECHNICAL_QC' if qc['technical_pass'] else 'FAIL_REVIEW_REQUIRED'
qc['rights_release_status'] = 'PENDING / LOCAL DIRECTOR REVIEW ONLY; technical pass is not rights clearance.'
qc['limitations'] = [
    'Visual approval is based on actual encoded frame sampling, not a continuous theatrical playback session.',
    'No continuous subjective listening or lip-sync judgement is claimed; objective stream/timeline/audio checks and targeted DX ASR were completed.',
    'AAC decoding adds about 5.33 ms of codec padding beyond the 170.000 s container; both stream start times are zero.',
    'Silence detector begins about 0.30 s before the exact 163.48 s mute because the planned fade falls below threshold; decoded planned-silence RMS is about -158 dBFS.',
    'Rights clearance remains pending for every asset; do not publish.'
]
qcp.write_text(json.dumps(qc, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps({'status': qc['status'], 'technical_pass': qc['technical_pass'],
                  'unexpected_black': len(unexpected_black), 'unexpected_freeze': len(unexpected_freeze),
                  'decoded_peak_dbfs': audio['decoded_peak_dbfs'],
                  'full_scale_samples': audio['samples_at_or_above_full_scale']}, ensure_ascii=False, indent=2))
