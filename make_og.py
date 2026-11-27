#!/usr/bin/env python3
"""make_og.py — og.png 1200x630 share card for Salt Eyes Studio.
Obsidian night + salt-grain speckle + serif salt-pearl wordmark, gold hairline,
eye/marquise outline ghosted right, turquoise dots. Hard fit assertions."""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public", "og.png")

W, H = 1200, 630
NIGHT = (21, 23, 28)     # #15171c
NIGHT2 = (31, 35, 43)    # #1f232b
SALT = (244, 242, 236)   # #f4f2ec
DIM = (185, 188, 196)    # #b9bcc4
GOLD = (192, 155, 79)    # #c09b4f
TURQ = (47, 162, 140)    # #2fa28c

def SERIF(size):
    cands = [
        "/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf",
        "/System/Library/Fonts/Supplemental/Georgia Bold.ttf",
        "/System/Library/Fonts/Times.ttc",
        "/Library/Fonts/Georgia Bold.ttf",
    ]
    for c in cands:
        if os.path.exists(c):
            try:
                return ImageFont.truetype(c, size)
            except OSError:
                pass
    return ImageFont.load_default()

def SANS(size, bold=False):
    cands = ([
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
        "/System/Library/Fonts/Supplemental/Arial.ttf",
    ] if bold else [
        "/System/Library/Fonts/Helvetica.ttc",
        "/System/Library/Fonts/Supplemental/Arial.ttf",
    ])
    for c in cands:
        if os.path.exists(c):
            try:
                return ImageFont.truetype(c, size)
            except OSError:
                pass
    return ImageFont.load_default()

img = Image.new("RGB", (W, H), NIGHT)
d = ImageDraw.Draw(img)

# vertical gradient: night -> night-2
for y in range(H):
    t = y / H
    r = int(NIGHT[0] + (NIGHT2[0] - NIGHT[0]) * t)
    g = int(NIGHT[1] + (NIGHT2[1] - NIGHT[1]) * t)
    b = int(NIGHT[2] + (NIGHT2[2] - NIGHT[2]) * t)
    d.line([(0, y), (W, y)], fill=(r, g, b))

# salt-grain speckle: deterministic dots, faint blend toward salt (some turquoise)
import random
rnd = random.Random(5)
for _ in range(620):
    x = rnd.randint(0, W - 1); y = rnd.randint(0, H - 1)
    blend = rnd.randint(24, 55)  # blend strength toward accent
    tgt = SALT if rnd.random() < 0.82 else TURQ
    base = img.getpixel((x, y))
    col = tuple(int(base[i] + (tgt[i] - base[i]) * blend / 255) for i in range(3))
    d.point((x, y), fill=col)

# ghosted eye/marquise outline, right side — closed polyline via line segments
def eye(cx, cy, w_, h_, color, width):
    pts = [(cx - w_ // 2, cy), (cx - w_ // 6, cy - h_ // 2), (cx + w_ // 2 - 30, cy - h_ // 2 + 18),
           (cx + w_ // 2, cy), (cx + w_ // 2 - 30, cy + h_ // 2 - 18), (cx - w_ // 6, cy + h_ // 2),
           (cx - w_ // 2, cy)]
    d.line(pts, fill=color, width=width, joint="curve")
eye(980, 175, 360, 150, (70, 74, 84), 3)
d.ellipse([980 - 52, 175 - 52, 980 + 52, 175 + 52], outline=(122, 103, 62), width=3)
d.ellipse([1105, 128, 1117, 140], fill=TURQ)

# gold hairline under wordmark zone
d.line([(90, 392), (1110, 392)], fill=GOLD, width=3)
d.ellipse([400, 386, 408, 394], fill=TURQ)
d.ellipse([980, 386, 988, 394], fill=SALT)

def fit_text(xy, txt, font, fill, anchor="la"):
    bb = d.textbbox((0, 0), txt, font=font)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    x, y = xy
    assert x + tw <= W - 40, f"text right overflow: {txt[:30]!r} w={tw} ends {x + tw}"
    assert y + th <= H - 30, f"text bottom overflow: {txt[:30]!r} h={th} ends {y + th}"
    d.text((x, y), txt, font=font, fill=fill, anchor=anchor)
    return tw

# eyebrow
fit_text((90, 96), "FINE JEWELRY STUDIO  ·  SANTA FE, NEW MEXICO", SANS(24, bold=True), GOLD)
# wordmark
fit_text((90, 150), "Salt Eyes Studio", SERIF(112), SALT)
# sub line
fit_text((90, 296), "Fine jewelry · Workshops · A gathering space for makers", SERIF(42), DIM)
# hairline at 392 already drawn
# meta lines
fit_text((90, 428), "1701 Lena Street · Lena Street arts district", SANS(30, bold=True), SALT)
fit_text((90, 476), "Opened November 14, 2026 · announced with Salt Grass, Ritual Eyes and Sky Eyes Fine Jewelry", SANS(24), DIM)
fit_text((90, 540), "Studio news & dates:  @saltgrassjewelry", SANS(26, bold=True), TURQ)

os.makedirs(os.path.dirname(OUT), exist_ok=True)
img.save(OUT, "PNG", optimize=True)
sz = os.path.getsize(OUT)
assert sz < 500 * 1024, f"og.png too heavy: {sz}"
print("wrote", OUT, img.size, f"{sz} bytes")
