from pathlib import Path
import argparse, json, time, wave
from vosk import Model, KaldiRecognizer, SetLogLevel

p = argparse.ArgumentParser()
p.add_argument('inputs', nargs='+')
p.add_argument('--model', default=r'D:\AI-Studio\models\vosk\vosk-model-small-en-us-0.15')
p.add_argument('--outdir', default=r'D:\AI-Studio\projects\jensen-huang\R02\research\asr-vosk')
a = p.parse_args()
SetLogLevel(-1)
outdir = Path(a.outdir)
outdir.mkdir(parents=True, exist_ok=True)
model = Model(a.model)
for item in a.inputs:
    path = Path(item)
    started = time.time()
    wf = wave.open(str(path), 'rb')
    if wf.getnchannels() != 1 or wf.getsampwidth() != 2 or wf.getframerate() != 16000:
        raise ValueError(f'Expected mono 16-bit 16 kHz WAV: {path}')
    rec = KaldiRecognizer(model, wf.getframerate())
    rec.SetWords(True)
    segments = []
    while True:
        data = wf.readframes(8000)
        if len(data) == 0:
            break
        if rec.AcceptWaveform(data):
            row = json.loads(rec.Result())
            if row.get('text'):
                segments.append(row)
    row = json.loads(rec.FinalResult())
    if row.get('text'):
        segments.append(row)
    wf.close()
    lines = []
    for row in segments:
        words = row.get('result', [])
        start = words[0]['start'] if words else None
        end = words[-1]['end'] if words else None
        lines.append(f'[{start} --> {end}] {row["text"]}')
    result = {'source': str(path), 'model': a.model, 'segments': segments,
              'elapsed_s': time.time() - started}
    (outdir / f'{path.stem}.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    (outdir / f'{path.stem}.txt').write_text('\n'.join(lines), encoding='utf-8')
    print('DONE', path.name, result['elapsed_s'], flush=True)
