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
