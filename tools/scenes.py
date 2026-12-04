#!/usr/bin/env python3
"""Detailed, realistic-style scene illustrations for the news-image entry.

Every scene is an ORIGINAL illustration drawn with Pillow vector
primitives only — no photos, no downloaded images, no network. Each
painter renders one headline's scene inside a small box (w x h, about
170-500 px wide, 46-56 px tall) with layered depth: sky gradient,
background, midground, foreground, soft glows, shading, highlights,
texture and small human silhouettes (never a recognisable face, never
text inside the art — headlines stay as text in the panel below).

paint_scene(img, x, y, w, h, kind, accent) pastes the finished scene
into the front page, clipped to a rounded blob.
"""
import math
from PIL import Image, ImageDraw, ImageFilter


def _vg(dr, w, h, c1, c2):
    """Vertical gradient background."""
    for yy in range(h):
        t = yy / max(1, h - 1)
        col = tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3))
        dr.line([(0, yy), (w, yy)], fill=col)


def _hg(dr, w, h, c1, c2):
    """Horizontal gradient background."""
    for xx in range(w):
        t = xx / max(1, w - 1)
        col = tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3))
        dr.line([(xx, 0), (xx, h)], fill=col)


def _soft(layer, cx, cy, r, rgb, alpha=90):
    """Soft blurred glow disc on the RGBA layer."""
    ov = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    od.ellipse([cx - r, cy - r, cx + r, cy + r], fill=rgb + (alpha,))
    ov = ov.filter(ImageFilter.GaussianBlur(r / 2.5))
    layer.alpha_composite(ov)


def _smoke(layer, cx, cy, r, alpha=110):
    """Cluster of soft grey smoke puffs."""
    for dx, dy, rr in [(-r, 0, r * 0.7), (0, -r * 0.5, r * 0.85),
                       (r * 0.8, 0, r * 0.6), (r * 0.3, r * 0.4, r * 0.5),
                       (-r * 0.6, -r * 0.6, r * 0.55)]:
        _soft(layer, cx + dx, cy + dy, rr, (90, 88, 84), alpha)


def _person(dr, x, y, s, col=(30, 28, 34)):
    """Small human silhouette (head + shoulders), no face."""
    dr.ellipse([x - s * 0.28, y - s, x + s * 0.28, y - s * 0.44], fill=col)
    dr.pieslice([x - s * 0.5, y - s * 0.44, x + s * 0.5, y + s * 0.5],
                180, 360, fill=col)


def _windows(dr, x, y, w, h, cols, rows, lit, col_lit, col_dark):
    """Grid of windows, pseudo-randomly lit (deterministic)."""
    cols, rows = int(cols), int(rows)
    cw, ch = w / cols, h / rows
    for r in range(rows):
        for c in range(cols):
            on = ((r * 7 + c * 5 + x) % 5) < 3
            fill = col_lit if on else col_dark
            if lit and on:
                fill = col_lit
            dr.rectangle([x + c * cw + 1, y + r * ch + 1,
                          x + (c + 1) * cw - 1, y + (r + 1) * ch - 1],
                         fill=fill)


