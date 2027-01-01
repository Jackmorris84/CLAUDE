---
titel: "Render-Skript Couple-Edit"
typ: anleitung
thema: [video, edit, ffmpeg]
quelle: "Gemeinsam erarbeitet mit Claude im Chat, 2027-01-01"
erstellt: 2027-01-01
status: roh
entscheidung: offen
tags: []
---
## Kernaussage
Dieses Skript macht aus Fotos und einem Song ein 9:16-Video mit weichen Überblendungen auf dem Takt.

## Details
- Aufruf: `python3 render.py <Fotoordner> <Ausgabe.mp4> <Song.mp3>` (braucht Pillow und ffmpeg)
- Reihenfolge und Beschnitt stehen in `SHOTS`; `BEAT` und `DROP` gelten nur für diesen Song

```python
import sys, glob, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance
SRC, OUT, SONG = sys.argv[1], sys.argv[2], sys.argv[3]
W, H, FPS = 1080, 1920, 30
FADE = 0.8                     # Dauer der Überblendung
BW, BH = 1350, 2400            # Arbeitsfläche mit Zoom-Reserve
# (ID, Modus, Fokus-x, Fokus-y, Beschnitt als Anteile l,o,r,u, Drehung)
SHOTS = [
 ("fc68a756","fit",.5,.5,None,0),
 ("923a9a7f","fit",.5,.5,None,0),
 ("59e003ac","fit",.5,.5,None,-90),
 ("1df88ba5","cover",.5,.5,(0,.122,1,.852),0),
 ("3c6bf7dd","cover",.5,.5,(0,.088,1,.825),0),
 ("18745815","cover",.45,.5,None,0),
 ("e7045bb4","cover",.45,.5,None,0),
 ("cf9fbd10","cover",.5,.4,(0,0,1,.972),0),
 ("55abb6b9","fit",.5,.5,None,0),
 ("88238f78","fit",.5,.5,(0,.43,1,.81),0),
 ("cbd3e423","fit",.5,.5,None,0),
 ("0227bcc8","cover",.5,.5,None,0),
 ("41ae0f3b","cover",.5,.4,None,0),
 ("ac25f74e","cover",.55,.6,None,0),
]
def cover(im, w, h, fx=.5, fy=.5):
    s = max(w/im.width, h/im.height)
    im = im.resize((round(im.width*s), round(im.height*s)), Image.LANCZOS)
    x, y = round((im.width-w)*fx), round((im.height-h)*fy)
    return im.crop((x, y, x+w, y+h))
def prepare(key, mode, fx, fy, crop, rot):
    path = glob.glob(f"{SRC}/{key}*")[0]
    im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    if crop:
        im = im.crop(tuple(round(v*(im.width if i%2==0 else im.height)) for i,v in enumerate(crop)))
    if rot: im = im.rotate(rot, expand=True)
    if mode == "cover": return cover(im, BW, BH, fx, fy)
    bg = cover(im, BW, BH).filter(ImageFilter.GaussianBlur(45))
    bg = ImageEnhance.Brightness(bg).enhance(.55)
    s = min(BW*.88/im.width, BH*.8/im.height)   # Rand, damit der Zoom nichts abschneidet
    fg = im.resize((round(im.width*s), round(im.height*s)), Image.LANCZOS)
    bg.paste(fg, ((BW-fg.width)//2, (BH-fg.height)//2))
    return bg
canv = [prepare(*s) for s in SHOTS]
n = len(canv)
BEAT = 60/79.0; STEP = 4*BEAT; DROP = 14.385   # Refrain-Einsatz, dort kommt Bild 6
start = [0.0] + [DROP - FADE/2 + (i-5)*STEP for i in range(1,n)]
total = start[-1] + STEP + FADE + 1.0
def frame(i, t):
    local = t - start[i]
    dur = (start[i+1]-start[i] if i < n-1 else total-start[i]-FADE) + FADE
    p = min(max(local/dur, 0), 1)
    z = 1 + .08*(p if i%2==0 else 1-p)            # abwechselnd rein und raus
    cw, ch = BW/z, BH/z
    return canv[i].transform((W,H), Image.AFFINE,
        (cw/W, 0, (BW-cw)/2, 0, ch/H, (BH-ch)/2), Image.BICUBIC)
FONT = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
def title(y):
    layer = Image.new("RGBA", (W,H)); f = ImageFont.truetype(FONT, 110)
    sh = Image.new("RGBA", (W,H))
    ImageDraw.Draw(sh).text((W/2,y), "Jannik & Sena", font=f, fill=(0,0,0,220), anchor="mm")
    layer.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    ImageDraw.Draw(layer).text((W/2,y), "Jannik & Sena", font=f, fill=(255,248,236,255), anchor="mm")
    g = ImageFont.truetype(FONT, 66)
    ImageDraw.Draw(layer).text((W/2,y+105), "Unser 2026", font=g, fill=(255,248,236,255), anchor="mm",
        stroke_width=2, stroke_fill=(0,0,0,150))
    return layer
T1, T2 = title(330), title(360)
def with_title(img, layer, a):
    if a <= 0: return img
    l = layer.copy(); l.putalpha(l.getchannel("A").point(lambda v: int(v*min(a,1))))
    base = img.convert("RGBA"); base.alpha_composite(l); return base.convert("RGB")
ff = subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24",
    "-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",SONG,
    "-map","0:v","-map","1:a","-c:a","aac","-b:a","256k","-t",str(total),
    "-af",f"afade=t=out:st={total-2}:d=2","-c:v","libx264","-preset","medium","-crf","20",
    "-pix_fmt","yuv420p","-movflags","+faststart",OUT], stdin=subprocess.PIPE)
for k in range(round(total*FPS)):
    t = k/FPS
    i = max(j for j in range(n) if start[j] <= t)
    img = frame(i, t)
    if i > 0 and t - start[i] < FADE:
        a = (t - start[i])/FADE; a = a*a*(3-2*a)
        img = Image.blend(frame(i-1, t), img, a)
    img = with_title(img, T1, min((t-.4)/.8, (3.0-t)/.6))
    img = with_title(img, T2, (t-(total-3.2))/1.0)
    img = ImageEnhance.Brightness(img).enhance(min(1, t/.6, (total-t)/1.0))
    ff.stdin.write(img.tobytes())
ff.stdin.close(); sys.exit(ff.wait())
```

## Wann brauche ich das?
- Für eine neue Version des Edits

## Verknüpft mit
- [[Schnittplan Couple-Edit]]
