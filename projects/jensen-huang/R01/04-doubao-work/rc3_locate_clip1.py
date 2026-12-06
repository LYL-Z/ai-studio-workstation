# JH-R01-04 RC3: locate Warner Clip1 inside the Commons Senate webcast (AV-02)
# by cross-correlating audio energy envelopes. Same recording -> a sharp peak;
# different edit -> no peak. Output offset is in seconds from AV-02 window start.
import subprocess, numpy as np, json, os

S = r'D:\AI-Studio\projects\jensen-huang\R01\04-doubao-work\sources'
WIN_START = 4200     # AV-02 window start (1:10:00)
WIN_LEN = 1200       # 20 minutes of AV-02

def wav(src, start, dur, out, extra=None):
    cmd = ['ffmpeg', '-nostdin', '-loglevel', 'error', '-ss', str(start), '-i', src,
           '-t', str(dur), '-vn', '-ac', '1', '-ar', '8000', '-f', 'f32le', out]
    subprocess.run(cmd, check=True)

wav(os.path.join(S, 'commons-hearing-av02.webm'), WIN_START, WIN_LEN, 'av02_win.f32')
wav(os.path.join(S, 'hearing-warner-clip1.mp4'), 0, 404.4, 'clip1.f32')

a = np.fromfile('av02_win.f32', dtype=np.float32)
b = np.fromfile('clip1.f32', dtype=np.float32)
FR = 8000 // 100   # 10 ms frames
def env(x):
    n = len(x) // FR
    return np.sqrt((x[:n * FR].reshape(n, FR) ** 2).mean(axis=1) + 1e-12)
ea, eb = env(a), env(b)
ea = (ea - ea.mean()) / (ea.std() + 1e-9)
eb = (eb - eb.mean()) / (eb.std() + 1e-9)

# normalized cross-correlation via FFT
n = 1 << int(np.ceil(np.log2(len(ea) + len(eb))))
A = np.fft.rfft(ea, n); B = np.fft.rfft(eb, n)
cc = np.fft.irfft(A * np.conj(B), n)[:len(ea) - len(eb) + 1]
lag = int(np.argmax(cc))
peak = float(cc[lag] / (len(eb) + 1e-9))
# second-best peak outside +-2 s for a contrast figure
mask = np.ones_like(cc, dtype=bool)
mask[max(0, lag - 200):lag + 200] = False
second = float(cc[mask].max() / (len(eb) + 1e-9)) if mask.any() else float('nan')

res = {
    'av02_window_start_s': WIN_START,
    'clip1_located_at_av02_s': WIN_START + lag / 100.0,
    'offset_in_window_s': lag / 100.0,
    'corr_peak': peak,
    'corr_second_best': second,
    'peak_to_second_ratio': peak / (abs(second) + 1e-9),
    'envelope_frames_clip1': int(len(eb)),
    'note': 'Peak-to-second ratio > 3 with a single sharp peak = same recording; flat = no match.',
}
print(json.dumps(res, indent=1, ensure_ascii=False))
open(os.path.join(S, 'clip1-in-av02.json'), 'w', encoding='utf-8').write(json.dumps(res, indent=1))
