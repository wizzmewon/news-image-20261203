#!/usr/bin/env python3
"""Render the 3 December 2026 world-news front page, 1024x1024 PNG.
Drawn only with Pillow primitives + DejaVu fonts. No photos, no logos, no network.
Run: python3 render.py  -> writes assets/entry.png next to the repo dir.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "assets", "entry.png")

FD = "/usr/share/fonts/truetype/dejavu"
def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)

SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)

PAPER = (247, 243, 232)
INK = (18, 22, 32)
NAVY = (16, 32, 64)
RED = (178, 34, 34)
GOLD = (201, 162, 39)
WHITE = (255, 255, 255)
GREY = (90, 96, 110)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def text_cx(cx, y, s, fnt, fill, anchor="mm"):
    d.text((cx, y), s, font=fnt, fill=fill, anchor=anchor)

# ---------- masthead ----------
d.rectangle([0, 0, W, 168], fill=NAVY)
d.rectangle([0, 168, W, 174], fill=GOLD)
text_cx(W // 2, 52, "THE WORLD IN ONE DAY", SERIF_B(62), WHITE)
text_cx(W // 2, 112, "THURSDAY,  3  DECEMBER  2026", SANS_B(34), GOLD)
text_cx(W // 2, 148, "Six stories that defined the day  \u2022  in one picture", SANS(20), (200, 208, 224))

# ---------- panels ----------
# (kicker, accent, headline, summary, icon kind)
PANELS = [
    ("KYIV  \u2022  WAR", RED, "Russian strike hits Kyiv mall",
     "At least four killed as a missile hits a shopping centre in Obolon.",
     "burst"),
    ("WALL STREET  \u2022  OBITUARY", (42, 92, 54), "Buffett dies at 96",
     "The \u201cOracle of Omaha\u201d died on Tuesday; tributes pour in for the Berkshire legend.",
     "coin"),
    ("MARKETS  \u2022  CRYPTO", (214, 110, 0), "Bitcoin crashes to a 2-year low",
     "Falls about 12% to near $52,000 after a US warning on AI and encryption.",
     "bitcoin"),
    ("TECH  \u2022  WASHINGTON", (30, 90, 160), "Nvidia chief grilled in Senate",
     "Jensen Huang faces senators over AI chips reaching China.",
     "chip"),
    ("ASIA  \u2022  DIPLOMACY", (150, 40, 40), "Kim ends state visit to China",
     "North Korea\u2019s Kim wraps up his Beijing trip after tea with Xi Jinping.",
     "flags"),
    ("WASHINGTON  \u2022  POLITICS", (90, 60, 140), "Epstein files bill heads to Trump",
     "US Senate passes it unanimously; survivors could sue for withheld records.",
     "dome"),
]

GX, GY, GW, GH, GAP = 24, 190, 476, 236, 16
for i, (kick, accent, head, summ, icon) in enumerate(PANELS):
    x = GX + (i % 2) * (GW + GAP)
    y = GY + (i // 2) * (GH + GAP)
    d.rectangle([x, y, x + GW, y + GH], fill=WHITE, outline=(200, 196, 182), width=2)
    d.rectangle([x, y, x + GW, y + 8], fill=accent)
    # number badge
    d.ellipse([x + 16, y + 22, x + 58, y + 64], fill=accent)
    text_cx(x + 37, y + 44, str(i + 1), SANS_B(24), WHITE)
    d.text((x + 70, y + 26), kick, font=SANS_B(19), fill=accent)
    # headline (max 2 lines)
    lines = wrap(head, SANS_B(31), GW - 150)
    hy = y + 74
    for ln in lines[:2]:
        d.text((x + 16, hy), ln, font=SANS_B(31), fill=INK)
        hy += 36
    # summary (max 3 lines)
    slines = wrap(summ, SANS(20), GW - 32)
    sy = y + GH - 18 - 24 * min(len(slines), 3)
    for ln in slines[:3]:
        d.text((x + 16, sy), ln, font=SANS(20), fill=(52, 58, 72))
        sy += 24
    # icon, right side, vertically centred in the headline zone
    cx, cy, r = x + GW - 62, y + 108, 48
    if icon == "burst":
        pts = []
        import math
        for k in range(16):
            ang = math.pi * k / 8
            rad = r if k % 2 == 0 else r * 0.55
            pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
        d.polygon(pts, fill=(255, 176, 32), outline=RED, width=3)
        d.rectangle([cx - 26, cy + 18, cx + 26, cy + 44], fill=(70, 74, 88))
        d.rectangle([cx - 18, cy + 26, cx - 8, cy + 36], fill=(255, 220, 120))
        d.rectangle([cx + 4, cy + 26, cx + 14, cy + 36], fill=(255, 220, 120))
    elif icon == "coin":
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(201, 162, 39), outline=(120, 90, 10), width=4)
        d.ellipse([cx - r + 10, cy - r + 10, cx + r - 10, cy + r - 10], outline=(120, 90, 10), width=2)
        text_cx(cx, cy + 2, "$", SANS_B(52), (90, 66, 8))
    elif icon == "bitcoin":
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(247, 147, 26))
        text_cx(cx, cy + 2, "B", SANS_B(56), WHITE)
    elif icon == "chip":
        d.rectangle([cx - 34, cy - 34, cx + 34, cy + 34], fill=(30, 90, 160), outline=NAVY, width=3)
        for k in range(-1, 2):
            d.rectangle([cx + k * 22 - 4, cy - 48, cx + k * 22 + 4, cy - 34], fill=(120, 130, 150))
            d.rectangle([cx + k * 22 - 4, cy + 34, cx + k * 22 + 4, cy + 48], fill=(120, 130, 150))
            d.rectangle([cx - 48, cy + k * 22 - 4, cx - 34, cy + k * 22 + 4], fill=(120, 130, 150))
            d.rectangle([cx + 34, cy + k * 22 - 4, cx + 48, cy + k * 22 + 4], fill=(120, 130, 150))
        d.rectangle([cx - 16, cy - 16, cx + 16, cy + 16], fill=WHITE)
        text_cx(cx, cy + 1, "AI", SANS_B(20), NAVY)
    elif icon == "flags":
        d.rectangle([cx - 52, cy - 40, cx - 52 + 4, cy + 48], fill=(90, 90, 90))
        d.rectangle([cx + 8, cy - 40, cx + 8 + 4, cy + 48], fill=(90, 90, 90))
        d.polygon([(cx - 48, cy - 40), (cx - 2, cy - 40), (cx - 2, cy - 8), (cx - 48, cy - 8)], fill=(222, 41, 16))
        d.polygon([(cx + 12, cy - 40), (cx + 52, cy - 40), (cx + 52, cy - 8), (cx + 12, cy - 8)], fill=(36, 90, 180))
        text_cx(cx - 25, cy - 22, "\u2605", SANS_B(18), (255, 222, 0))
        d.ellipse([cx + 32, cy - 24, cx + 38, cy - 18], fill=WHITE)
    elif icon == "dome":
        d.polygon([(cx - 30, cy - 6), (cx, cy - 38), (cx + 30, cy - 6)], fill=(120, 130, 150))
        d.rectangle([cx - 34, cy - 6, cx + 34, cy + 2], fill=(90, 100, 120))
        for k in range(-2, 3):
            d.rectangle([cx + k * 14 - 4, cy + 4, cx + k * 14 + 4, cy + 34], fill=(150, 158, 172))
        d.rectangle([cx - 38, cy + 34, cx + 38, cy + 42], fill=(90, 100, 120))

# ---------- bottom ticker ----------
d.rectangle([0, 936, W, H], fill=NAVY)
d.text((24, 950), "ALSO TODAY:", font=SANS_B(19), fill=GOLD)
d.text((W - 24, 950), "Sources: Reuters, AP, CNN, WSJ", font=SANS(14),
       fill=(170, 178, 194), anchor="ra")
ticker = ("Nepal declares 3,915 missing in the August floods dead  \u2022  "
          "India votes to expand parliament  \u2022  Gaza hospitals running low on fuel")
tlines = wrap(ticker, SANS(18), W - 48)
ty = 974
for ln in tlines[:2]:
    d.text((24, ty), ln, font=SANS(18), fill=WHITE)
    ty += 22

img.save(OUT, "PNG", optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes", img.size)