def _building(dr, x, y, w, h, col, win_col=(255, 214, 120)):
    dr.rectangle([x, y, x + w, y + h], fill=col)
    _windows(dr, x + 2, y + 3, w - 4, h - 5, max(2, w // 10), max(2, h // 8),
             True, win_col, (40, 42, 52))


def _mountains(dr, w, h, base, cols):
    for i, (x0, x1, peak, col) in enumerate(cols):
        dr.polygon([(x0, base), ((x0 + x1) / 2, peak), (x1, base)], fill=col)
        mx = (x0 + x1) / 2
        dr.polygon([(mx - 8, peak + 10), (mx, peak), (mx + 8, peak + 10)],
                   fill=(245, 245, 240))


def _burst(layer, dr, w, h, accent):
    _vg(dr, w, h, (255, 176, 92), (140, 34, 26))
    _soft(layer, w * 0.68, h * 0.42, 26, (255, 210, 90), 120)
    # dusk skyline, near and far
    _building(dr, 0, h * 0.55, w * 0.22, h * 0.45, (58, 34, 40))
    _building(dr, w * 0.20, h * 0.42, w * 0.18, h * 0.58, (44, 26, 34))
    _building(dr, w * 0.82, h * 0.50, w * 0.18, h * 0.50, (52, 30, 38))
    # the mall: low wide building, lit shopfront, fireball above it
    dr.rectangle([w * 0.38, h * 0.62, w * 0.72, h], fill=(70, 44, 40))
    for i in range(6):
        dr.rectangle([w * 0.40 + i * w * 0.05, h * 0.70,
                      w * 0.435 + i * w * 0.05, h * 0.92],
                     fill=(255, 214, 120) if i % 2 == 0 else (200, 120, 60))
    pts = []
    for k in range(16):
        ang = math.pi * k / 8
        rad = 22 if k % 2 == 0 else 11
        pts.append((w * 0.55 + rad * math.cos(ang),
                    h * 0.45 + rad * math.sin(ang)))
    dr.polygon(pts, fill=(255, 176, 32), outline=(140, 30, 10))
    dr.ellipse([w * 0.55 - 7, h * 0.45 - 7, w * 0.55 + 7, h * 0.45 + 7],
               fill=(255, 240, 160))
    _smoke(layer, w * 0.55, h * 0.16, 12)
    _smoke(layer, w * 0.42, h * 0.22, 9, 90)
    # street foreground with headlights
    dr.rectangle([0, h * 0.92, w, h], fill=(28, 22, 26))
    for i in range(4):
        dr.ellipse([w * (0.12 + i * 0.22) - 2, h * 0.94,
                    w * (0.12 + i * 0.22) + 2, h * 0.98],
                   fill=(255, 240, 180))


def _thermo(layer, dr, w, h, accent):
    _vg(dr, w, h, (205, 232, 240), (255, 226, 170))
    _soft(layer, w * 0.82, h * 0.30, 18, (255, 210, 110), 110)
    # bar chart of warming months, rising to the right
    base = h * 0.92
    for i in range(6):
        bh = h * (0.18 + i * 0.11)
        col = (90, 160, 190) if i < 3 else ((240, 140, 60) if i < 5 else (200, 40, 30))
        dr.rectangle([w * 0.08 + i * w * 0.09, base - bh,
                      w * 0.15 + i * w * 0.09, base], fill=col)
        dr.rectangle([w * 0.08 + i * w * 0.09, base - bh,
                      w * 0.10 + i * w * 0.09, base], fill=(255, 255, 255))
    dr.line([(0, base), (w, base)], fill=(60, 70, 80), width=2)
    # globe, left-centre
    gx, gy, gr = w * 0.62, h * 0.42, 15
    dr.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], fill=(70, 130, 200))
    dr.ellipse([gx - gr + 4, gy - gr + 3, gx - 2, gy + 2], fill=(70, 170, 100))
    dr.ellipse([gx + 1, gy + 2, gx + gr - 3, gy + gr - 4], fill=(70, 170, 100))
    dr.arc([gx - gr, gy - gr, gx + gr, gy + gr], 200, 340, fill=(255, 255, 255), width=1)
    # thermometer, right
    tx = w * 0.88
    dr.rounded_rectangle([tx - 5, h * 0.14, tx + 5, h * 0.72], radius=5, fill=(250, 250, 245))
    dr.ellipse([tx - 10, h * 0.66, tx + 10, h * 0.92], fill=(250, 250, 245))
    dr.rectangle([tx - 2, h * 0.30, tx + 2, h * 0.72], fill=(200, 40, 30))
    dr.ellipse([tx - 7, h * 0.68, tx + 7, h * 0.88], fill=(200, 40, 30))
    for i in range(4):
        yy = h * (0.24 + i * 0.12)
        dr.line([(tx + 5, yy), (tx + 10, yy)], fill=(90, 90, 90), width=1)


