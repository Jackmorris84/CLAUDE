"""Schneidet die drei Fahrzeugbilder aus dem Screenshot der Bestandsseite 'Unser Wagenangebot'
aus, entfernt den weißen Hintergrund (Flood-Fill von den Ecken) und spiegelt sie, damit die
Fahrerkabine nach links zeigt (Fahrtrichtung rechts -> links). Ausgabe: site/assets/img/van-*.png
"""
from PIL import Image, ImageDraw, ImageChops
import os
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "..", "00_Inbox", "KFZ-Referat-Screenshots", "84d323ba-image.png")
OUT = os.path.join(HERE, "..", "site", "assets", "img")
BOXES = {"klein": (55, 830, 580, 1070), "gross": (60, 1365, 630, 1620), "maxi": (60, 1875, 645, 2135)}
im = Image.open(SRC).convert("RGB")
for k, box in BOXES.items():
    c = im.crop(box)
    w, h = c.size
    key = (1, 254, 1)
    f = c.copy()
    for pt in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1), (w // 2, 0), (w // 2, h - 1)]:
        if sum(f.getpixel(pt)) > 690:
            ImageDraw.floodfill(f, pt, key, thresh=38)
    rgba = c.convert("RGBA")
    px, fx = rgba.load(), f.load()
    for y in range(h):
        for x in range(w):
            if fx[x, y] == key:
                px[x, y] = (255, 255, 255, 0)
    bbox = rgba.getchannel("A").getbbox()
    rgba = rgba.crop(bbox).transpose(Image.FLIP_LEFT_RIGHT)
    rgba.save(os.path.join(OUT, f"van-{k}.png"), optimize=True)
    print(k, rgba.size)


# ---- Schritt 2: Räder abtrennen, damit sie sich drehen können ----
# Gemessene Radkreise (cx, cy, r) im gespiegelten Bild und Unterkante der Karosserie (sill).
GEO = {"klein": {"w": [(101, 163, 36), (394, 163, 36)], "sill": 170},
       "gross": {"w": [(96, 202, 36), (439, 202, 36)], "sill": 210},
       "maxi": {"w": [(85, 198, 34), (398, 198, 34)], "sill": 205}}
import json, math
SS = 4  # Supersampling für weiche Kreiskanten


def circle_mask(size, cx, cy, r):
    m = Image.new("L", (size[0] * SS, size[1] * SS), 0)
    ImageDraw.Draw(m).ellipse(((cx - r) * SS, (cy - r) * SS, (cx + r) * SS, (cy + r) * SS), fill=255)
    return m.resize(size, Image.LANCZOS)


geo_out = {}
for k, g in GEO.items():
    van = Image.open(os.path.join(OUT, f"van-{k}.png")).convert("RGBA")
    W, H = van.size
    a = van.getchannel("A")
    ap = a.load()
    holes = Image.new("L", van.size, 0)
    for (cx, cy, r) in g["w"]:
        holes = ImageChops.lighter(holes, circle_mask(van.size, cx, cy, r - 0.5))
    hp = holes.load()
    px = van.load()
    for y in range(H):
        for x in range(W):
            inside = hp[x, y] > 0
            if y > g["sill"] and not inside:
                ap[x, y] = 0                      # Weiß zwischen den Reifen + roter Streifen unten
            elif inside:
                ap[x, y] = int(ap[x, y] * (255 - hp[x, y]) / 255)  # Loch für das drehende Rad
            else:
                r_, g_, b_, _ = px[x, y]
                if y > g["sill"] - 6 and min(r_, g_, b_) > 205:
                    ap[x, y] = 0                  # weiße Reste an der Unterkante
    # Helle Randpixel (weiße/rosa Säume) wegfressen, bis keine mehr an Transparenz grenzen
    for _ in range(4):
        kill = []
        for y in range(1, H - 1):
            for x in range(1, W - 1):
                if ap[x, y] == 0:
                    continue
                r_, g_, b_, _ = px[x, y]
                light = min(r_, g_, b_) > 175 or (r_ > 200 and g_ > 150 and b_ > 150)
                if light and (ap[x-1, y] == 0 or ap[x+1, y] == 0 or ap[x, y-1] == 0 or ap[x, y+1] == 0):
                    kill.append((x, y))
        for x, y in kill:
            ap[x, y] = 0
    # Einzelne lose Pixel (Sprenkel) entfernen
    for y in range(1, H - 1):
        for x in range(1, W - 1):
            if ap[x, y] and sum(1 for dx, dy in ((1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)) if ap[x+dx, y+dy]) <= 2:
                ap[x, y] = 0
    # Nur das große zusammenhängende Fahrzeug behalten (lose Sprenkel am Rand entfernen)
    seen = [[False] * W for _ in range(H)]
    comps = []
    for y0 in range(H):
        for x0 in range(W):
            if ap[x0, y0] and not seen[y0][x0]:
                stack, pts = [(x0, y0)], []
                seen[y0][x0] = True
                while stack:
                    x, y = stack.pop(); pts.append((x, y))
                    for nx, ny in ((x+1, y), (x-1, y), (x, y+1), (x, y-1)):
                        if 0 <= nx < W and 0 <= ny < H and not seen[ny][nx] and ap[nx, ny]:
                            seen[ny][nx] = True; stack.append((nx, ny))
                comps.append(pts)
    comps.sort(key=len, reverse=True)
    for pts in comps[1:]:
        for x, y in pts:
            ap[x, y] = 0
    body = van.copy(); body.putalpha(a)
    body.save(os.path.join(OUT, f"vanbody-{k}.png"), optimize=True)
    # Rad: saubere obere Hälfte (unter dem Radkasten) nehmen und nach unten spiegeln -> kein Boden, kein Schatten
    cx, cy, r = g["w"][0]
    src = Image.open(os.path.join(OUT, f"van-{k}.png")).convert("RGBA")
    top = src.crop((cx - r, cy - r, cx + r, cy))
    wheel = Image.new("RGBA", (2 * r, 2 * r))
    wheel.paste(top, (0, 0))
    wheel.paste(top.transpose(Image.FLIP_TOP_BOTTOM), (0, r))
    wheel.putalpha(circle_mask(wheel.size, r, r, r - 0.5))
    wheel.save(os.path.join(OUT, f"wheel-{k}.png"), optimize=True)
    geo_out[k] = {"W": W, "H": H, "wheels": [
        {"left": round((x - r) / W * 100, 3), "top": round((y - r) / H * 100, 3), "size": round(2 * r / W * 100, 3)} for (x, y, r) in g["w"]]}
json.dump(geo_out, open(os.path.join(OUT, "van-geo.json"), "w"), indent=1)
print("Karosserie + Räder geschrieben")
