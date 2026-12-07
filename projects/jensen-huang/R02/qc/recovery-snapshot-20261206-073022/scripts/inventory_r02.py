from __future__ import annotations
import csv, hashlib, importlib.util, json, os, subprocess, sys, time, urllib.request
from pathlib import Path

R02 = Path(r'D:\AI-Studio\projects\jensen-huang\R02')
R01 = Path(r'D:\AI-Studio\projects\jensen-huang\R01')
RESEARCH = R02 / 'research'
RESEARCH.mkdir(parents=True, exist_ok=True)
COMMIT = '4d96da8f5d3b503acdd955bad8eff2b35019a4b0'
REPO = 'https://raw.githubusercontent.com/LYL-Z/ai-studio-workstation'


def sha256_file(path: Path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(8 * 1024 * 1024), b''):
            h.update(block)
    return h.hexdigest().upper()


def git_blob_sha1(data: bytes):
    return hashlib.sha1(f'blob {len(data)}\0'.encode() + data).hexdigest()


def ffprobe(path: Path):
    try:
        p = subprocess.run(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(path)], capture_output=True, text=True, timeout=90)
        if p.returncode:
            return {'decode_probe':'FAIL','error':p.stderr[-2000:]}
        d = json.loads(p.stdout)
        streams = []
        for s in d.get('streams',[]):
            streams.append({k:s.get(k) for k in ['index','codec_type','codec_name','width','height','pix_fmt','r_frame_rate','avg_frame_rate','sample_rate','channels','channel_layout','duration']})
        return {'decode_probe':'PASS','duration_s':float(d.get('format',{}).get('duration',0) or 0),'format_name':d.get('format',{}).get('format_name'),'bit_rate':d.get('format',{}).get('bit_rate'),'streams':streams}
    except Exception as e:
        return {'decode_probe':'FAIL','error':repr(e)}


def download_snapshot(name: str):
    rel = f'projects/jensen-huang/R01/03-doubao-personal/{name}'
    url = f'{REPO}/{COMMIT}/{rel}'
    req = urllib.request.Request(url, headers={'User-Agent':'R02-baseline-verifier/1.0'})
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read()
    out = RESEARCH / 'baseline-snapshot' / name
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_bytes(data)
    return {'name':name,'url':url,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest().upper(),'git_blob_sha1':git_blob_sha1(data),'path':str(out)}

# Fixed-commit snapshots, not writes to the open Canvas file.
snapshots = [download_snapshot(n) for n in ['quotes.csv','ARCHIVAL-LEADS.csv','HANDOFF.md']]
canvas_path = Path(r'D:\AI-Studio\r02-canvas-quotes.json')
comparison = {'commit':COMMIT,'snapshots':snapshots}
if canvas_path.exists():
    payload = json.loads(canvas_path.read_text(encoding='utf-8'))
    canvas_csv = payload['csv']
    (RESEARCH / 'canvas-quotes-raw.csv').write_text(canvas_csv,encoding='utf-8',newline='')
    def normalized_rows(text):
        rows = list(csv.reader(text.splitlines()))
        if not rows: return [], []
        header = rows[0]
        while header and header[-1]=='': header.pop()
        out=[]
        for row in rows[1:]:
            row = row[:len(header)] + [''] * max(0,len(header)-len(row))
            if not any(row): continue
            out.append(dict(zip(header,row)))
        return header,out
    ch, cr = normalized_rows(canvas_csv)
    remote_text = (RESEARCH / 'baseline-snapshot' / 'quotes.csv').read_text(encoding='utf-8-sig')
    rh, rr = normalized_rows(remote_text)
    cmap={r.get('quote_id'):r for r in cr}
    rmap={r.get('quote_id'):r for r in rr}
    diffs=[]
    for qid in sorted(set(cmap)|set(rmap)):
        if qid not in cmap: diffs.append({'quote_id':qid,'type':'REMOTE_ONLY'}); continue
        if qid not in rmap: diffs.append({'quote_id':qid,'type':'CANVAS_ONLY'}); continue
        for field in sorted(set(ch)|set(rh)):
            if cmap[qid].get(field,'') != rmap[qid].get(field,''):
                diffs.append({'quote_id':qid,'type':'FIELD_DIFF','field':field,'canvas':cmap[qid].get(field,''),'remote':rmap[qid].get(field,'')})
    comparison['quotes_canvas_vs_fixed']={'complete':payload.get('complete'),'canvas_rows':len(cr),'remote_rows':len(rr),'differences':diffs,'difference_count':len(diffs)}
    with (RESEARCH / 'baseline-snapshot' / 'quotes-comparison.json').open('w',encoding='utf-8') as f: json.dump(comparison['quotes_canvas_vs_fixed'],f,ensure_ascii=False,indent=2)