def _dome(layer, dr, w, h, accent):
    _vg(dr, w, h, (250, 236, 200), (214, 196, 160))
    _soft(layer, w * 0.85, h * 0.22, 16, (255, 240, 180), 100)
    # lawn and steps
    dr.rectangle([0, h * 0.82, w, h], fill=(90, 130, 80))
    for i in range(3):
        dr.rectangle([w * 0.18, h * (0.74 - i * 0.045), w * 0.82, h * (0.78 - i * 0.045)],
                     fill=(200, 190, 170))
    # colonnade
    dr.rectangle([w * 0.20, h * 0.48, w * 0.80, h * 0.74], fill=(240, 232, 214))
    for i in range(6):
        cx0 = w * (0.24 + i * 0.112)
        dr.rectangle([cx0 - 3, h * 0.50, cx0 + 3, h * 0.74], fill=(250, 246, 236))
        dr.rectangle([cx0 - 5, h * 0.48, cx0 + 5, h * 0.51], fill=(230, 220, 200))
    dr.rectangle([w * 0.20, h * 0.44, w * 0.80, h * 0.48], fill=(226, 214, 188))
    # dome with ribs: a proper tall half-ellipse, not a flat cap
    dcx, dcy, rx, ry = w * 0.50, h * 0.46, w * 0.15, h * 0.44
    dr.pieslice([dcx - rx, dcy - ry, dcx + rx, dcy + ry], 180, 360,
                fill=(120, 140, 160))
    for deg in (205, 240, 270, 300, 335):
        ang = math.radians(deg)
        dr.line([(dcx, dcy),
                 (dcx + rx * math.cos(ang), dcy + ry * math.sin(ang))],
                fill=(90, 110, 130), width=1)
    dr.rectangle([dcx - 2, dcy - ry - 6, dcx + 2, dcy - ry], fill=(200, 170, 60))
    dr.ellipse([dcx - 3, dcy - ry - 9, dcx + 3, dcy - ry - 3], fill=(200, 170, 60))
    # flag on the dome
    dr.line([(dcx, dcy - ry - 9), (dcx, dcy - ry - 20)], fill=(60, 60, 60), width=1)
    dr.polygon([(dcx, dcy - ry - 20), (dcx + w * 0.10, dcy - ry - 17),
                (dcx, dcy - ry - 14)], fill=(255, 153, 51))
    # crowd silhouettes on the lawn
    for i, fx in enumerate([0.10, 0.16, 0.86, 0.92]):
        _person(dr, w * fx, h * 0.96, 7, (40, 38, 44))


def _bitcoin(layer, dr, w, h, accent):
    _vg(dr, w, h, (18, 28, 54), (48, 60, 96))
    # skyline behind
    for i, (bx, bw, bh) in enumerate([(0.0, 0.10, 0.30), (0.12, 0.08, 0.42),
                                      (0.72, 0.09, 0.36), (0.84, 0.10, 0.28)]):
        _building(dr, w * bx, h * (1 - bh), w * bw, h * bh, (24, 32, 58),
                  (255, 220, 130))
    # gold coin, left, with shading and highlight
    cx0, cy0, r = w * 0.26, h * 0.50, 19
    dr.ellipse([cx0 - r, cy0 - r, cx0 + r, cy0 + r], fill=(176, 110, 10))
    dr.ellipse([cx0 - r + 2, cy0 - r + 1, cx0 + r - 1, cy0 + r - 2], fill=(247, 147, 26))
    dr.arc([cx0 - r + 4, cy0 - r + 4, cx0 + r - 5, cy0 + r - 5], 200, 320,
           fill=(255, 220, 140), width=3)
    dr.text((cx0, cy0 + 1), "B", font=_font_b(24), fill=(255, 255, 255), anchor="mm")
    # falling candlestick chart, right
    gx0, gy0, gw, gh = w * 0.52, h * 0.12, w * 0.44, h * 0.76
    for i in range(4):
        yy = gy0 + i * gh / 3
        dr.line([(gx0, yy), (gx0 + gw, yy)], fill=(90, 100, 130), width=1)
    prev = gy0 + gh * 0.15
    for i in range(6):
        x0 = gx0 + i * gw / 6 + 2
        y1 = gy0 + gh * (0.15 + i * 0.11)
        y2 = y1 + gh * 0.12
        dr.line([(x0 + 4, y1 - 4), (x0 + 4, y2 + 4)], fill=(220, 60, 50), width=1)
        dr.rectangle([x0, y1, x0 + 8, y2], fill=(220, 60, 50))
        dr.line([(gx0 + (i - 0.5) * gw / 6 + 4, prev),
                 (x0 + 4, y1)], fill=(255, 120, 100), width=2)
        prev = y1
    dr.polygon([(gx0 + gw - 12, gy0 + gh * 0.82), (gx0 + gw - 2, gy0 + gh * 0.82),
                (gx0 + gw - 7, gy0 + gh * 0.82 + 8)], fill=(220, 60, 50))


