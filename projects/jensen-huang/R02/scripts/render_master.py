from pathlib import Path
import argparse, json, math, subprocess, sys, time
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(r'D:\AI-Studio\projects\jensen-huang\R02')
TIMELINE = ROOT / 'timeline' / 'r02-timeline.json'
FONTS = {
    'sans': r'C:\Windows\Fonts\arial.ttf',
    'sans_bold': r'C:\Windows\Fonts\arialbd.ttf',
    'serif': r'C:\Windows\Fonts\BOD_R.TTF',
    'serif_bold': r'C:\Windows\Fonts\BOD_B.TTF',
    'mono': r'C:\Windows\Fonts\consola.ttf',
    'cjk': r'C:\Windows\Fonts\msyh.ttc',
}
_font_cache = {}
def font(kind, size):
    key = (kind, size)
    if key not in _font_cache:
        _font_cache[key] = ImageFont.truetype(FONTS[kind], size)
    return _font_cache[key]

def has_cjk(text):
    return any('\u4e00' <= c <= '\u9fff' for c in text)

def wrap(draw, text, fnt, width):
    if not text:
        return []
    lines, current = [], ''
    for word in text.split(' '):
        candidate = word if not current else current + ' ' + word
        if draw.textlength(candidate, font=fnt) <= width or not current:
            current = candidate
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines

def tracked_width(draw, text, fnt, tracking):
    return sum(draw.textlength(c, font=fnt) for c in text) + tracking * max(0, len(text)-1)

def tracked_text(draw, xy, text, fnt, fill, tracking=0, anchor='left'):
    x, y = xy
    width = tracked_width(draw, text, fnt, tracking)
    if anchor == 'center':
        x -= width / 2
    elif anchor == 'right':
        x -= width
    for c in text:
        draw.text((x, y), c, font=fnt, fill=fill, stroke_width=1, stroke_fill=(0,0,0,180))
        x += draw.textlength(c, font=fnt) + tracking

def make_overlay(shot, w, h):
    style = shot.get('style', 'none')
    layer = Image.new('RGBA', (w, h), (0,0,0,0))
    if style == 'none':
        return layer
    d = ImageDraw.Draw(layer)
    text, sub, small = shot.get('text',''), shot.get('sub',''), shot.get('small','')
    zh, small_zh = shot.get('zh',''), shot.get('small_zh','')
    white = (239,236,229,255)
    muted = (188,191,193,255)
    accent = (177,156,119,255)
    if style in ('top_left','bottom_left'):
        if style == 'top_left':
            for yy in range(280):
                alpha = int(165 * (1 - yy/280))
                d.line((0,yy,w,yy), fill=(0,0,0,alpha))
            x, y, anchor = 78, 58, 'left'
        else:
            for yy in range(h-260,h):
                alpha = int(185 * (yy-(h-260))/260)
                d.line((0,yy,w,yy), fill=(0,0,0,alpha))
            x, y, anchor = 78, h-196, 'left'
        if text:
            f = font('sans_bold', 36 if len(text)<48 else 30)
            for line in wrap(d, text, f, w-156):
                d.text((x,y), line, font=f, fill=white, stroke_width=1, stroke_fill=(0,0,0,200))
                y += f.size + 7
        if sub:
            f = font('cjk' if has_cjk(sub) else 'sans', 23)
            for line in wrap(d, sub, f, w-156):
                d.text((x,y), line, font=f, fill=white, stroke_width=1, stroke_fill=(0,0,0,200))
                y += f.size + 6
        if small:
            f = font('mono', 15)
            y += 5
            for line in wrap(d, small, f, w-156):
                d.text((x,y), line, font=f, fill=muted)
                y += f.size + 4
        if small_zh:
            f = font('cjk', 18)
            d.text((x,y), small_zh, font=f, fill=muted)
    elif style == 'quote':
        d.rectangle((0,0,w,h), fill=(0,0,0,45))
        x, y = 116, 132
        size = 48 if len(text) < 55 else 40
        f = font('serif_bold', size)
        lines = wrap(d, text, f, w-232)
        for line in lines:
            d.text((x,y), line, font=f, fill=white, stroke_width=1, stroke_fill=(0,0,0,220))
            y += size + 14
        if zh:
            y += 18
            fz = font('cjk', 30)
            for line in wrap(d, zh, fz, w-232):
                d.text((x,y), line, font=fz, fill=white)
                y += 42
        if small:
            fs = font('mono', 15)
            d.line((x,h-102,x+72,h-102), fill=accent, width=2)
            d.text((x,h-76), small, font=fs, fill=muted)
    elif style == 'center':
        x = w/2
        lines = wrap(d, text, font('serif_bold', 56 if len(text)<44 else 42), w-220)
        total = len(lines)*68 + (44 if sub else 0) + (34 if small else 0)
        y = (h-total)/2
        for line in lines:
            f = font('serif_bold', 56 if len(text)<44 else 42)
            d.text((x,y), line, font=f, fill=white, anchor='ma')
            y += 68
        if sub:
            f = font('cjk' if has_cjk(sub) else 'sans', 25)
            for line in wrap(d, sub, f, w-260):
                d.text((x,y), line, font=f, fill=white, anchor='ma')
                y += 38
        if small:
            f = font('mono', 15)
            d.text((x,y+10), small, font=f, fill=muted, anchor='ma')
    elif style == 'final_title':
        f = font('serif', 112)
        tracked_text(d, (w/2,h/2-105), text, f, white, tracking=7, anchor='center')
        d.line((w/2-64,h/2+25,w/2+64,h/2+25), fill=accent, width=2)
        f2 = font('cjk', 39)
        d.text((w/2,h/2+58), sub, font=f2, fill=white, anchor='ma')
    elif style == 'final_disclosure':
        f = font('cjk', 33)
        d.text((w/2,h/2-92), text, font=f, fill=white, anchor='ma')
        f2 = font('sans', 22)
        d.text((w/2,h/2-31), sub, font=f2, fill=white, anchor='ma')
        f3 = font('mono', 15)
        d.text((w/2,h/2+38), small, font=f3, fill=muted, anchor='ma')
    return layer

