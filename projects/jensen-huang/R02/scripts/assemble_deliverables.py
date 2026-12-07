from pathlib import Path
import argparse, hashlib, json, subprocess, sys

ROOT = Path(r'D:\AI-Studio\projects\jensen-huang\R02')
DEL = ROOT / 'deliverables'
CLEAN = DEL / 'JENSEN-HUANG-R02-CLEAN-TIMING-R3.mp4'
MIX = DEL / 'audio' / 'JENSEN-HUANG-R02-MIX-V1.wav'
OUTPUTS = {
    'english_master': DEL / 'JENSEN-HUANG-R02-DIRECTORS-ASSEMBLY-V1.mp4',
    'chinese_review': DEL / 'JENSEN-HUANG-R02-ZH-REVIEW-V1.mp4',
    'no_hard_subs': DEL / 'JENSEN-HUANG-R02-NO-SUBS-V1.mp4',
    'review_proxy': DEL / 'JENSEN-HUANG-R02-REVIEW-PROXY-V1.mp4',
}
COMMENT = 'Independent unofficial concept trailer; internal director review; rights clearance pending; TIMING-R3; no synthetic Jensen Huang portrait.'

def run(cmd):
    print('RUN', ' '.join(str(x) for x in cmd), flush=True)
    subprocess.run([str(x) for x in cmd], cwd=ROOT, check=True)

def probe(path):
    return json.loads(subprocess.check_output([
        'ffprobe', '-v', 'error', '-count_frames', '-show_entries',
        'format=duration,size,bit_rate:stream=index,codec_type,codec_name,width,height,r_frame_rate,avg_frame_rate,nb_frames,nb_read_frames,sample_rate,channels,start_time,duration',
        '-of', 'json', str(path)
    ], text=True))

def sha256(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(4 * 1024 * 1024), b''):
            h.update(block)
    return h.hexdigest().upper()

def common_output():
    return ['-map_metadata', '-1', '-metadata', 'title=JENSEN HUANG — R02 Directors Assembly',
            '-metadata', f'comment={COMMENT}', '-movflags', '+faststart', '-t', '170.000']

def burn_subtitles(language, output):
    ass = f'subtitles/JENSEN-HUANG-R02-{language}.ass'
    run(['ffmpeg', '-hide_banner', '-y', '-i', CLEAN, '-i', MIX,
         '-map', '0:v:0', '-map', '1:a:0', '-vf', f'ass={ass}',
         '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p',
         '-r', '24', '-frames:v', '4080', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000',
         *common_output(), output])

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--overwrite', action='store_true')
    args = parser.parse_args()
    for path in (CLEAN, MIX):
        if not path.is_file():
            raise FileNotFoundError(path)
    clean_probe = probe(CLEAN)
    video = next(s for s in clean_probe['streams'] if s['codec_type'] == 'video')
    assert int(video.get('nb_read_frames') or video['nb_frames']) == 4080, clean_probe
    assert video['r_frame_rate'] == '24/1', clean_probe
    assert abs(float(clean_probe['format']['duration']) - 170.0) < 0.02, clean_probe
    for output in OUTPUTS.values():
        if output.exists() and not args.overwrite:
            raise FileExistsError(f'Refusing to overwrite existing master: {output}')

    burn_subtitles('EN', OUTPUTS['english_master'])
    burn_subtitles('ZH', OUTPUTS['chinese_review'])
    run(['ffmpeg', '-hide_banner', '-y', '-i', CLEAN, '-i', MIX,
         '-map', '0:v:0', '-map', '1:a:0', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k',
         '-ar', '48000', *common_output(), OUTPUTS['no_hard_subs']])
    run(['ffmpeg', '-hide_banner', '-y', '-i', OUTPUTS['english_master'],
         '-map', '0:v:0', '-map', '0:a:0', '-vf', 'scale=960:540:flags=lanczos',
         '-c:v', 'libx264', '-preset', 'fast', '-crf', '28', '-maxrate', '1600k',
         '-bufsize', '3200k', '-pix_fmt', 'yuv420p', '-r', '24', '-frames:v', '4080',
         '-c:a', 'aac', '-b:a', '128k', '-ar', '48000', *common_output(), OUTPUTS['review_proxy']])

    report = {'timeline_version': 'TIMING-R3', 'clean_picture': str(CLEAN), 'outputs': {}}
    for role, path in OUTPUTS.items():
        info = probe(path)
        v = next(s for s in info['streams'] if s['codec_type'] == 'video')
        a = next(s for s in info['streams'] if s['codec_type'] == 'audio')
        frames = int(v.get('nb_read_frames') or v['nb_frames'])
        assert frames == 4080, (role, frames)
        assert v['r_frame_rate'] == '24/1', (role, v)
        report['outputs'][role] = {
            'path': str(path), 'probe': info, 'sha256': sha256(path),
            'frames_verified': frames, 'audio_codec': a['codec_name'],
        }
        print(role, path.name, info['format']['duration'], frames, flush=True)
    (ROOT / 'research' / 'assembly-manifest.json').write_text(
        json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    print('ASSEMBLY COMPLETE', flush=True)

if __name__ == '__main__':
    main()