def _chip(layer, dr, w, h, accent):
    # wood-panelled hearing room
    _vg(dr, w, h, (122, 84, 52), (84, 56, 32))
    for i in range(7):
        xx = i * w / 6
        dr.line([(xx, 0), (xx, h * 0.62)], fill=(70, 46, 26), width=2)
    # US flag, left
    fx, fy, fw, fh = w * 0.04, h * 0.10, w * 0.16, h * 0.42
    for i in range(7):
        dr.rectangle([fx, fy + i * fh / 7, fx + fw, fy + (i + 1) * fh / 7],
                     fill=(178, 34, 34) if i % 2 == 0 else (250, 250, 245))
    dr.rectangle([fx, fy, fx + fw * 0.45, fy + fh * 0.55], fill=(30, 50, 100))
    for r in range(3):
        for c in range(3):
            dr.ellipse([fx + 3 + c * 5, fy + 3 + r * 5, fx + 6 + c * 5, fy + 6 + r * 5],
                       fill=(255, 255, 255))
    # witness desk with microphones and seated silhouettes
    dr.rectangle([0, h * 0.62, w, h], fill=(96, 62, 36))
    dr.rectangle([0, h * 0.62, w, h * 0.68], fill=(140, 96, 56))
    for i, fx0 in enumerate([0.32, 0.55, 0.78]):
        _person(dr, w * fx0, h * 0.62, 12, (28, 26, 32))
        dr.line([(w * fx0, h * 0.50), (w * fx0 + 6, h * 0.62)], fill=(40, 40, 40), width=2)
        dr.ellipse([w * fx0 + 3, h * 0.46, w * fx0 + 9, h * 0.52], fill=(40, 40, 40))
    # nameplate on the desk
    dr.rectangle([w * 0.42, h * 0.70, w * 0.62, h * 0.82], fill=(240, 230, 200),
                 outline=(120, 100, 60))
    dr.line([(w * 0.45, h * 0.76), (w * 0.59, h * 0.76)], fill=(90, 70, 40), width=1)


def _train(layer, dr, w, h, accent):
    _vg(dr, w, h, (190, 220, 235), (250, 238, 205))
    _soft(layer, w * 0.85, h * 0.20, 14, (255, 240, 180), 110)
    _mountains(dr, w, h, h * 0.62, [(0, w * 0.30, h * 0.18, (110, 130, 120)),
                                     (w * 0.62, w, h * 0.24, (130, 148, 132))])
    # station roofline
    dr.polygon([(0, h * 0.42), (w * 0.30, h * 0.30), (w * 0.70, h * 0.30),
                (w, h * 0.42)], fill=(52, 88, 64))
    for i in range(5):
        dr.rectangle([w * (0.08 + i * 0.20), h * 0.42, w * (0.10 + i * 0.20), h * 0.62],
                     fill=(70, 60, 50))
    # the armoured train: long green body, lit windows, roof, wheels
    ty = h * 0.62
    dr.rounded_rectangle([w * 0.06, ty, w * 0.94, ty + h * 0.26], radius=6,
                         fill=(26, 78, 52))
    dr.rectangle([w * 0.06, ty, w * 0.94, ty + 4], fill=(52, 120, 82))
    for i in range(7):
        x0 = w * (0.09 + i * 0.125)
        dr.rectangle([x0, ty + 6, x0 + w * 0.09, ty + h * 0.16],
                     fill=(255, 226, 140))
        dr.line([(x0, ty + 6), (x0, ty + h * 0.16)], fill=(20, 60, 40), width=1)
    dr.rectangle([w * 0.06, ty + h * 0.16, w * 0.94, ty + h * 0.20], fill=(200, 170, 60))
    for i in range(6):
        wx = w * (0.12 + i * 0.14)
        dr.ellipse([wx - 4, ty + h * 0.26 - 2, wx + 4, ty + h * 0.26 + 5],
                   fill=(30, 30, 34))
    # rails and sleepers
    dr.line([(0, h * 0.94), (w, h * 0.94)], fill=(70, 70, 76), width=2)
    for i in range(10):
        xx = i * w / 9
        dr.line([(xx, h * 0.90), (xx, h * 0.98)], fill=(90, 80, 66), width=2)
    _smoke(layer, w * 0.92, h * 0.18, 10, 90)


