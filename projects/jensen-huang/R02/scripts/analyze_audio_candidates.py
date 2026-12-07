from pathlib import Path
import json, numpy as np, soundfile as sf
from scipy.signal import resample_poly

proxy = Path(r'D:\AI-Studio\projects\jensen-huang\R02\assets\proxies\audio')
files = [
    proxy / 'MX/mx-zabriskie-what-does-anybody-know.wav',
    proxy / 'MX/mx-yamaha-ambient.wav',
    proxy / 'MX/mx-antti-luode.wav',
    proxy / 'FX/fx-restaurant.wav',
    proxy / 'FX/fx-dishwasher.wav',
    proxy / 'FX/fx-station-tunnel.wav',
    proxy / 'FX/fx-typewriter-ding.wav',
    proxy / 'FX/fx-typewriter.wav',
]
results = []
for path in files:
    if not path.exists() or path.stat().st_size == 0:
        results.append({'path': str(path), 'status': 'MISSING'})
        continue
    data, sr = sf.read(path, always_2d=True)
    mono = np.mean(data, axis=1)
    target_sr = 22050
    if sr != target_sr:
        from math import gcd
        g = gcd(sr, target_sr)
        mono = resample_poly(mono, target_sr // g, sr // g).astype(np.float32)
        sr = target_sr
    duration = len(mono) / sr
    windows = []
    for start in np.arange(0, duration, 5.0):
        x = mono[int(start * sr):int(min(duration, start + 5) * sr)]
        if len(x) < 128:
            continue
        rms = float(np.sqrt(np.mean(x * x) + 1e-12))
        spec = np.abs(np.fft.rfft(x * np.hanning(len(x))))
        freqs = np.fft.rfftfreq(len(x), 1 / sr)
        centroid = float(np.sum(spec * freqs) / (np.sum(spec) + 1e-12))
        windows.append({'start': round(float(start), 3), 'rms_db': round(20 * np.log10(rms + 1e-12), 2),
                        'peak_db': round(20 * np.log10(float(np.max(np.abs(x))) + 1e-12), 2),
                        'centroid_hz': round(centroid, 1)})
    results.append({'path': str(path), 'status': 'OK', 'sample_rate': sr, 'duration_s': duration,
                    'integrated_rms_db': round(20 * np.log10(float(np.sqrt(np.mean(mono * mono))) + 1e-12), 2),
                    'windows': windows})
    print(path.name, round(duration, 2), results[-1]['integrated_rms_db'], flush=True)
out = Path(r'D:\AI-Studio\projects\jensen-huang\R02\research\audio-candidate-analysis.json')
out.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding='utf-8')
print(out)
