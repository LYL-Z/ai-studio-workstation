from pathlib import Path
import subprocess, json
R=Path(r'D:\AI-Studio\projects\jensen-huang\R02')
SRC=R.parent/'R01'/'04-doubao-work'/'sources'/'commons-hearing-av02.webm'
OUT=R/'research'/'audio-selections'/'expanded-verification'
OUT.mkdir(parents=True,exist_ok=True)
windows=[
 ('opening-window',4292.0,38.0),
 ('early-window',1718.0,36.0),
 ('policy-window',1833.0,26.0),
 ('reflection-window',2076.0,30.0),
 ('final-truth-window',11928.0,52.0),
 ('final-rules-window',12096.0,40.0),
]
rows=[]
for name,start,duration in windows:
    pre=max(0,start-30); second=start-pre
    out=OUT/f'{name}.wav'
    subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-ss',str(pre),'-i',str(SRC),'-ss',str(second),
                    '-t',str(duration),'-vn','-af','apad','-ac','1','-ar','16000','-c:a','pcm_s16le','-y',str(out)],check=True)
    rows.append({'id':name,'source':str(SRC),'source_window_start':start,'duration':duration,'path':str(out)})
    print(out,flush=True)
(OUT/'windows.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')
