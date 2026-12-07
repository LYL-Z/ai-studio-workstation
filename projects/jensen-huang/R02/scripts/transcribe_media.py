from pathlib import Path
import argparse, json, time, subprocess
import av
# Local compatibility: PyAV 19 removed the metadata_errors keyword used by faster-whisper 1.2.1.
# The decoded review WAVs do not need that optional metadata policy; all other arguments remain unchanged.
_av_open = av.open
def _compat_open(file, mode='r', **kwargs):
    kwargs.pop('metadata_errors', None)
    return _av_open(file, mode=mode, **kwargs)
av.open = _compat_open
from faster_whisper import WhisperModel

p = argparse.ArgumentParser()
p.add_argument('inputs', nargs='+')
p.add_argument('--model', default='base.en')
p.add_argument('--language', default='en')
p.add_argument('--outdir', default=r'D:\AI-Studio\projects\jensen-huang\R02\research\asr')
a = p.parse_args()
outdir = Path(a.outdir)
outdir.mkdir(parents=True, exist_ok=True)
model = WhisperModel(a.model, device='cpu', compute_type='int8', download_root=r'D:\AI-Studio\models\faster-whisper')
for name in a.inputs:
    path = Path(name)
    started = time.time()
    decoded = outdir / f'_decode-{path.stem}.wav'
    subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-i',str(path),
                    '-vn','-ac','1','-ar','16000','-c:a','pcm_s16le','-y',str(decoded)], check=True)
    segments, info = model.transcribe(str(decoded), language=a.language, beam_size=5,
        best_of=5, word_timestamps=True, vad_filter=True,
        condition_on_previous_text=False, temperature=0)
    result = {'source': str(path), 'model': a.model, 'language': info.language,
              'language_probability': info.language_probability, 'duration': info.duration,
              'segments': []}
    lines = []
    for s in segments:
        row = {'id': s.id, 'start': s.start, 'end': s.end, 'text': s.text,
               'avg_logprob': s.avg_logprob, 'no_speech_prob': s.no_speech_prob,
               'words': [{'start': w.start, 'end': w.end, 'word': w.word,
                          'probability': w.probability} for w in (s.words or [])]}
        result['segments'].append(row)
        line = f'[{s.start:09.3f} --> {s.end:09.3f}] {s.text.strip()}'
        lines.append(line)
        print(path.name, line, flush=True)
    result['elapsed_s'] = time.time() - started
    stem = path.stem
    (outdir / f'{stem}.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    (outdir / f'{stem}.txt').write_text('\n'.join(lines), encoding='utf-8')
    decoded.unlink(missing_ok=True)
    print('DONE', path.name, result['elapsed_s'], flush=True)
