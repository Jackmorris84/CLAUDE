"""Erzeugt die Logo-SVGs (Text als Pfade, keine Schriftabhängigkeit).
Aufruf: python3 tools/make_logo.py  (schreibt nach site/assets/)
Schriften: Liberation Sans/Serif (SIL OFL), nur als Umriss eingebettet.
"""
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import os
FD = "/usr/share/fonts/truetype/liberation/"
NAVY, RED, WHITE = "#17325F", "#D6001C", "#FFFFFF"

def text_path(fontfile, text, x, y, size, tracking=0.0, width=None):
    f = TTFont(FD + fontfile); gs = f.getGlyphSet(); cmap = f.getBestCmap()
    upm = f["head"].unitsPerEm; s = size / upm
    adv = [f["hmtx"][cmap[ord(c)]][0] * s for c in text]
    if width is not None:  # Laufweite so wählen, dass die Zeile exakt width breit ist
        tracking = (width - sum(adv)) / (len(text) - 1)
    d = []; cx = x
    for c, a in zip(text, adv):
        pen = SVGPathPen(gs)
        gs[cmap[ord(c)]].draw(TransformPen(pen, (s, 0, 0, -s, cx, y)))
        d.append(pen.getCommands()); cx += a + tracking
    return " ".join(d), cx - tracking - x

def mark(fill, red=RED):
    return f'''<g transform="skewX(-14)">
<rect x="0" y="0" width="28" height="120" fill="{fill}"/>
<polygon points="28,66 72,0 108,0 60,68" fill="{red}"/>
<polygon points="48,64 112,120 72,120 28,90" fill="{fill}"/>
<rect x="124" y="0" width="28" height="120" fill="{fill}"/>
<rect x="124" y="0" width="96" height="26" fill="{fill}"/>
<polygon points="124,50 232,50 224,72 124,72" fill="{fill}"/>
<rect x="244" y="0" width="104" height="26" fill="{fill}"/>
<rect x="244" y="94" width="104" height="26" fill="{fill}"/>
<polygon points="348,26 316,26 244,94 276,94" fill="{fill}"/>
</g>'''

def logo(fill, tagtext=WHITE, title="KFZ-Referat Autovermietung"):
    ref, w = text_path("LiberationSans-Bold.ttf", "REFERAT", 0, 0, 17, tracking=3)
    cx = (206 + 352) / 2 - 2
    ref_d, _ = text_path("LiberationSans-Bold.ttf", "REFERAT", cx - w / 2, 146, 17, tracking=3)
    auto_d, _ = text_path("LiberationSerif-Regular.ttf", "AUTOVERMIETUNG", 14, 214, 25, width=374)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 226" role="img" aria-label="{title}">
<title>{title}</title>
<g transform="translate(40,20)">
{mark(fill)}
<g transform="skewX(-14)"><polygon points="214,128 352,128 344,152 206,152" fill="{RED}"/>
<path d="{ref_d}" fill="{tagtext}"/></g>
</g>
<path d="{auto_d}" fill="{fill}"/>
</svg>
'''

def icon():
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" role="img" aria-label="KFZ-Referat">
<rect width="128" height="128" rx="24" fill="{NAVY}"/>
<g transform="translate(18,34) scale(0.27)">{mark(WHITE)}</g>
<polygon points="26,92 112,92 106,102 20,102" fill="{RED}"/>
</svg>
'''

if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "..", "site", "assets")
    os.makedirs(out, exist_ok=True)
    open(f"{out}/logo.svg", "w").write(logo(NAVY))
    open(f"{out}/logo-weiss.svg", "w").write(logo(WHITE))
    open(f"{out}/favicon.svg", "w").write(icon())
    print("Logos geschrieben")