def _boat(layer, dr, w, h, accent):
    _vg(dr, w, h, (255, 170, 110), (120, 60, 110))
    _soft(layer, w * 0.80, h * 0.30, 16, (255, 220, 140), 120)
    # sea: layered waves
    dr.rectangle([0, h * 0.55, w, h], fill=(28, 68, 110))
    for i, (yy, col) in enumerate([(0.58, (40, 92, 140)), (0.72, (24, 60, 100)),
                                   (0.86, (18, 48, 86))]):
        pts = [(x, h * yy + 3 * math.sin(x / 14.0 + i)) for x in range(0, w + 1, 6)]
        pts += [(w, h), (0, h)]
        dr.polygon(pts, fill=col)
    # wooden boat with planks, mast, sail, people
    bx, by = w * 0.30, h * 0.52
    dr.polygon([(bx, by), (bx + w * 0.42, by), (bx + w * 0.36, by + h * 0.30),
                (bx + w * 0.06, by + h * 0.30)], fill=(120, 72, 28))
    for i in range(3):
        dr.line([(bx + 4, by + h * (0.08 + i * 0.08)),
                 (bx + w * 0.40, by + h * (0.08 + i * 0.08))], fill=(90, 52, 20), width=1)
    dr.line([(bx + w * 0.20, by), (bx + w * 0.20, by - h * 0.44)], fill=(80, 50, 16), width=3)
    dr.polygon([(bx + w * 0.20, by - h * 0.44), (bx + w * 0.38, by - h * 0.06),
                (bx + w * 0.20, by - h * 0.06)], fill=(250, 244, 224))
    for fx in [0.38, 0.48, 0.58]:
        _person(dr, w * fx, by + 2, 7, (30, 26, 30))
    # life ring floating nearby
    dr.ellipse([w * 0.82, h * 0.78, w * 0.82 + 12, h * 0.78 + 12],
               outline=(255, 120, 40), width=3)
    dr.ellipse([w * 0.82 + 4, h * 0.78 + 4, w * 0.82 + 8, h * 0.78 + 8],
               outline=(255, 120, 40), width=2)


def _rocket(layer, dr, w, h, accent):
    _vg(dr, w, h, (8, 12, 30), (24, 44, 84))
    for i in range(28):
        sx = (i * 37) % w
        sy = (i * 53) % int(h * 0.7)
        r = 1 if i % 4 else 2
        dr.ellipse([sx, sy, sx + r, sy + r], fill=(255, 255, 255))
    _soft(layer, w * 0.85, h * 0.18, 14, (255, 240, 190), 120)
    # Earth arc below with continents and clouds
    dr.ellipse([w * 0.05, h * 0.72, w * 0.95, h * 1.55], fill=(52, 110, 190))
    dr.ellipse([w * 0.20, h * 0.80, w * 0.42, h * 0.98], fill=(70, 160, 100))
    dr.ellipse([w * 0.58, h * 0.88, w * 0.78, h * 1.02], fill=(70, 160, 100))
    for cx0, cy0, cw in [(0.25, 0.78, 30), (0.55, 0.86, 40), (0.75, 0.80, 26)]:
        dr.arc([w * cx0 - cw / 2, h * cy0 - 4, w * cx0 + cw / 2, h * cy0 + 4],
               180, 360, fill=(255, 255, 255), width=2)
    dr.arc([w * 0.05, h * 0.72, w * 0.95, h * 1.55], 180, 360,
           fill=(140, 200, 255), width=2)
    # Europa Clipper: bus + two long solar panels + dish
    cx0, cy0 = w * 0.42, h * 0.38
    dr.rectangle([cx0 - 16, cy0 - 10, cx0 + 16, cy0 + 10], fill=(210, 215, 220),
                 outline=(120, 125, 135))
    dr.rectangle([cx0 - 16, cy0 - 10, cx0 - 8, cy0 + 10], fill=(160, 165, 175))
    for sgn in (-1, 1):
        x0 = cx0 + sgn * 16
        x1 = cx0 + sgn * (w * 0.22)
        dr.rectangle([min(x0, x1), cy0 - 7, max(x0, x1), cy0 + 7], fill=(30, 70, 150))
        for i in range(4):
            xx = x0 + sgn * i * (w * 0.22) / 4
            dr.line([(xx, cy0 - 7), (xx, cy0 + 7)], fill=(120, 170, 230), width=1)
    dr.ellipse([cx0 + 16, cy0 - 5, cx0 + 24, cy0 + 5], fill=(230, 230, 230))
    dr.line([(cx0, cy0 + 10), (cx0 - 8, cy0 + 20)], fill=(200, 200, 200), width=2)
    _soft(layer, cx0, cy0, 10, (160, 200, 255), 70)


