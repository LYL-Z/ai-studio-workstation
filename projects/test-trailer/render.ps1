$ErrorActionPreference = 'Stop'
Set-Location 'D:\AI-Studio\projects\test-trailer'

$filter = @'
[0:v]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,zoompan=z='min(zoom+0.00055,1.14)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=192:s=1920x1080:fps=24,trim=duration=8,setpts=PTS-STARTPTS,setsar=1[v0];
[1:v]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,zoompan=z='min(zoom+0.00045,1.12)':x='iw/2-(iw/zoom/2)+sin(on/48)*10':y='ih/2-(ih/zoom/2)':d=192:s=1920x1080:fps=24,trim=duration=8,setpts=PTS-STARTPTS,setsar=1[v1];
[2:v]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,zoompan=z='if(lte(zoom,1.0),1.12,max(1.001,zoom-0.00045))':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=192:s=1920x1080:fps=24,trim=duration=8,setpts=PTS-STARTPTS,setsar=1[v2];
[v0][v1]xfade=transition=fade:duration=1:offset=7[x1];
[x1][v2]xfade=transition=fade:duration=1:offset=14[x2];
[x2]eq=contrast=1.05:saturation=1.06,vignette=PI/5,drawtext=text='AI-STUDIO / TEASER 001':fontfile=02-assets/fonts/msyh.ttc:fontsize=20:fontcolor=white@0.65:x=48:y=42,drawtext=text='四套 AGENT':fontfile=02-assets/fonts/msyhbd.ttc:fontsize=78:fontcolor=white:shadowcolor=black@0.6:shadowx=2:shadowy=2:x=(w-text_w)/2:y=h*0.38:enable='between(t,1.2,6.4)',drawtext=text='一个共享工作站':fontfile=02-assets/fonts/msyh.ttc:fontsize=38:fontcolor=white@0.9:shadowcolor=black@0.6:shadowx=2:shadowy=2:x=(w-text_w)/2:y=h*0.38+100:enable='between(t,1.4,6.4)',drawtext=text='RTX 5090 · 24GB':fontfile=02-assets/fonts/msyhbd.ttc:fontsize=72:fontcolor=white:shadowcolor=black@0.6:shadowx=2:shadowy=2:x=(w-text_w)/2:y=h*0.40:enable='between(t,9.0,14.4)',drawtext=text='LOCAL-FIRST PIPELINE':fontfile=02-assets/fonts/msyh.ttc:fontsize=30:fontcolor=white@0.85:x=(w-text_w)/2:y=h*0.40+92:enable='between(t,9.2,14.4)',drawtext=text='SKILLS · MCP · CLI':fontfile=02-assets/fonts/msyhbd.ttc:fontsize=64:fontcolor=white:shadowcolor=black@0.6:shadowx=2:shadowy=2:x=(w-text_w)/2:y=h*0.32:enable='between(t,17.0,19.4)',drawtext=text='AI-STUDIO':fontfile=02-assets/fonts/msyhbd.ttc:fontsize=128:fontcolor=white:shadowcolor=black@0.65:shadowx=3:shadowy=3:x=(w-text_w)/2:y=h*0.38:enable='between(t,19.6,22.0)',subtitles=02-assets/subs.srt:force_style='FontName=Microsoft YaHei,FontSize=20,PrimaryColour=&H00FFFFFF,OutlineColour=&H80000000,BorderStyle=1,Outline=1,Shadow=0,MarginV=34',format=yuv420p[v];
[3:a]volume=0.40[a0];
[4:a]volume=0.13,tremolo=f=0.18:d=0.6[a1];
[5:a]lowpass=f=320,volume=0.09[a2];
[a0][a1][a2]amix=inputs=3:duration=longest:normalize=0,volume=15dB,afade=t=in:st=0:d=2,afade=t=out:st=19:d=3,alimiter=limit=0.9[a]
'@

$out = '04-render/ai-studio-teaser-v0.1.mp4'
New-Item -ItemType Directory -Path '04-render' -Force | Out-Null

& ffmpeg -y -hide_banner -loglevel warning `
  -loop 1 -t 8 -i '02-assets/shot-01.png' `
  -loop 1 -t 8 -i '02-assets/shot-02.png' `
  -loop 1 -t 8 -i '02-assets/shot-03.png' `
  -f lavfi -t 22 -i 'sine=frequency=55:sample_rate=48000' `
  -f lavfi -t 22 -i 'sine=frequency=110:sample_rate=48000' `
  -f lavfi -t 22 -i 'anoisesrc=color=brown:amplitude=0.05:sample_rate=48000' `
  -filter_complex $filter -map '[v]' -map '[a]' -t 22 -r 24 `
  -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p `
  -c:a aac -b:a 192k -movflags +faststart $out

if ($LASTEXITCODE -ne 0) { throw "ffmpeg failed with exit code $LASTEXITCODE" }
Write-Host "Rendered: $out"
& ffprobe -v error -show_entries format=duration,size,bit_rate -show_entries stream=codec_name,width,height,r_frame_rate,sample_rate,channels -of json $out
