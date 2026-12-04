#!/usr/bin/env python3
"""Render v3: flowing, non-boxy 3 December 2026 world-news front page, 1024x1024 PNG.
Pillow primitives + DejaVu fonts only. No photos, no logos, no network.
Same 31 verified stories as v2: 13 drawn scenes + 18 in the ALSO list,
stats, world map with 13 pins, day timeline. The layout is a staggered
mosaic, NOT a grid: rounded panels with different radii, circular stats,
a diagonal/wavy flow, an oval map and a ribbon timeline. Run:
python3 render.py  writes assets/entry.png next to the repo dir.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "assets", "entry.png")

FD = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)

PAPER = (247, 243, 232)
INK = (18, 22, 32)
NAVY = (16, 32, 64)
NAVY2 = (24, 48, 92)
RED = (178, 34, 34)
GOLD = (201, 162, 39)
WHITE = (255, 255, 255)
GREY = (90, 96, 110)
TEAL = (14, 110, 110)
ORANGE = (214, 110, 0)
GREEN = (42, 92, 54)
PURPLE = (90, 60, 140)
BLUE = (30, 90, 160)
SOFT = (238, 232, 214)
SKY = (222, 232, 240)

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


def cx(cx_, y, s, fnt, fill):
    d.text((cx_, y), s, font=fnt, fill=fill, anchor="mm")


def wave_y(x, y0, amp, period):
    return y0 + amp * math.sin(2 * math.pi * x / period)


def wavy_line(x0, x1, y0, amp, period, fill, width=3):
    pts = [(x, wave_y(x, y0, amp, period)) for x in range(x0, x1 + 1, 4)]
    d.line(pts, fill=fill, width=width, joint="curve")


def rpanel(x, y, w, h, r, fill, outline=(200, 196, 182)):
    # soft drop shadow, then the rounded panel itself
    d.rounded_rectangle([x + 3, y + 5, x + w + 3, y + h + 5], radius=r,
                        fill=(214, 208, 192))
    d.rounded_rectangle([x, y, x + w, y + h], radius=r, fill=fill,
                        outline=outline, width=1)


# ---------- soft background blobs (break any grid feeling) ----------
d.ellipse([60, 200, 300, 330], fill=(240, 234, 216))
d.ellipse([760, 420, 1010, 560], fill=(236, 238, 226))
d.ellipse([40, 560, 220, 660], fill=(240, 236, 220))

# ---------- masthead: navy shape with rounded bottom ----------
d.rounded_rectangle([-24, -28, W + 24, 88], radius=30, fill=NAVY)
cx(W // 2, 30, "THE WORLD IN ONE DAY", SERIF_B(44), WHITE)
cx(W // 2, 64, "THURSDAY,  3  DECEMBER  2026   \u2022   31 STORIES  \u2022  13 SCENES  \u2022  6 CONTINENTS",
   SANS_B(16), GOLD)
wavy_line(0, W, 96, 3, 180, GOLD, width=4)

# ---------- stats as a row of pills, staggered ----------
STATS = [("4 KILLED", "Kyiv mall", RED), ("+2.05\u00b0C", "November heat", TEAL),
         ("550\u2192850", "India seats", NAVY2), ("224", "Mauritania boat", RED),
         ("3,915", "Nepal flood dead", TEAL), ("-14%", "Bitcoin", ORANGE)]
for i, (num, lab, col) in enumerate(STATS):
    ccx = 86 + i * 171
    ccy = 126 if i % 2 == 0 else 134
    d.rounded_rectangle([ccx - 74, ccy - 24, ccx + 74, ccy + 24], radius=24,
                        fill=WHITE, outline=col, width=3)
    cx(ccx, ccy + 1, num, SANS_B(14 if len(num) > 5 else 16), col)
    cx(ccx, ccy + 36, lab, SANS(10), INK)

# ---------- icons: drawn inside a rounded blob, never a rectangle band ----------
def icon(x, y, w, h, kind, accent):
    d.rounded_rectangle([x, y, x + w, y + h], radius=min(24, h // 2), fill=accent)
    cx0, cy0 = x + w // 2, y + h // 2
    if kind == "burst":
        pts = []
        for k in range(16):
            ang = math.pi * k / 8
            rad = 26 if k % 2 == 0 else 14
            pts.append((cx0 + rad * math.cos(ang), cy0 - 6 + rad * math.sin(ang)))
        d.polygon(pts, fill=(255, 176, 32), outline=(120, 20, 20))
        d.rectangle([cx0 - 34, cy0 + 14, cx0 + 34, cy0 + 26], fill=(40, 44, 58))
        d.rectangle([cx0 - 24, cy0 + 18, cx0 - 14, cy0 + 22], fill=(255, 220, 120))
        d.rectangle([cx0 + 4, cy0 + 18, cx0 + 24, cy0 + 22], fill=(255, 220, 120))
    elif kind == "thermo":
        d.ellipse([cx0 - 26, cy0 - 26, cx0 + 26, cy0 + 26], fill=(255, 240, 200))
        d.rectangle([cx0 - 5, cy0 - 20, cx0 + 5, cy0 + 8], fill=RED)
        d.ellipse([cx0 - 10, cy0 + 2, cx0 + 10, cy0 + 22], fill=RED)
        d.rectangle([cx0 - 2, cy0 - 20, cx0 + 2, cy0 + 8], fill=WHITE)
    elif kind == "dome":
        d.polygon([(cx0 - 28, cy0 - 2), (cx0, cy0 - 26), (cx0 + 28, cy0 - 2)], fill=WHITE)
        d.rectangle([cx0 - 32, cy0 - 2, cx0 + 32, cy0 + 4], fill=WHITE)
        for k in range(-2, 3):
            d.rectangle([cx0 + k * 13 - 3, cy0 + 6, cx0 + k * 13 + 3, cy0 + 24], fill=WHITE)
    elif kind == "bitcoin":
        d.ellipse([cx0 - 24, cy0 - 24, cx0 + 24, cy0 + 24], fill=(255, 255, 255))
        cx(cx0, cy0 + 1, "B", SANS_B(34), (247, 147, 26))
    elif kind == "chip":
        d.rectangle([cx0 - 22, cy0 - 22, cx0 + 22, cy0 + 22], fill=WHITE, outline=NAVY, width=2)
        for k in range(-1, 2):
            d.rectangle([cx0 + k * 15 - 3, cy0 - 30, cx0 + k * 15 + 3, cy0 - 22], fill=WHITE)
            d.rectangle([cx0 + k * 15 - 3, cy0 + 22, cx0 + k * 15 + 3, cy0 + 30], fill=WHITE)
        cx(cx0, cy0 + 1, "AI", SANS_B(15), NAVY)
    elif kind == "train":
        d.rectangle([cx0 - 34, cy0 - 18, cx0 + 34, cy0 + 20], fill=(30, 90, 60))
        d.rectangle([cx0 - 26, cy0 - 12, cx0 - 6, cy0 + 2], fill=(180, 220, 255))
        d.rectangle([cx0 + 6, cy0 - 12, cx0 + 26, cy0 + 2], fill=(180, 220, 255))
        d.ellipse([cx0 - 20, cy0 + 8, cx0 - 8, cy0 + 18], fill=(40, 40, 40))
        d.ellipse([cx0 + 8, cy0 + 8, cx0 + 20, cy0 + 18], fill=(40, 40, 40))
        d.line([cx0 - 40, cy0 + 26, cx0 + 40, cy0 + 26], fill=(60, 60, 60), width=3)
    elif kind == "boat":
        d.polygon([(cx0 - 30, cy0 + 4), (cx0 + 30, cy0 + 4), (cx0 + 20, cy0 + 22),
                   (cx0 - 20, cy0 + 22)], fill=(120, 70, 20))
        d.rectangle([cx0 - 2, cy0 - 24, cx0 + 2, cy0 + 4], fill=(80, 50, 10))
        d.polygon([(cx0 + 2, cy0 - 24), (cx0 + 24, cy0 - 4), (cx0 + 2, cy0 - 4)], fill=WHITE)
        d.arc([cx0 - 38, cy0 + 22, cx0 - 10, cy0 + 32], 0, 180, fill=BLUE, width=2)
        d.arc([cx0 + 10, cy0 + 22, cx0 + 38, cy0 + 32], 0, 180, fill=BLUE, width=2)
    elif kind == "rocket":
        d.ellipse([cx0 - 30, cy0 - 30, cx0 + 30, cy0 + 30], fill=(20, 40, 90))
        d.ellipse([cx0 - 12, cy0 - 6, cx0 + 12, cy0 + 18], fill=(80, 140, 220))
        d.polygon([(cx0 - 4, cy0 - 26), (cx0 + 4, cy0 - 26), (cx0, cy0 - 12)], fill=WHITE)
        d.rectangle([cx0 - 14, cy0 - 12, cx0 + 14, cy0 + 6], fill=WHITE)
        d.polygon([(cx0 - 14, cy0 - 6), (cx0 - 24, cy0 + 8), (cx0 - 14, cy0 + 6)], fill=(200, 200, 200))
        d.polygon([(cx0 + 14, cy0 - 6), (cx0 + 24, cy0 + 8), (cx0 + 14, cy0 + 6)], fill=(200, 200, 200))
    elif kind == "tower":
        d.rectangle([cx0 - 10, cy0 - 26, cx0 + 10, cy0 + 24], fill=(60, 70, 90))
        d.rectangle([cx0 - 16, cy0 - 26, cx0 + 16, cy0 - 20], fill=(60, 70, 90))
        for yy in range(-16, 22, 10):
            d.rectangle([cx0 - 6, cy0 + yy, cx0 + 6, cy0 + yy + 5], fill=(255, 220, 120))
        pts = []
        for k in range(12):
            ang = math.pi * k / 6
            rad = 12 if k % 2 == 0 else 6
            pts.append((cx0 - 26 + rad * math.cos(ang), cy0 - 18 + rad * math.sin(ang)))
        d.polygon(pts, fill=(255, 176, 32))
    elif kind == "gavel":
        d.rectangle([cx0 - 24, cy0 - 14, cx0 + 8, cy0 - 2], fill=(90, 60, 20))
        d.rectangle([cx0 - 28, cy0 - 18, cx0 - 20, cy0 + 2], fill=(120, 80, 30))
        d.rectangle([cx0 + 8, cy0 - 14, cx0 + 14, cy0 - 2], fill=(120, 80, 30))
        d.line([cx0 + 10, cy0 - 8, cx0 + 26, cy0 + 14], fill=(90, 60, 20), width=4)
        d.rectangle([cx0 - 28, cy0 + 18, cx0 + 28, cy0 + 24], fill=(90, 60, 20))
    elif kind == "waves":
        for yy in (-14, 0, 14):
            d.arc([cx0 - 32, cy0 + yy - 8, cx0 - 4, cy0 + yy + 8], 180, 360, fill=WHITE, width=3)
            d.arc([cx0 + 2, cy0 + yy - 8, cx0 + 30, cy0 + yy + 8], 180, 360, fill=WHITE, width=3)
    elif kind == "tents":
        d.polygon([(cx0 - 30, cy0 + 20), (cx0 - 6, cy0 - 14), (cx0 + 18, cy0 + 20)], fill=WHITE)
        d.polygon([(cx0 - 2, cy0 + 20), (cx0 + 16, cy0 - 4), (cx0 + 34, cy0 + 20)], fill=(220, 220, 220))
        d.line([cx0 - 34, cy0 + 24, cx0 + 38, cy0 + 24], fill=WHITE, width=2)
    elif kind == "globe":
        d.ellipse([cx0 - 26, cy0 - 26, cx0 + 26, cy0 + 26], fill=(80, 140, 220))
        d.ellipse([cx0 - 14, cy0 - 18, cx0 + 2, cy0 - 2], fill=(60, 160, 90))
        d.ellipse([cx0 + 2, cy0 + 4, cx0 + 16, cy0 + 20], fill=(60, 160, 90))
        d.rectangle([cx0 - 26, cy0 + 14, cx0 + 26, cy0 + 18], fill=(255, 120, 60))

# ---------- scenes (same 31-story content as v2) ----------
SCENES = [
    (1, "KYIV \u2022 WAR", RED, "Russian drone hits Kyiv mall",
     "4 killed, 30+ hurt at Oasis mall in Obolon; third day of daytime strikes.",
     "burst"),
    (2, "CLIMATE \u2022 WORLD", TEAL, "November passes 2\u00b0C first",
     "Copernicus: November +2.05\u00b0C above pre-industrial, a first for any month.",
     "thermo"),
    (3, "INDIA \u2022 PARLIAMENT", NAVY2, "India votes to grow parliament",
     "Rajya Sabha backs 550\u2192850 seats, 177\u201365; a third reserved for women.",
     "dome"),
    (4, "MARKETS \u2022 CRYPTO", ORANGE, "Bitcoin crashes 14%",
     "To ~$51,000, lowest since Aug 2024, on an NSA warning.",
     "bitcoin"),
    (5, "TECH \u2022 WASHINGTON", BLUE, "Huang grilled in Senate",
     "Nvidia chief admits chips were smuggled to China.",
     "chip"),
    (6, "ASIA \u2022 DIPLOMACY", GREEN, "Kim ends China visit",
     "Tours Tianjin port and dairy, then boards his armoured train home.",
     "train"),
    (7, "AFRICA \u2022 MIGRATION", RED, "224 feared dead off Mauritania",
     "Senegal boat toll put at 224; 395 aboard, 171 survived.",
     "boat"),
    (8, "SPACE \u2022 NASA", NAVY2, "Clipper swings past Earth",
     "Clipper flies by at 20:14 UTC, 3,200 km up, en route to Jupiter.",
     "rocket"),
    (9, "RIYADH \u2022 CONFLICT", RED, "Houthi debris hits Riyadh tower",
     "Missile intercepted at 01:59; debris injures 4 in a tower.",
     "tower"),
    (10, "SEOUL \u2022 JUSTICE", PURPLE, "Ex-first lady keeps 5-year term",
     "Top court upholds Kim Keon Hee sentence for gifts-for-favours.",
     "gavel"),
    (11, "NEPAL \u2022 DISASTER", TEAL, "3,915 flood missing declared dead",
     "Nepal lists August flood missing as dead; families can claim.",
     "waves"),
    (12, "GAZA \u2022 HUMANITARIAN", ORANGE, "Storm floods 67 Gaza tent camps",
     "Heavy rain swamps shelters; 4,902 families hit, fuel low.",
     "tents"),
    (13, "CLIMATE \u2022 UN", TEAL, "Strongest El Ni\u00f1o on record",
     "WMO: peaks Dec\u2013Jan, may push 49m more into hunger by 2027.",
     "globe"),
]


def scene(x, y, w, h, r, num, kick, accent, head, cap, kind, big):
    rpanel(x, y, w, h, r, WHITE)
    ih = 56 if big else 46
    icon(x + 8, y + 8, w - 16, ih, kind, accent)
    ty = y + ih + 12
    # number badge overlapping the icon blob's bottom edge
    d.ellipse([x + 10, ty - 4, x + 34, ty + 20], fill=accent, outline=WHITE, width=2)
    cx(x + 22, ty + 8, str(num), SANS_B(11 if not big else 12), WHITE)
    d.text((x + 40, ty - 1), kick, font=SANS_B(10 if not big else 11), fill=accent)
    hf = SANS_B(19 if big else 15)
    hlines = wrap(head, hf, w - 16)
    hy = ty + 20
    for ln in hlines[:3 if big else 2]:
        d.text((x + 8, hy), ln, font=hf, fill=INK)
        hy += 22 if big else 17
    cf = SANS(12 if big else 10)
    clines = wrap(cap, cf, w - 16)
    cy = hy + 1
    for ln in clines[:3 if big else 2]:
        d.text((x + 8, cy), ln, font=cf, fill=(52, 58, 72))
        cy += 15 if big else 12


# flowing mosaic: varied widths, radii and staggered heights — no grid
# row A: hero Kyiv (wide, soft corners) + climate (pill) + India (narrow)
scene(16, 182, 520, 190, 36, *SCENES[0], True)
scene(552, 182, 236, 190, 64, *SCENES[1], True)
scene(804, 182, 200, 190, 28, *SCENES[2], True)
wavy_line(0, W, 380, 3, 220, GOLD, width=2)
# row B: five medium scenes, alternating y-offset and radius
_bx = [16, 216, 416, 616, 816]
_by = [392, 402, 392, 402, 392]
_bh = [150, 140, 150, 140, 150]
_br = [48, 20, 36, 52, 28]
for j in range(5):
    n, k, a, hd, cp, ic = SCENES[3 + j]
    scene(_bx[j], _by[j], 188, _bh[j], _br[j], n, k, a, hd, cp, ic, False)
wavy_line(0, W, 550, 3, 260, GOLD, width=2)
# row C: five more, staggered the other way
_cx = [16, 216, 416, 616, 816]
_cy = [556, 548, 556, 548, 556]
_ch = [136, 146, 136, 146, 136]
_cr = [28, 44, 20, 40, 56]
for j in range(5):
    n, k, a, hd, cp, ic = SCENES[8 + j]
    scene(_cx[j], _cy[j], 188, _ch[j], _cr[j], n, k, a, hd, cp, ic, False)

# ---------- world map as a soft oval ----------
d.text((16, 706), "WHERE IT HAPPENED \u2014 13 PINS", font=SANS_B(13), fill=NAVY)
d.text((W - 16, 706), "1 Kyiv  2 Climate  3 Delhi  4 New York  5 Washington  6 Beijing  7 Mauritania  8 Atlantic  9 Riyadh  10 Seoul  11 Nepal  12 Gaza  13 Pacific",
       font=SANS(9), fill=GREY, anchor="ra")
d.ellipse([16, 722, W - 16, 796], fill=SKY)
for (bx, by, bw, bh) in [(90, 742, 170, 30), (255, 762, 60, 24), (470, 730, 60, 20),
                         (475, 750, 70, 36), (580, 730, 280, 40), (840, 766, 60, 16)]:
    d.ellipse([bx, by, bx + bw, by + bh], fill=(170, 185, 165))
PINS = [(505, 736), (880, 736), (640, 758), (150, 746), (188, 760), (762, 742),
        (458, 766), (390, 774), (560, 760), (800, 750), (668, 752), (545, 762), (102, 776)]
for i, (px, py) in enumerate(PINS, 1):
    d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED, outline=WHITE, width=2)
    cx(px, py + 1, str(i), SANS_B(9), WHITE)

# ---------- ALSO list: two flowing columns, wavy divider, no box ----------
d.text((16, 802), "ALSO ON THURSDAY, 3 DECEMBER \u2014 18 MORE STORIES", font=SANS_B(14), fill=NAVY)
wavy_line(16, W - 16, 822, 2, 200, GOLD, width=3)
ALSO = [
    "US jobless claims fall to 181,000, lowest since 1969",
    "EU ministers agree to curb Russian visas",
    "Buffett tributes pour in; Berkshire icon died Tue, aged 96",
    "Epstein files bill passes Senate unanimously, to Trump",
    "Rebels force 1,700+ to flee eastern DR Congo to Burundi",
    "Brazil enacts sweeping national security amendment",
    "M5.3 quake shakes Queensland coast off Mackay",
    "Ethiopia approves shift to a presidential system",
    "At least 17 killed in unrest in Indonesia's Papua",
    "More tankers hit mines in Hormuz as US blockade holds",
    "Rubio warns Ukraine war could spread, at NATO talks",
    "Russia summons UK and French envoys over Macron call",
    "Eisenkot closer to forming Israeli government",
    "500 troops could deploy to Gaza within 60 days",
    "Vatican panel finds abuse in religious orders",
    "Trump clears Syria for US military aid",
    "Pope condemns settler attacks on West Bank churches",
    "BHP & Lundin approve $8.7b copper-gold mine",
]
for i, item in enumerate(ALSO):
    col = 0 if i < 9 else 1
    row = i % 9
    xx = 20 + col * 512
    yy = 830 + row * 12
    d.ellipse([xx, yy + 3, xx + 7, yy + 10], fill=GOLD)
    d.text((xx + 12, yy), f"{i + 14}. {item}", font=SANS(11), fill=INK)
# wavy vertical divider between the two columns
pts = [(508 + 3 * math.sin((y - 830) / 18.0), y) for y in range(830, 942, 4)]
d.line(pts, fill=(200, 196, 182), width=1, joint="curve")

# ---------- timeline as a flowing ribbon ----------
wavy_line(16, W - 16, 950, 4, 240, GOLD, width=3)
TL = [("01:59", "Riyadh debris"), ("MORNING", "Kyiv mall hit"),
      ("10:00 ET", "Huang hearing"), ("AFTERNOON", "Kim leaves China"),
      ("20:14 UTC", "Clipper past Earth")]
tx = 20
for t, lab in TL:
    d.ellipse([tx, 944, tx + 12, 956], fill=RED, outline=WHITE, width=2)
    d.text((tx + 18, 942), t, font=SANS_B(11), fill=RED)
    d.text((tx + 18, 956), lab, font=SANS(10), fill=INK)
    tx += 202

# ---------- footer: navy shape with rounded top ----------
d.rounded_rectangle([-24, 980, W + 24, H + 24], radius=24, fill=NAVY)
d.text((16, 988), "Sources: Reuters, AP, BBC, Copernicus, NASA, WMO, Labor Dept \u2014 all stories dated or reported 3 Dec 2026",
       font=SANS(11), fill=(200, 208, 224))
d.text((W - 16, 1004), "NOT 3 DEC: Buffett died 1 Dec; Mauritania boat sank 1 Dec",
       font=SANS(10), fill=(170, 178, 194), anchor="ra")

img.save(OUT, "PNG", optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes", img.size)