def _tower(layer, dr, w, h, accent):
    _vg(dr, w, h, (14, 22, 48), (44, 54, 88))
    for i in range(22):
        sx = (i * 41) % w
        sy = (i * 29) % int(h * 0.4)
        dr.ellipse([sx, sy, sx + 1, sy + 1], fill=(255, 255, 255))
    _soft(layer, w * 0.78, h * 0.20, 12, (255, 220, 150), 90)
    # glass tower with lit windows, tapered top
    tx, tw = w * 0.38, w * 0.24
    dr.polygon([(tx, h), (tx, h * 0.18), (tx + tw * 0.2, h * 0.06),
                (tx + tw * 0.8, h * 0.06), (tx + tw, h * 0.18), (tx + tw, h)],
               fill=(52, 66, 96))
    _windows(dr, tx + 4, h * 0.14, tw - 8, h * 0.82, 5, 9, True,
             (255, 220, 120), (30, 38, 60))
    dr.polygon([(tx + tw * 0.2, h * 0.06), (tx + tw * 0.5, h * 0.0),
                (tx + tw * 0.8, h * 0.06)], fill=(90, 104, 136))
    # second tower, shorter, and city lights
    _building(dr, w * 0.68, h * 0.48, w * 0.16, h * 0.52, (40, 50, 74))
    dr.rectangle([0, h * 0.94, w, h], fill=(20, 24, 40))
    for i in range(8):
        dr.ellipse([w * (0.05 + i * 0.12) - 1, h * 0.96,
                    w * (0.05 + i * 0.12) + 1, h * 0.98], fill=(255, 220, 130))
    # debris trail: diagonal sparks falling from upper right
    for i in range(6):
        px = w * (0.82 - i * 0.045)
        py = h * (0.10 + i * 0.10)
        dr.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(255, 176, 32))
        dr.ellipse([px - 1, py - 1, px + 1, py + 1], fill=(255, 240, 180))
    dr.line([(w * 0.86, h * 0.06), (w * 0.60, h * 0.62)], fill=(255, 200, 100), width=1)


def _gavel(layer, dr, w, h, accent):
    _vg(dr, w, h, (244, 232, 210), (214, 188, 152))
    # courtroom columns
    for cx0 in [w * 0.08, w * 0.88]:
        dr.rectangle([cx0 - 6, 0, cx0 + 6, h * 0.72], fill=(240, 232, 214))
        dr.rectangle([cx0 - 9, 0, cx0 + 9, 4], fill=(200, 188, 160))
        dr.rectangle([cx0 - 9, h * 0.68, cx0 + 9, h * 0.72], fill=(200, 188, 160))
    # judge bench and seated silhouette
    dr.rectangle([w * 0.28, h * 0.52, w * 0.72, h], fill=(96, 62, 36))
    dr.rectangle([w * 0.28, h * 0.52, w * 0.72, h * 0.58], fill=(140, 96, 56))
    _person(dr, w * 0.50, h * 0.54, 13, (24, 22, 28))
    dr.rectangle([w * 0.44, h * 0.36, w * 0.56, h * 0.38], fill=(24, 22, 28))
    # scales of justice, left
    sx = w * 0.20
    dr.line([(sx, h * 0.62), (sx, h * 0.86)], fill=(180, 150, 60), width=2)
    dr.line([(sx - 12, h * 0.64), (sx + 12, h * 0.64)], fill=(180, 150, 60), width=2)
    for sgn in (-1, 1):
        dr.line([(sx + sgn * 12, h * 0.64), (sx + sgn * 10, h * 0.74)],
                fill=(180, 150, 60), width=1)
        dr.pieslice([sx + sgn * 10 - 6, h * 0.74, sx + sgn * 10 + 6, h * 0.80],
                    0, 180, fill=(200, 170, 80))
    dr.ellipse([sx - 3, h * 0.60, sx + 3, h * 0.64], fill=(200, 170, 80))
    # gavel and sound block on the bench, right
    gx, gy = w * 0.80, h * 0.78
    dr.ellipse([gx - 12, gy - 3, gx + 12, gy + 3], fill=(120, 82, 40))
    dr.rectangle([gx - 14, gy - 14, gx + 6, gy - 4], fill=(110, 72, 32))
    dr.rectangle([gx - 16, gy - 16, gx - 10, gy - 2], fill=(140, 96, 48))
    dr.rectangle([gx + 6, gy - 14, gx + 12, gy - 2], fill=(140, 96, 48))
    dr.line([(gx + 2, gy - 8), (gx + 20, gy + 8)], fill=(90, 58, 26), width=4)


