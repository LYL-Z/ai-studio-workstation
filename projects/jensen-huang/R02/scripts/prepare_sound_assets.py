from pathlib import Path
import hashlib, json, subprocess

R01 = Path(r'D:\AI-Studio\projects\jensen-huang\R01\02-workbuddy\originals')
R02 = Path(r'D:\AI-Studio\projects\jensen-huang\R02')
OUT = R02 / 'assets' / 'proxies' / 'audio'
OUT.mkdir(parents=True, exist_ok=True)
items = [
    (R02 / 'assets/licensed/music/chris-zabriskie-what-does-anybody-know.ccby4.ogg', 'MX', 'mx-zabriskie-what-does-anybody-know.wav'),
    (R01 / 'music-ambient-yamaha-ck61-cc0.flac', 'MX', 'mx-yamaha-ambient.wav'),
    (R01 / 'music-drone-antti-luode-ccby3.mp3', 'MX', 'mx-antti-luode.wav'),
    (R01 / 'sound-restaurant-ambience.ogg', 'FX', 'fx-restaurant.wav'),
    (R01 / 'sound-dishwasher-end.ogg', 'FX', 'fx-dishwasher.wav'),
    (R01 / 'sound-station-tunnel.ogg', 'FX', 'fx-station-tunnel.wav'),
    (R01 / 'sound-typewriter-ding.wav', 'FX', 'fx-typewriter-ding.wav'),
    (R01 / 'sound-typewriter.ogg', 'FX', 'fx-typewriter.wav'),
]
records = []
for src, group, name in items:
    dst = OUT / group / name
    dst.parent.mkdir(parents=True, exist_ok=True)
    try:
        subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-i', str(src),
                        '-ar', '48000', '-ac', '2', '-c:a', 'pcm_s24le', '-y', str(dst)], check=True)
        records.append({'source': str(src), 'path': str(dst), 'group': group, 'status': 'OK',
                        'bytes': dst.stat().st_size, 'sha256': hashlib.sha256(dst.read_bytes()).hexdigest().upper()})
        print('OK', name, flush=True)
    except Exception as e:
        records.append({'source': str(src), 'path': str(dst), 'group': group, 'status': 'ERROR', 'error': repr(e)})
        print('ERROR', name, repr(e), flush=True)
(R02 / 'research' / 'sound-proxy-manifest.json').write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding='utf-8')
