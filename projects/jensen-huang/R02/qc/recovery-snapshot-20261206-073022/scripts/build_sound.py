from pathlib import Path
import json, math, subprocess, re
import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly

ROOT = Path(r'D:\AI-Studio\projects\jensen-huang\R02')
TL = json.loads((ROOT/'timeline'/'r02-timeline.json').read_text(encoding='utf-8'))
SR = 48000
DUR = float(TL['meta']['duration'])
N = int(round(DUR*SR))
OUT = ROOT/'deliverables'/'audio'
OUT.mkdir(parents=True,exist_ok=True)
FXDIR = ROOT/'assets'/'proxies'/'audio'/'FX'
MXPATH = ROOT/'assets'/'proxies'/'audio'/'MX'/'mx-yamaha-ambient.wav'

def read_audio(path):
    data, sr = sf.read(str(path), always_2d=True, dtype='float64')
    if sr != SR:
        g = math.gcd(sr,SR)
        data = resample_poly(data, SR//g, sr//g, axis=0)
    if data.shape[1] == 1:
        data = np.repeat(data,2,axis=1)
    return data

def fade(x, fade_in=0.03, fade_out=0.03):
    y = x.copy()
    ni = min(len(y),int(fade_in*SR)); no = min(len(y),int(fade_out*SR))
    if ni: y[:ni] *= np.linspace(0,1,ni)[:,None]
    if no: y[-no:] *= np.linspace(1,0,no)[:,None]
    return y

def place(track, audio, start, gain=1.0):
    i = int(round(start*SR)); count = min(len(audio),N-i)
    if count > 0:
        track[i:i+count] += audio[:count]*gain

def rms_db(x):
    return 20*np.log10(max(1e-12,float(np.sqrt(np.mean(x*x)))))

def clip_seconds(x, start, duration, offset=0.0):
    a = int(round(offset*SR)); b = a+int(round(duration*SR))
    return x[a:b]

def envelope_automation(length, points):
    # points: (seconds, linear gain), smooth linear interpolation.
    t = np.arange(length)/SR
    xp = np.array([p[0] for p in points]); fp = np.array([p[1] for p in points])
    return np.interp(t,xp,fp)

DX = np.zeros((N,2),dtype=np.float64)
FX = np.zeros((N,2),dtype=np.float64)
MX = np.zeros((N,2),dtype=np.float64)
report = {'sample_rate':SR,'duration_s':DUR,'dx_events':[],'fx_events':[],
          'music_source':str(MXPATH),'music_license':'CC0 (R01 source record)',
          'human_aesthetic_listening':'Not completed; technical mix only',
          'notes':['No synthesized voices.','No Oppenheimer music.','Full silence after 163.48 seconds.']}
hp = butter(2,65/(SR/2),btype='highpass',output='sos')
for event in TL['audio_events']:
    x = read_audio(event['asset'])
    x = clip_seconds(x,0,event['duration'])
    x = sosfilt(hp,x,axis=0)
    mono = x.mean(axis=1)
    active = np.abs(mono) > max(0.002, np.percentile(np.abs(mono),25))
    level = rms_db(mono[active] if active.any() else mono)
    gain = float(np.clip(10**((-20.5-level)/20),0.55,2.8))
    peak = float(np.max(np.abs(x))*gain)
    if peak > 0.72:
        gain *= 0.72/peak
    x = fade(x,0.025,0.045)*gain
    place(DX,x,event['start'])
    report['dx_events'].append({**event,'measured_rms_db_before':round(level,2),'gain':round(gain,4),
                                'rms_db_after':round(rms_db(x),2)})

fx_specs = [
    {'id':'FX01-room-pressure','file':'fx-station-tunnel.wav','start':0.0,'duration':18.4,'offset':4.0,'gain':0.055,'fi':1.2,'fo':1.5,'purpose':'institutional room / opening bridge'},
    {'id':'FX02-restaurant','file':'fx-restaurant.wav','start':17.4,'duration':25.0,'offset':0.0,'gain':0.16,'fi':1.0,'fo':1.6,'purpose':'labor, plates and human scale'},
    {'id':'FX03-water-machine','file':'fx-dishwasher.wav','start':19.8,'duration':25.2,'offset':12.0,'gain':0.045,'fi':1.4,'fo':2.0,'purpose':'water to machine sound bridge'},
    {'id':'FX04-machine-bed','file':'fx-dishwasher.wav','start':42.0,'duration':58.2,'offset':65.0,'gain':0.065,'fi':2.0,'fo':1.8,'purpose':'machine air and infrastructure'},
    {'id':'FX05-written-origin','file':'fx-typewriter.wav','start':31.7,'duration':10.6,'offset':0.0,'gain':0.035,'fi':0.7,'fo':1.0,'purpose':'written testimony texture'},
    {'id':'FX06-governance-paper','file':'fx-typewriter.wav','start':99.7,'duration':16.7,'offset':8.0,'gain':0.048,'fi':0.7,'fo':1.0,'purpose':'SEC and public statements'},
    {'id':'FX07-final-room','file':'fx-station-tunnel.wav','start':113.0,'duration':50.48,'offset':28.0,'gain':0.038,'fi':1.5,'fo':1.0,'purpose':'hearing room continuity and final withdrawal'},
]
for spec in fx_specs:
    x = read_audio(FXDIR/spec['file'])
    x = clip_seconds(x,0,spec['duration'],spec['offset'])
    x = fade(x,spec['fi'],spec['fo'])
    place(FX,x,spec['start'],spec['gain'])
    report['fx_events'].append({**spec,'rms_db_after_gain':round(rms_db(x*spec['gain']),2)})

music = read_audio(MXPATH)
music = clip_seconds(music,0,DUR)
if len(music)<N:
    music = np.pad(music,((0,N-len(music)),(0,0)))
points = [(0,0.10),(4.2,0.10),(5.0,0.13),(17.5,0.13),(18.2,0.15),(41.5,0.15),
          (42.2,0.23),(66.4,0.25),(67.0,0.06),(68.7,0.06),(69.2,0.22),(89.7,0.24),
          (90.2,0.16),(99.6,0.16),(100.2,0.19),(113.2,0.19),(113.8,0.12),
          (129.7,0.12),(130.2,0.065),(150.0,0.065),(150.5,0.085),(161.8,0.085),
          (162.0,0.055),(163.48,0.0),(170.0,0.0)]
automation = envelope_automation(N,points)
MX = music[:N]*automation[:,None]
report['music_automation'] = [{'time_s':float(t),'linear_gain':float(g)} for t,g in points]
# Ensure the ending is genuinely silent in every stem.
silence_start = int(round(163.48*SR))
DX[silence_start:] = 0
FX[silence_start:] = 0
MX[silence_start:] = 0
premaster = DX+FX+MX
peak = float(np.max(np.abs(premaster)))
if peak > 0.88:
    trim = 0.88/peak
    DX *= trim; FX *= trim; MX *= trim; premaster *= trim
else:
    trim = 1.0
report['premaster_sample_peak'] = float(np.max(np.abs(premaster)))
report['premaster_trim_gain'] = trim
for name,data in [('DX',DX),('FX',FX),('MX',MX),('JENSEN-HUANG-R02-PREMASTER-V1',premaster)]:
    sf.write(str(OUT/f'{name}.wav'),data,SR,subtype='PCM_24')
    report[f'{name}_rms_db'] = round(rms_db(data),2)

# Two-pass loudness normalization for the review master.
def loudnorm_measures(path):
    cmd = ['ffmpeg','-hide_banner','-nostats','-i',str(path),'-af','loudnorm=I=-16:TP=-1:LRA=11:print_format=json','-f','null','-']
    p = subprocess.run(cmd,capture_output=True,text=True,encoding='utf-8',errors='replace')
    matches = re.findall(r'\{\s*"input_i".*?\}',p.stderr,re.S)
    if not matches:
        raise RuntimeError('Unable to parse loudnorm measurements: '+p.stderr[-2000:])
    return json.loads(matches[-1])
measured = loudnorm_measures(OUT/'JENSEN-HUANG-R02-PREMASTER-V1.wav')
master = OUT/'JENSEN-HUANG-R02-MIX-V1.wav'
af = ('loudnorm=I=-16:TP=-1:LRA=11:'
      f'measured_I={measured["input_i"]}:measured_TP={measured["input_tp"]}:'
      f'measured_LRA={measured["input_lra"]}:measured_thresh={measured["input_thresh"]}:'
      f'offset={measured["target_offset"]}:linear=true:print_format=summary')
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-i',str(OUT/'JENSEN-HUANG-R02-PREMASTER-V1.wav'),
                '-af',af,'-ar',str(SR),'-c:a','pcm_s24le','-y',str(master)],check=True)
report['loudnorm_first_pass'] = measured
report['loudnorm_final_pass'] = loudnorm_measures(master)
report['master'] = str(master)
(ROOT/'research'/'sound-mix-report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'master':str(master),'final_loudness':report['loudnorm_final_pass']},indent=2),flush=True)