def _waves(layer, dr, w, h, accent):
    _vg(dr, w, h, (150, 165, 175), (90, 105, 120))
    # rain streaks
    for i in range(14):
        xx = (i * 29) % w
        yy = (i * 17) % int(h * 0.5)
        dr.line([(xx, yy), (xx - 3, yy + 7)], fill=(220, 228, 235), width=1)
    _mountains(dr, w, h, h * 0.55, [(0, w * 0.34, h * 0.10, (96, 110, 124)),
                                     (w * 0.55, w, h * 0.16, (80, 94, 110))])
    # flooded valley river
    dr.rectangle([0, h * 0.55, w, h], fill=(52, 96, 130))
    pts = [(x, h * 0.62 + 3 * math.sin(x / 16.0)) for x in range(0, w + 1, 6)]
    pts += [(w, h), (0, h)]
    dr.polygon(pts, fill=(70, 124, 160))
    # half-submerged houses: roofs and upper walls above the water
    for hx, hw in [(0.10, 0.20), (0.42, 0.18), (0.72, 0.22)]:
        x0, x1 = w * hx, w * (hx + hw)
        dr.polygon([(x0, h * 0.62), ((x0 + x1) / 2, h * 0.48), (x1, h * 0.62)],
                   fill=(150, 60, 40))
        dr.rectangle([x0 + 3, h * 0.62, x1 - 3, h * 0.72], fill=(210, 196, 170))
        dr.rectangle([(x0 + x1) / 2 - 3, h * 0.64, (x0 + x1) / 2 + 3, h * 0.72],
                     fill=(60, 50, 44))
    # rescue boat with a person
    bx, by = w * 0.58, h * 0.78
    dr.polygon([(bx, by), (bx + 26, by), (bx + 21, by + 8), (bx + 5, by + 8)],
               fill=(200, 90, 40))
    _person(dr, bx + 13, by, 7, (30, 26, 30))
    dr.ellipse([bx + 30, by + 2, bx + 38, by + 10], outline=(255, 140, 50), width=2)


def _tents(layer, dr, w, h, accent):
    _vg(dr, w, h, (120, 126, 134), (70, 76, 88))
    _soft(layer, w * 0.80, h * 0.18, 14, (200, 200, 210), 80)
    for i in range(10):
        xx = (i * 37) % w
        yy = (i * 23) % int(h * 0.4)
        dr.line([(xx, yy), (xx - 2, yy + 6)], fill=(210, 216, 224), width=1)
    _mountains(dr, w, h, h * 0.52, [(0, w * 0.30, h * 0.14, (88, 96, 106)),
                                     (w * 0.65, w, h * 0.18, (76, 84, 96))])
    # muddy ground
    dr.rectangle([0, h * 0.52, w, h], fill=(128, 104, 78))
    dr.ellipse([w * 0.10, h * 0.88, w * 0.30, h * 0.94], fill=(90, 74, 56))
    dr.ellipse([w * 0.62, h * 0.90, w * 0.82, h * 0.95], fill=(90, 74, 56))
    # rows of tents, near row larger, far row smaller, two-tone shading
    for row, (ty, ts) in enumerate([(0.62, 1.0), (0.48, 0.62)]):
        for i in range(4 if row == 0 else 5):
            x0 = w * (0.04 + i * (0.24 if row == 0 else 0.19))
            tw2 = w * (0.20 if row == 0 else 0.13) * ts
            th2 = h * (0.34 if row == 0 else 0.22) * ts
            apex = (x0 + tw2 / 2, h * ty - th2)
            dr.polygon([(x0, h * ty), apex, (x0 + tw2, h * ty)],
                       fill=(245, 242, 230) if i % 2 == 0 else (222, 216, 200))
            dr.polygon([apex, (x0 + tw2, h * ty), (x0 + tw2 / 2 + 4, h * ty)],
                       fill=(200, 192, 172))
            dr.polygon([(x0 + tw2 / 2 - 4, h * ty), (x0 + tw2 / 2 + 4, h * ty),
                        (x0 + tw2 / 2 + 2, h * ty - th2 * 0.4),
                        (x0 + tw2 / 2 - 2, h * ty - th2 * 0.4)], fill=(70, 60, 52))