(RESEARCH / 'baseline-verification.json').write_text(json.dumps(comparison,ensure_ascii=False,indent=2),encoding='utf-8')

refs = [Path(r'D:\Jensenhuang\奥本海默\SVID_20261206_155312_1.mp4'),Path(r'D:\Jensenhuang\奥本海默\SVID_20261206_165531_1.mp4')]
ref_out=[]
for p in refs:
    item={'path':str(p),'exists':p.exists()}
    if p.exists():
        item.update({'bytes':p.stat().st_size,'mtime':p.stat().st_mtime,'sha256':sha256_file(p)})
        item.update(ffprobe(p))
    ref_out.append(item)
(RESEARCH / 'reference-films.json').write_text(json.dumps(ref_out,ensure_ascii=False,indent=2),encoding='utf-8')

mods=['cv2','numpy','PIL','scipy','opentimelineio','scenedetect','torch','whisper','faster_whisper','librosa','soundfile','pydub','fitz','pandas']
env={'python':sys.version,'modules':{m:bool(importlib.util.find_spec(m)) for m in mods},'gpu_lock_exists':Path(r'D:\AI-Studio\locks\gpu.lock').exists(),'processing_policy':'CPU inventory; GPU lock will be acquired before any GPU render or ASR'}
(RESEARCH / 'environment.json').write_text(json.dumps(env,ensure_ascii=False,indent=2),encoding='utf-8')

scan_roots=[R01/'02-workbuddy'/'originals',R01/'04-doubao-work'/'sources',R01/'03-doubao-personal'/'sources']
exclude_parts={'boundary-frames','reference-contact-sheets','av02-thumbs','av02-sheets','av02-keys','clip1-frames','clip2-frames','clip3-frames','verify-pages','contact_sheets','reference-check'}
exts={'.mp4','.mov','.mkv','.webm','.mp3','.wav','.m4a','.flac','.ogg','.jpg','.jpeg','.png'}
media=[]
for root in scan_roots:
    if not root.exists(): continue
    for p in root.rglob('*'):
        if not p.is_file() or p.suffix.lower() not in exts: continue
        if any(part.lower() in exclude_parts for part in p.parts): continue
        media.append(p)
media=sorted(set(media),key=lambda p:str(p).lower())
fields=['path','bytes','sha256','kind','decode_probe','duration_s','format_name','bit_rate','width','height','video_codec','audio_codec','sample_rate','channels','error']
with (RESEARCH / 'media-inventory.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields); w.writeheader()
    for i,p in enumerate(media,1):
        row={'path':str(p),'bytes':p.stat().st_size,'kind':'image' if p.suffix.lower() in {'.jpg','.jpeg','.png'} else 'av'}
        try: row['sha256']=sha256_file(p)
        except Exception as e: row['error']=repr(e)
        if row['kind']=='av':
            probe=ffprobe(p)
            row.update({k:probe.get(k,'') for k in ['decode_probe','duration_s','format_name','bit_rate','error']})
            vs=next((s for s in probe.get('streams',[]) if s.get('codec_type')=='video'),{})
            au=next((s for s in probe.get('streams',[]) if s.get('codec_type')=='audio'),{})
            row.update({'width':vs.get('width',''),'height':vs.get('height',''),'video_codec':vs.get('codec_name',''),'audio_codec':au.get('codec_name',''),'sample_rate':au.get('sample_rate',''),'channels':au.get('channels','')})
        else:
            try:
                from PIL import Image
                with Image.open(p) as im:
                    row.update({'decode_probe':'PASS','width':im.width,'height':im.height})
                    im.verify()
            except Exception as e:
                row.update({'decode_probe':'FAIL','error':repr(e)})
        w.writerow(row); f.flush()
        print(f'[{i}/{len(media)}] {p.name} {row.get("decode_probe")}',flush=True)
print(json.dumps({'media_count':len(media),'references':ref_out,'baseline':comparison},ensure_ascii=False),flush=True)
