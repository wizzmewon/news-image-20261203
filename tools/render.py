#!/usr/bin/env python3
"""Render v2: dense 3 December 2026 world-news front page, 1024x1024 PNG.
Pillow primitives + DejaVu fonts only. No photos, no logos, no network.
31 verified stories: 13 drawn scenes + 18 in the ALSO list, stats strip,
world map with 13 pins, day timeline. Run: python3 render.py
writes assets/entry.png next to the repo dir.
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


# ---------- masthead ----------
d.rectangle([0, 0, W, 86], fill=NAVY)
d.rectangle([0, 86, W, 90], fill=GOLD)
cx(W // 2, 30, "THE WORLD IN ONE DAY", SERIF_B(44), WHITE)
cx(W // 2, 66, "THURSDAY,  3  DECEMBER  2026   \u2022   31 STORIES  \u2022  13 SCENES  \u2022  6 CONTINENTS",
   SANS_B(17), GOLD)

# ---------- stats strip ----------
STATS = [("4 KILLED", "Kyiv mall"), ("+2.05\u00b0C", "November heat"),
         ("550\u2192850", "India seats"), ("224", "Mauritania boat"),
         ("3,915", "Nepal flood dead"), ("-14%", "Bitcoin")]
d.rectangle([0, 90, W, 126], fill=(232, 226, 208))
sx = 0
for num, lab in STATS:
    cw = W // 6
    cx(sx + cw // 2, 104, num, SANS_B(19), RED)
    cx(sx + cw // 2, 119, lab, SANS(11), INK)
    if sx:
        d.line([sx, 94, sx, 122], fill=(190, 184, 164), width=1)
    sx += cw

# ---------- icons (drawn in a band: x, y, w, h, kind) ----------
def icon(x, y, w, h, kind, accent):
    d.rectangle([x, y, x + w, y + h], fill=accent)
    cx0, cy0 = x + w // 2, y + h // 2
    if kind == "burst":  # Kyiv mall explosion
        pts = []
        for k in range(16):
            ang = math.pi * k / 8
            rad = 26 if k % 2 == 0 else 14
            pts.append((cx0 + rad * math.cos(ang), cy0 - 6 + rad * math.sin(ang)))
        d.polygon(pts, fill=(255, 176, 32), outline=(120, 20, 20))
        d.rectangle([cx0 - 34, cy0 + 14, cx0 + 34, cy0 + 26], fill=(40, 44, 58))
        d.rectangle([cx0 - 24, cy0 + 18, cx0 - 14, cy0 + 22], fill=(255, 220, 120))
        d.rectangle([cx0 + 4, cy0 + 18, cx0 + 24, cy0 + 22], fill=(255, 220, 120))
    elif kind == "thermo":  # climate
        d.ellipse([cx0 - 26, cy0 - 26, cx0 + 26, cy0 + 26], fill=(255, 240, 200))
        d.rectangle([cx0 - 5, cy0 - 20, cx0 + 5, cy0 + 8], fill=RED)
        d.ellipse([cx0 - 10, cy0 + 2, cx0 + 10, cy0 + 22], fill=RED)
        d.rectangle([cx0 - 2, cy0 - 20, cx0 + 2, cy0 + 8], fill=WHITE)
    elif kind == "dome":  # parliament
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
    elif kind == "rocket":  # Europa Clipper
        d.ellipse([cx0 - 30, cy0 - 30, cx0 + 30, cy0 + 30], fill=(20, 40, 90))
        d.ellipse([cx0 - 12, cy0 - 6, cx0 + 12, cy0 + 18], fill=(80, 140, 220))
        d.polygon([(cx0 - 4, cy0 - 26), (cx0 + 4, cy0 - 26), (cx0, cy0 - 12)], fill=WHITE)
        d.rectangle([cx0 - 14, cy0 - 12, cx0 + 14, cy0 + 6], fill=WHITE)
        d.polygon([(cx0 - 14, cy0 - 6), (cx0 - 24, cy0 + 8), (cx0 - 14, cy0 + 6)], fill=(200, 200, 200))
        d.polygon([(cx0 + 14, cy0 - 6), (cx0 + 24, cy0 + 8), (cx0 + 14, cy0 + 6)], fill=(200, 200, 200))
    elif kind == "tower":  # Riyadh missile debris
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
    elif kind == "gavel":  # court
        d.rectangle([cx0 - 24, cy0 - 14, cx0 + 8, cy0 - 2], fill=(90, 60, 20))
        d.rectangle([cx0 - 28, cy0 - 18, cx0 - 20, cy0 + 2], fill=(120, 80, 30))
        d.rectangle([cx0 + 8, cy0 - 14, cx0 + 14, cy0 - 2], fill=(120, 80, 30))
        d.line([cx0 + 10, cy0 - 8, cx0 + 26, cy0 + 14], fill=(90, 60, 20), width=4)
        d.rectangle([cx0 - 28, cy0 + 18, cx0 + 28, cy0 + 24], fill=(90, 60, 20))
    elif kind == "waves":  # Nepal floods
        for i, yy in enumerate((-14, 0, 14)):
            d.arc([cx0 - 32, cy0 + yy - 8, cx0 - 4, cy0 + yy + 8], 180, 360, fill=WHITE, width=3)
            d.arc([cx0 + 2, cy0 + yy - 8, cx0 + 30, cy0 + yy + 8], 180, 360, fill=WHITE, width=3)
    elif kind == "tents":  # Gaza
        d.polygon([(cx0 - 30, cy0 + 20), (cx0 - 6, cy0 - 14), (cx0 + 18, cy0 + 20)], fill=WHITE)
        d.polygon([(cx0 - 2, cy0 + 20), (cx0 + 16, cy0 - 4), (cx0 + 34, cy0 + 20)], fill=(220, 220, 220))
        d.line([cx0 - 34, cy0 + 24, cx0 + 38, cy0 + 24], fill=WHITE, width=2)
    elif kind == "globe":  # El Nino
        d.ellipse([cx0 - 26, cy0 - 26, cx0 + 26, cy0 + 26], fill=(80, 140, 220))
        d.ellipse([cx0 - 14, cy0 - 18, cx0 + 2, cy0 - 2], fill=(60, 160, 90))
        d.ellipse([cx0 + 2, cy0 + 4, cx0 + 16, cy0 + 20], fill=(60, 160, 90))
        d.rectangle([cx0 - 26, cy0 + 14, cx0 + 26, cy0 + 18], fill=(255, 120, 60))

# ---------- scenes ----------
# (num, kicker, accent, headline, caption, icon)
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
     "To ~$51,000, lowest since Aug 2024, on an NSA quantum-encryption warning.",
     "bitcoin"),
    (5, "TECH \u2022 WASHINGTON", BLUE, "Huang grilled in Senate",
     "Nvidia chief admits chips were smuggled to China; senators order records kept.",
     "chip"),
    (6, "ASIA \u2022 DIPLOMACY", GREEN, "Kim ends China visit",
     "Tours Tianjin port and dairy, then boards his armoured train home.",
     "train"),
    (7, "AFRICA \u2022 MIGRATION", RED, "224 feared dead off Mauritania",
     "Senegal boat toll put at 224; 395 aboard, 171 survived the Atlantic crossing.",
     "boat"),
    (8, "SPACE \u2022 NASA", NAVY2, "Clipper swings past Earth",
     "Europa Clipper flies by at 20:14 UTC, 3,200 km up, bound for Jupiter in 2030.",
     "rocket"),
    (9, "RIYADH \u2022 CONFLICT", RED, "Houthi debris hits Riyadh tower",
     "Missile intercepted at 01:59; falling debris injures 4 in an office tower.",
     "tower"),
    (10, "SEOUL \u2022 JUSTICE", PURPLE, "Ex-first lady keeps 5-year term",
     "Top court upholds Kim Keon Hee sentence for gifts-for-favours.",
     "gavel"),
    (11, "NEPAL \u2022 DISASTER", TEAL, "3,915 flood missing declared dead",
     "Nepal lists August glacier-flood missing as dead; families can claim.",
     "waves"),
    (12, "GAZA \u2022 HUMANITARIAN", ORANGE, "Storm floods 67 Gaza tent camps",
     "Heavy rain swamps shelters; 4,902 families hit, hospitals low on fuel.",
     "tents"),
    (13, "CLIMATE \u2022 UN", TEAL, "Strongest El Ni\u00f1o on record",
     "WMO: peaks Dec\u2013Jan, may push 49m more into acute hunger by 2027.",
     "globe"),
]


def panel(x, y, w, h, num, kick, accent, head, cap, kind, big):
    d.rectangle([x, y, x + w, y + h], fill=WHITE, outline=(200, 196, 182), width=1)
    d.rectangle([x, y, x + w, y + 4], fill=accent)
    ih = 62 if big else 46
    icon(x + 6, y + 8, w - 12, ih, kind, accent)
    ty = y + ih + 14
    d.ellipse([x + 8, ty - 2, x + 26, ty + 16], fill=accent)
    cx(x + 17, ty + 7, str(num), SANS_B(11 if not big else 12), WHITE)
    d.text((x + 32, ty - 1), kick, font=SANS_B(10 if not big else 11), fill=accent)
    hf = SANS_B(19 if big else 15)
    hlines = wrap(head, hf, w - 16)
    hy = ty + 20
    for ln in hlines[:3 if big else 2]:
        d.text((x + 8, hy), ln, font=hf, fill=INK)
        hy += 22 if big else 18
    cf = SANS(12 if big else 10)
    clines = wrap(cap, cf, w - 16)
    cy = hy + 2
    for ln in clines[:3]:
        d.text((x + 8, cy), ln, font=cf, fill=(52, 58, 72))
        cy += 15 if big else 13


# row A: 3 large
AW, AH, AG = 325, 200, 13
for i in range(3):
    n, k, a, hd, cp, ic = SCENES[i]
    panel(13 + i * (AW + AG), 132, AW, AH, n, k, a, hd, cp, ic, True)
# rows B/C: 5 medium each
MW, MH, MG = 194, 158, 13
for row in range(2):
    for j in range(5):
        n, k, a, hd, cp, ic = SCENES[3 + row * 5 + j]
        panel(13 + j * (MW + MG), 338 + row * (MH + 6), MW, MH, n, k, a, hd, cp, ic, False)

# ---------- world map strip ----------
MY0, MY1 = 664, 786
d.rectangle([0, MY0, W, MY1], fill=(222, 232, 240))
d.text((14, MY0 + 6), "WHERE IT HAPPENED \u2014 13 PINS", font=SANS_B(13), fill=NAVY)
d.text((W - 14, MY0 + 6), "1 Kyiv  2 Climate  3 Delhi  4 New York  5 Washington  6 Beijing  7 Mauritania  8 Atlantic  9 Riyadh  10 Seoul  11 Nepal  12 Gaza  13 Pacific",
       font=SANS(10), fill=GREY, anchor="ra")
# rough continent blobs
for (bx, by, bw, bh) in [(70, 700, 180, 44), (235, 748, 70, 34), (470, 692, 70, 28),
                         (475, 724, 80, 52), (575, 692, 300, 56), (830, 758, 70, 22)]:
    d.ellipse([bx, by, bx + bw, by + bh], fill=(170, 185, 165))
PINS = [(505, 700), (880, 700), (640, 738), (140, 708), (178, 728), (762, 706),
        (458, 746), (380, 760), (560, 740), (800, 714), (668, 716), (545, 726), (92, 768)]
for i, (px, py) in enumerate(PINS, 1):
    d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED, outline=WHITE, width=2)
    cx(px, py + 1, str(i), SANS_B(9), WHITE)

# ---------- ALSO list ----------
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
d.rectangle([0, 792, W, 796], fill=NAVY)
d.text((14, 804), "ALSO ON THURSDAY, 3 DECEMBER \u2014 18 MORE STORIES", font=SANS_B(14), fill=GOLD)
ay = 826
for i, item in enumerate(ALSO):
    col = 0 if i < 9 else 1
    row = i % 9
    xx = 14 + col * 512
    yy = ay + row * 15
    d.text((xx, yy), f"{i + 14}. {item}", font=SANS(11), fill=INK)

# ---------- timeline ----------
d.rectangle([0, 962, W, 966], fill=GOLD)
TL = [("01:59", "Houthi missile debris, Riyadh"),
      ("MORNING", "Kyiv mall hit, Obolon"),
      ("10:00 ET", "Huang Senate hearing"),
      ("AFTERNOON", "Kim leaves China by train"),
      ("20:14 UTC", "Clipper flies past Earth")]
tx = 14
for t, lab in TL:
    d.text((tx, 972), t, font=SANS_B(12), fill=RED)
    for ln in wrap(lab, SANS(10), 185):
        d.text((tx, 988), ln, font=SANS(10), fill=INK)
        break
    tx += 202

# ---------- footer ----------
d.rectangle([0, 1004, W, H], fill=NAVY)
d.text((14, 1012), "Sources: Reuters, AP, BBC, Copernicus, NASA, WMO, Labor Dept \u2014 all stories dated or reported 3 Dec 2026",
       font=SANS(11), fill=(200, 208, 224))
d.text((W - 14, 1012), "NOT 3 DEC: Buffett died 1 Dec; Mauritania boat sank 1 Dec",
       font=SANS(10), fill=(170, 178, 194), anchor="ra")

img.save(OUT, "PNG", optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes", img.size)