def _globe(layer, dr, w, h, accent):
    _vg(dr, w, h, (140, 190, 220), (240, 190, 120))
    _soft(layer, w * 0.86, h * 0.20, 18, (255, 220, 120), 120)
    # ocean with warm current arrows
    dr.rectangle([0, h * 0.55, w, h], fill=(40, 100, 170))
    for i, yy in enumerate([0.62, 0.76, 0.88]):
        dr.arc([w * 0.10, h * yy - 8, w * 0.55, h * yy + 8], 180, 360,
               fill=(255, 140, 60), width=2)
        dr.polygon([(w * 0.55, h * yy - 8), (w * 0.55, h * yy + 2),
                    (w * 0.55 + 8, h * yy - 3)], fill=(255, 140, 60))
    # globe with continents
    gx, gy, gr = w * 0.42, h * 0.42, 17
    dr.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], fill=(52, 110, 190))
    dr.ellipse([gx - gr + 3, gy - gr + 4, gx - 1, gy + 1], fill=(70, 170, 100))
    dr.ellipse([gx + 2, gy + 1, gx + gr - 2, gy + gr - 5], fill=(70, 170, 100))
    dr.arc([gx - gr, gy - gr, gx + gr, gy + gr], 200, 340, fill=(255, 255, 255), width=1)
    dr.arc([gx - gr, gy - gr, gx + gr, gy + gr], 20, 160, fill=(255, 150, 80), width=2)
    # thermometer on the right
    tx = w * 0.88
    dr.rounded_rectangle([tx - 4, h * 0.16, tx + 4, h * 0.70], radius=4, fill=(250, 250, 245))
    dr.ellipse([tx - 8, h * 0.64, tx + 8, h * 0.88], fill=(250, 250, 245))
    dr.rectangle([tx - 2, h * 0.34, tx + 2, h * 0.70], fill=(220, 60, 40))
    dr.ellipse([tx - 6, h * 0.66, tx + 6, h * 0.86], fill=(220, 60, 40))
    for i in range(3):
        yy = h * (0.26 + i * 0.12)
        dr.line([(tx + 4, yy), (tx + 9, yy)], fill=(90, 90, 90), width=1)


_FONT_B_CACHE = {}


def _font_b(size):
    if size not in _FONT_B_CACHE:
        from PIL import ImageFont
        _FONT_B_CACHE[size] = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", size)
    return _FONT_B_CACHE[size]


PAINTERS = {
    "burst": _burst, "thermo": _thermo, "dome": _dome, "bitcoin": _bitcoin,
    "chip": _chip, "train": _train, "boat": _boat, "rocket": _rocket,
    "tower": _tower, "gavel": _gavel, "waves": _waves, "tents": _tents,
    "globe": _globe,
}


def paint_scene(img, x, y, w, h, kind, accent):
    """Paint one detailed scene into the front page at (x, y, w, h)."""
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    dr = ImageDraw.Draw(layer)
    painter = PAINTERS.get(kind)
    if painter is None:
        dr.rounded_rectangle([0, 0, w - 1, h - 1], radius=min(24, h // 2),
                             fill=accent)
    else:
        painter(layer, dr, w, h, accent)
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        [0, 0, w - 1, h - 1], radius=min(24, h // 2), fill=255)
    img.paste(layer, (x, y), mask)