def cover(frame, w, h, focus_x=0.5, focus_y=0.5):
    ih, iw = frame.shape[:2]
    scale = max(w/iw, h/ih)
    nw, nh = int(math.ceil(iw*scale)), int(math.ceil(ih*scale))
    resized = cv2.resize(frame, (nw,nh), interpolation=cv2.INTER_LANCZOS4)
    max_x, max_y = max(0,nw-w), max(0,nh-h)
    x = int(round(max_x*focus_x)); y = int(round(max_y*focus_y))
    return resized[y:y+h, x:x+w].copy()

def camera(frame, w, h, zoom, focus_x, focus_y):
    if abs(zoom-1.0) < 1e-5:
        return frame
    ch, cw = max(2,int(h/zoom)), max(2,int(w/zoom))
    cx = min(max(w*focus_x, cw/2), w-cw/2)
    cy = min(max(h*focus_y, ch/2), h-ch/2)
    crop = cv2.getRectSubPix(frame, (cw,ch), (cx,cy))
    return cv2.resize(crop, (w,h), interpolation=cv2.INTER_LANCZOS4)

class ShotRenderer:
    def __init__(self, shot, meta):
        self.shot = shot
        self.meta = meta
        self.w, self.h = meta['width'], meta['active_height']
        self.kind = shot['type']
        self.overlay = make_overlay(shot, self.w, self.h)
        self.cap = None
        self.base = None
        self.last = None
        if self.kind in ('image','document'):
            img = cv2.imread(shot['asset'], cv2.IMREAD_UNCHANGED)
            if img is None:
                raise RuntimeError(f"Cannot decode {shot['asset']}")
            if img.ndim == 2:
                img = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
            if len(img.shape) == 3 and img.shape[2] == 4:
                alpha = img[:,:,3:4].astype(np.float32)/255.0
                img = np.clip(img[:,:,:3].astype(np.float32)*alpha + 255.0*(1.0-alpha),0,255).astype(np.uint8)
            if self.kind == 'image':
                self.base = cover(img, self.w, self.h, shot.get('focus_x',.5), shot.get('focus_y',.5))
            else:
                bg = cover(img.copy(), self.w, self.h)
                bg = cv2.GaussianBlur(bg, (0,0), 22)
                bg = (bg.astype(np.float32)*0.30).astype(np.uint8)
                scale = min((self.w*0.72)/img.shape[1], (self.h*0.91)/img.shape[0])
                pw, ph = int(img.shape[1]*scale), int(img.shape[0]*scale)
                page = cv2.resize(img, (pw,ph), interpolation=cv2.INTER_LANCZOS4)
                x, y = (self.w-pw)//2, (self.h-ph)//2
                shadow = np.zeros_like(bg)
                sx, sy = x+16, y+18
                shadow[sy:sy+ph,sx:sx+pw] = page
                shadow = cv2.GaussianBlur(shadow, (0,0), 15)
                bg = cv2.addWeighted(bg, 1.0, shadow, 0.32, 0)
                bg[y:y+ph,x:x+pw] = page
                self.base = bg
            dim = shot.get('dim',1.0)
            self.base = np.clip(self.base.astype(np.float32)*dim,0,255).astype(np.uint8)
        elif self.kind == 'video':
            self.cap = cv2.VideoCapture(shot['asset'])
            if not self.cap.isOpened():
                raise RuntimeError(f"Cannot open {shot['asset']}")
            self.cap.set(cv2.CAP_PROP_POS_MSEC, shot.get('video_offset',0.0)*1000)
        elif self.kind == 'black':
            self.base = np.full((self.h,self.w,3), (14,13,12), dtype=np.uint8)
        # Restrained filmic vignette, not a color-effect preset.
        yy, xx = np.mgrid[0:self.h,0:self.w]
        dx = (xx-self.w/2)/(self.w/2); dy = (yy-self.h/2)/(self.h/2)
        radius = np.sqrt(dx*dx + dy*dy)
        self.vignette = np.clip(1.0 - 0.055*np.maximum(radius-0.35,0),0.93,1.0).astype(np.float32)

    def raw(self, rel, mid=False):
        shot = self.shot
        if self.kind == 'video':
            offset = shot.get('video_offset',0.0) + rel
            if mid:
                self.cap.set(cv2.CAP_PROP_POS_MSEC, offset*1000)
            ok, frame = self.cap.read()
            if not ok:
                if self.last is None:
                    raise RuntimeError(f"Cannot read {shot['asset']} at {offset}")
                frame = self.last.copy()
            self.last = frame.copy()
            return cover(frame, self.w, self.h, shot.get('focus_x',.5), shot.get('focus_y',.52))
        dur = shot['end']-shot['start']
        p = min(1,max(0,rel/dur))
        z0, z1 = shot.get('zoom_start',1.0), shot.get('zoom_end',shot.get('zoom_start',1.0))
        zoom = z0 + (z1-z0)*(p*p*(3-2*p))
        return camera(self.base, self.w, self.h, zoom, shot.get('focus_x',.5), shot.get('focus_y',.5))

    def render(self, rel, mid=False):
        frame = self.raw(rel, mid).astype(np.float32)/255.0
        luma = frame[:,:,0]*0.114 + frame[:,:,1]*0.587 + frame[:,:,2]*0.299
        frame = luma[:,:,None] + (frame-luma[:,:,None])*0.90
        frame = (frame-0.5)*1.045+0.5
        frame[:,:,2] *= 1.008
        frame[:,:,0] *= 0.990
        frame *= self.vignette[:,:,None]
        frame = np.clip(frame*255.0,0,255).astype(np.uint8)
        style = self.shot.get('style','none')
        if style != 'none':
            alpha = 1.0
            if style in ('final_title','final_disclosure'):
                dur = self.shot['end']-self.shot['start']
                alpha = min(1.0, rel/0.45, (dur-rel)/0.35)
                alpha = max(0.0,alpha)
            ov = self.overlay
            if alpha < 1.0:
                ov = ov.copy()
                ov.putalpha(ov.getchannel('A').point(lambda a:int(a*alpha)))
            pil = Image.fromarray(cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)).convert('RGBA')
            pil.alpha_composite(ov)
            frame = cv2.cvtColor(np.array(pil.convert('RGB')),cv2.COLOR_RGB2BGR)
        return frame

    def close(self):
        if self.cap is not None:
            self.cap.release()

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--timeline', default=str(TIMELINE))
    p.add_argument('--storyboard', action='store_true')
    p.add_argument('--render', action='store_true')
    p.add_argument('--out', default=str(ROOT / 'deliverables' / 'JENSEN-HUANG-R02-CLEAN-V1.mp4'))
    p.add_argument('--shot-id', help='Render or storyboard only this shot ID')
    a = p.parse_args()
    data = json.loads(Path(a.timeline).read_text(encoding='utf-8'))
    selected_shots = data['shots']
    if a.shot_id:
        selected_shots = [s for s in data['shots'] if s['id'] == a.shot_id]
        if len(selected_shots) != 1:
            raise ValueError(f'Unknown shot ID: {a.shot_id}')
    meta = data['meta']
    w,h,fps = meta['width'],meta['active_height'],meta['fps']
    if a.storyboard:
        outdir = ROOT / 'qc' / 'storyboard'
        outdir.mkdir(parents=True,exist_ok=True)
        for shot in selected_shots:
            r = ShotRenderer(shot,meta)
            rel = (shot['end']-shot['start'])/2
            frame = r.render(rel,mid=True)
            path = outdir / f"{shot['id']}.jpg"
            ok = cv2.imwrite(str(path),frame,[cv2.IMWRITE_JPEG_QUALITY,93])
            if not ok:
                raise RuntimeError(f'Failed to write {path}')
            r.close()
            print(path.name,flush=True)
        return
    if a.render:
        out = Path(a.out); out.parent.mkdir(parents=True,exist_ok=True)
        cmd = ['ffmpeg','-hide_banner','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24',
               '-s',f'{w}x{h}','-r',str(fps),'-i','-','-vf',f'pad={meta["width"]}:{meta["height"]}:0:{(meta["height"]-h)//2}:black',
               '-an','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart','-y',str(out)]
        proc = subprocess.Popen(cmd,stdin=subprocess.PIPE)
        started = time.time()
        try:
            for shot in selected_shots:
                r = ShotRenderer(shot,meta)
                start_frame = int(round(shot['start']*fps))
                end_frame = int(round(shot['end']*fps))
                frames = end_frame-start_frame
                for i in range(frames):
                    rel = max(0.0,(start_frame+i)/fps-shot['start'])
                    frame = r.render(rel)
                    proc.stdin.write(frame.tobytes())
                r.close()
                print(f"{shot['id']} {frames} frames elapsed={time.time()-started:.1f}s",flush=True)
            proc.stdin.close()
            code = proc.wait()
            if code:
                raise RuntimeError(f'ffmpeg exited {code}')
        except Exception:
            try: proc.stdin.close()
            except Exception: pass
            proc.kill()
            raise
        print(out,flush=True)

if __name__ == '__main__':
    main()
