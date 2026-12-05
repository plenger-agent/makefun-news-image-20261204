#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news front page (1024x1024 PNG).

Deterministic: no clock, no network, no randomness. Rendered at 2x and
downscaled, so repeated runs write byte-identical files.
Run:  python3 gen.py  -> writes entry.png beside this file.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

S = 2
W, H = 1024 * S, 1024 * S
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (247, 241, 226)
CARD = (255, 253, 245)
NAVY = (20, 33, 60)
RED = (165, 28, 28)
GOLD = (182, 136, 30)
INK = (27, 31, 39)
GREY = (94, 94, 90)
RULE = (178, 166, 138)
SKY = (148, 180, 206)
SEA = (36, 82, 122)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def F(path, size):
    return ImageFont.truetype(path, int(size * S))


def wrap(d, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def block(d, x, y, lines, fnt, fill, leading=None, align="left", max_w=None):
    lh = leading or int(fnt.size * 1.18)
    for ln in lines:
        w = d.textlength(ln, font=fnt)
        if align == "center":
            xx = x + (max_w - w) / 2
        elif align == "right":
            xx = x + max_w - w
        else:
            xx = x
        d.text((xx, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def rule(d, x0, x1, y, fill=RULE, w=2):
    d.line([(x0, y), (x1, y)], fill=fill, width=int(w * S))


def panel(d, x, y, w, h):
    d.rounded_rectangle([x, y, x + w, y + h], radius=6 * S,
                        fill=CARD, outline=(198, 186, 156), width=int(S))


def tag(d, x, y, label, num=None):
    """Red kicker label with an optional numbered disc."""
    if num is not None:
        r = 13 * S
        cx, cy = x + r, y + r
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED)
        f = F(SANS_B, 15)
        t = str(num)
        tw = d.textlength(t, font=f)
        d.text((cx - tw / 2, cy - 11 * S), t, font=f, fill=(255, 255, 255))
        x += 30 * S
    d.text((x, y + 2 * S), label, font=F(SANS_B, 13), fill=RED)
    return x


def flame(d, cx, cy, r):
    for rr, col in ((r, (255, 122, 26)), (r * 0.66, (255, 190, 60)),
                    (r * 0.38, (255, 236, 160))):
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=col)


def smoke(d, x, y, h, puffs):
    for px, py, pr in puffs:
        d.ellipse([x + px * h - pr * h, y + py * h - pr * h,
                   x + px * h + pr * h, y + py * h + pr * h], fill=(72, 72, 76))

# ---------------------------------------------------------------- scenes
def scene_hormuz(d, x, y, w, h):
    """Three tankers in the Strait of Hormuz: one mined and burning."""
    d.rectangle([x, y, x + w, y + h], fill=(216, 178, 122))           # dusk sky
    d.rectangle([x, y + h * 0.60, x + w, y + h], fill=SEA)            # sea
    d.ellipse([x + w * 0.04, y + h * 0.06, x + w * 0.20, y + h * 0.30],
              fill=(255, 214, 130))                                   # low sun
    # distant tanker (left) and mid tanker (right)
    for tx, twd, ty in ((0.06, 0.30, 0.50), (0.66, 0.28, 0.46)):
        hx, hy = x + w * tx, y + h * ty
        d.rectangle([hx, hy, hx + w * twd, hy + h * 0.14], fill=(40, 40, 46))
        d.rectangle([hx + w * 0.05, hy - h * 0.10, hx + w * 0.22, hy],
                    fill=(166, 30, 30))
    # burning tanker, centre
    hx, hy, hw = x + w * 0.36, y + h * 0.52, w * 0.30
    d.rectangle([hx, hy, hx + hw, hy + h * 0.15], fill=(30, 30, 34))
    d.rectangle([hx + hw * 0.55, hy - h * 0.16, hx + hw * 0.80, hy],
                fill=(240, 240, 235))
    flame(d, hx + hw * 0.30, hy - h * 0.10, h * 0.16)
    smoke(d, x, y, h, ((0.42, 0.12, 0.06), (0.48, 0.06, 0.07), (0.54, 0.11, 0.05)))
    # sea mine, spiked, foreground
    mx, my, mr = x + w * 0.84, y + h * 0.84, h * 0.05
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        d.line([(mx + math.cos(a) * mr, my + math.sin(a) * mr),
                (mx + math.cos(a) * mr * 2.1, my + math.sin(a) * mr * 2.1)],
               fill=(18, 18, 20), width=int(2 * S))
    d.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=(18, 18, 20))


def scene_kyiv(d, x, y, w, h):
    """Kyiv skyline at night under ballistic-missile streaks."""
    d.rectangle([x, y, x + w, y + h], fill=(34, 44, 72))              # night sky
    for sx, sy in ((0.12, 0.12), (0.30, 0.07), (0.55, 0.15), (0.78, 0.08),
                   (0.90, 0.18), (0.45, 0.05)):
        d.ellipse([x + w * sx, y + h * sy, x + w * sx + 3 * S, y + h * sy + 3 * S],
                  fill=(235, 235, 220))
    # missile streaks
    for mx, my, ln in ((0.20, 0.06, 0.16), (0.55, 0.02, 0.20), (0.82, 0.10, 0.12)):
        d.line([(x + w * mx, y + h * my),
                (x + w * (mx + ln * 0.5), y + h * (my + ln))],
               fill=(255, 200, 90), width=int(3 * S))
        d.ellipse([x + w * (mx + ln * 0.5) - 4 * S, y + h * (my + ln) - 4 * S,
                   x + w * (mx + ln * 0.5) + 4 * S, y + h * (my + ln) + 4 * S],
                  fill=(255, 236, 160))
    # skyline: domes and towers
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(24, 28, 40))
    for bx, bw, bh in ((0.05, 0.16, 0.30), (0.26, 0.12, 0.38), (0.44, 0.18, 0.26),
                       (0.66, 0.12, 0.34), (0.82, 0.14, 0.28)):
        d.rectangle([x + w * bx, y + h * (0.92 - bh), x + w * (bx + bw), y + h * 0.92],
                    fill=(58, 66, 92))
    # golden dome
    dx = x + w * 0.52
    d.ellipse([dx - w * 0.07, y + h * 0.48, dx + w * 0.07, y + h * 0.66],
              fill=(212, 164, 60))
    # impact flash on the right
    flame(d, x + w * 0.86, y + h * 0.80, h * 0.10)
    smoke(d, x, y, h, ((0.84, 0.55, 0.06), (0.89, 0.48, 0.07)))


def scene_papua(d, x, y, w, h):
    """Highland town at dusk: houses burning, mountains behind."""
    d.rectangle([x, y, x + w, y + h], fill=(206, 150, 108))           # smoky dusk
    # mountains
    for px, pw, ph, col in ((0.00, 0.55, 0.55, (104, 96, 110)),
                            (0.40, 0.62, 0.72, (78, 72, 88)),
                            (0.70, 0.42, 0.48, (116, 108, 120))):
        d.polygon([(x + w * px, y + h * 0.62),
                   (x + w * (px + pw / 2), y + h * (0.62 - ph * 0.55)),
                   (x + w * (px + pw), y + h * 0.62)], fill=col)
    # burning houses
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(88, 66, 52))
    for hx, hw in ((0.08, 0.22), (0.38, 0.24), (0.70, 0.22)):
        bx, by = x + w * hx, y + h * 0.72
        d.rectangle([bx, by, bx + w * hw, y + h * 0.94], fill=(52, 40, 34))
        d.polygon([(bx - w * 0.02, by), (bx + w * hw / 2, by - h * 0.10),
                   (bx + w * hw + w * 0.02, by)], fill=(120, 40, 36))
        flame(d, bx + w * hw / 2, by - h * 0.06, h * 0.07)
    smoke(d, x, y, h, ((0.18, 0.42, 0.06), (0.50, 0.36, 0.08), (0.80, 0.44, 0.06)))


def scene_sarov(d, x, y, w, h):
    """Research institute block with an atom emblem and a blast flash."""
    d.rectangle([x, y, x + w, y + h], fill=(176, 192, 208))           # cold sky
    # atom emblem in the sky
    ax, ay, ar = x + w * 0.74, y + h * 0.26, h * 0.20
    d.ellipse([ax - ar * 0.18, ay - ar * 0.18, ax + ar * 0.18, ay + ar * 0.18],
              fill=RED)
    for ang in (0, 60, 120):
        a = math.radians(ang)
        d.ellipse([ax - ar, ay - ar * 0.42, ax + ar, ay + ar * 0.42],
                  outline=NAVY, width=int(2 * S))
    # institute block
    bx, by, bw, bh = x + w * 0.10, y + h * 0.48, w * 0.80, h * 0.36
    d.rectangle([bx, by, bx + bw, by + bh], fill=(226, 220, 204))
    d.rectangle([bx, by, bx + bw, by + h * 0.06], fill=(120, 40, 40))
    for i in range(6):
        gx = bx + bw * (0.05 + i * 0.16)
        d.rectangle([gx, by + h * 0.11, gx + bw * 0.10, by + bh * 0.85],
                    fill=(146, 178, 205))
    # blast flash at the roof's left end
    flame(d, bx + bw * 0.14, by - h * 0.04, h * 0.11)
    smoke(d, x, y, h, ((0.16, 0.22, 0.06), (0.22, 0.16, 0.07)))


def scene_jobs(d, x, y, w, h):
    """A jobs chart falling below zero, with a red down arrow."""
    d.rectangle([x, y, x + w, y + h], fill=(232, 226, 200))
    # axes
    d.line([(x + w * 0.10, y + h * 0.16), (x + w * 0.10, y + h * 0.84)],
           fill=NAVY, width=int(2 * S))
    d.line([(x + w * 0.10, y + h * 0.50), (x + w * 0.92, y + h * 0.50)],
           fill=NAVY, width=int(2 * S))
    # bars: positive then a negative plunge
    vals = [0.30, 0.36, 0.28, 0.34, 0.22, -0.34]
    for i, v in enumerate(vals):
        bx = x + w * (0.16 + i * 0.125)
        bw = w * 0.085
        if v >= 0:
            d.rectangle([bx, y + h * (0.50 - v), bx + bw, y + h * 0.50],
                        fill=(70, 110, 140))
        else:
            d.rectangle([bx, y + h * 0.50, bx + bw, y + h * (0.50 - v)],
                        fill=RED)
    # down arrow over the last bar
    ax = x + w * 0.80
    d.line([(ax, y + h * 0.14), (ax, y + h * 0.44)], fill=RED, width=int(4 * S))
    d.polygon([(ax - w * 0.05, y + h * 0.36), (ax + w * 0.05, y + h * 0.36),
               (ax, y + h * 0.52)], fill=RED)
    f = F(SANS_B, 15)
    d.text((x + w * 0.10, y + h * 0.86), "NOV:  -6,000", font=f, fill=RED)


def scene_tsmc(d, x, y, w, h):
    """Chip fab: a wafer and a gold AI chip against a desert dusk."""
    d.rectangle([x, y, x + w, y + h], fill=(226, 190, 140))           # desert dusk
    d.ellipse([x + w * 0.74, y + h * 0.06, x + w * 0.94, y + h * 0.32],
              fill=(255, 222, 130))
    # fab building
    d.rectangle([x + w * 0.08, y + h * 0.58, x + w * 0.92, y + h * 0.92],
                fill=(238, 232, 214))
    d.rectangle([x + w * 0.08, y + h * 0.58, x + w * 0.92, y + h * 0.64],
                fill=(38, 84, 124))
    for i in range(5):
        gx = x + w * (0.12 + i * 0.17)
        d.rectangle([gx, y + h * 0.68, gx + w * 0.11, y + h * 0.88],
                    fill=(146, 178, 205))
    # wafer disc above the roof
    wx, wy, wr = x + w * 0.30, y + h * 0.34, h * 0.20
    d.ellipse([wx - wr, wy - wr, wx + wr, wy + wr], fill=(200, 208, 220),
              outline=(120, 128, 140), width=int(2 * S))
    d.ellipse([wx - wr * 0.55, wy - wr * 0.55, wx + wr * 0.55, wy + wr * 0.55],
              outline=(120, 128, 140), width=int(S))
    # gold chip
    cx, cy, cw, ch = x + w * 0.58, y + h * 0.16, w * 0.26, h * 0.34
    d.rounded_rectangle([cx, cy, cx + cw, cy + ch], radius=6 * S,
                        fill=(16, 24, 40), outline=GOLD, width=int(3 * S))
    d.rounded_rectangle([cx + cw * 0.30, cy + ch * 0.30, cx + cw * 0.70,
                         cy + ch * 0.70], radius=4 * S, fill=GOLD)
    f = F(SANS_B, 16)
    t = "AI"
    tw = d.textlength(t, font=f)
    d.text((cx + cw / 2 - tw / 2, cy + ch * 0.34), t, font=f, fill=(16, 24, 40))


def scene_davos(d, x, y, w, h):
    """Davos: snowy peaks, chalets and a row of flags."""
    d.rectangle([x, y, x + w, y + h], fill=(186, 208, 228))           # alpine sky
    for px, pw, ph, col in ((0.00, 0.55, 0.60, (120, 138, 162)),
                            (0.38, 0.62, 0.76, (92, 112, 140)),
                            (0.68, 0.45, 0.52, (134, 150, 172))):
        d.polygon([(x + w * px, y + h * 0.72),
                   (x + w * (px + pw / 2), y + h * (0.72 - ph * 0.62)),
                   (x + w * (px + pw), y + h * 0.72)], fill=col)
        d.polygon([(x + w * (px + pw / 2 - pw * 0.10), y + h * (0.72 - ph * 0.52)),
                   (x + w * (px + pw / 2), y + h * (0.72 - ph * 0.62)),
                   (x + w * (px + pw / 2 + pw * 0.10), y + h * (0.72 - ph * 0.52)),
                   (x + w * (px + pw / 2 + pw * 0.05), y + h * (0.72 - ph * 0.40)),
                   (x + w * (px + pw / 2 - pw * 0.05), y + h * (0.72 - ph * 0.40))],
                  fill=(246, 248, 250))
    # chalets
    d.rectangle([x, y + h * 0.72, x + w, y + h], fill=(244, 244, 238))
    for hx, hw in ((0.10, 0.26), (0.44, 0.26)):
        bx, by = x + w * hx, y + h * 0.78
        d.rectangle([bx, by, bx + w * hw, y + h * 0.96], fill=(150, 110, 70))
        d.polygon([(bx - w * 0.02, by), (bx + w * hw / 2, by - h * 0.08),
                   (bx + w * hw + w * 0.02, by)], fill=(120, 40, 36))
    # flags
    for i, col in enumerate(((0, 56, 184), (255, 204, 0), (200, 16, 46))):
        fx = x + w * (0.78 + i * 0.07)
        d.line([(fx, y + h * 0.62), (fx, y + h * 0.86)], fill=(60, 60, 60),
               width=int(2 * S))
        d.rectangle([fx, y + h * 0.62, fx + w * 0.055, y + h * 0.70], fill=col)


def scene_court(d, x, y, w, h):
    """Courthouse steps with columns and a gavel."""
    d.rectangle([x, y, x + w, y + h], fill=(198, 212, 230))
    d.ellipse([x + w * 0.72, y + h * 0.06, x + w * 0.94, y + h * 0.32],
              fill=(255, 226, 140))
    bx, by, bw, bh = x + w * 0.14, y + h * 0.40, w * 0.72, h * 0.38
    d.rectangle([bx, by, bx + bw, by + bh], fill=(234, 226, 202))
    d.polygon([(bx - w * 0.03, by), (bx + bw / 2, by - h * 0.14),
               (bx + bw + w * 0.03, by)], fill=(196, 184, 150))
    for i in range(5):
        cx = bx + bw * (0.10 + i * 0.20)
        d.rectangle([cx, by + h * 0.02, cx + w * 0.035, by + bh * 0.92],
                    fill=(250, 246, 232))
    d.rectangle([bx, by + bh, bx + bw, by + bh + h * 0.06], fill=(120, 110, 90))
    # gavel resting on the steps
    gx, gy = x + w * 0.50, y + h * 0.88
    d.rectangle([gx - w * 0.14, gy - h * 0.03, gx + w * 0.14, gy + h * 0.03],
                fill=(90, 60, 30))
    d.line([(gx, gy), (gx + w * 0.22, gy + h * 0.06)], fill=(90, 60, 30),
           width=int(3 * S))

# ---------------------------------------------------------------- layout
def hero(d, x, y, w, h, num, place, source, scene, headline, dek):
    panel(d, x, y, w, h)
    scene(d, x + 6 * S, y + 6 * S, w - 12 * S, int(h * 0.40))
    ty = y + int(h * 0.40) + 16 * S
    tag(d, x + 14 * S, ty, place, num)
    f = F(SANS, 11)
    sw = d.textlength(source, font=f)
    d.text((x + w - 14 * S - sw, ty + 2 * S), source, font=f, fill=GREY)
    ty += 30 * S
    hf = F(SERIF_B, 23)
    ty = block(d, x + 14 * S, ty, wrap(d, headline, hf, w - 28 * S)[:2], hf, NAVY)
    ty += 4 * S
    df = F(SANS, 14)
    block(d, x + 14 * S, ty, wrap(d, dek, df, w - 28 * S)[:3], df, INK)
    return y + h


def mid(d, x, y, w, h, num, place, source, scene, headline, dek):
    panel(d, x, y, w, h)
    scene(d, x + 6 * S, y + 6 * S, w - 12 * S, int(h * 0.38))
    ty = y + int(h * 0.38) + 14 * S
    tag(d, x + 12 * S, ty, place, num)
    f = F(SANS, 10)
    sw = d.textlength(source, font=f)
    d.text((x + w - 12 * S - sw, ty + 2 * S), source, font=f, fill=GREY)
    ty += 28 * S
    hf = F(SERIF_B, 19)
    ty = block(d, x + 12 * S, ty, wrap(d, headline, hf, w - 24 * S)[:2], hf, NAVY)
    ty += 3 * S
    df = F(SANS, 13)
    block(d, x + 12 * S, ty, wrap(d, dek, df, w - 24 * S)[:2], df, INK)
    return y + h


def small(d, x, y, w, h, num, place, scene, headline, dek):
    panel(d, x, y, w, h)
    sw = int(w * 0.30)
    scene(d, x + 5 * S, y + 5 * S, sw, h - 10 * S)
    tx = x + sw + 14 * S
    tw = w - sw - 26 * S
    tag(d, tx, y + 10 * S, place, num)
    ty = y + 38 * S
    hf = F(SERIF_B, 16)
    ty = block(d, tx, ty, wrap(d, headline, hf, tw)[:2], hf, NAVY)
    ty += 3 * S
    df = F(SANS, 12)
    block(d, tx, ty, wrap(d, dek, df, tw)[:2], df, INK)
    return y + h


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 26 * S
    CW = W - 2 * M

    # ---- top bar
    f = F(SANS_B, 13)
    d.text((M, 14 * S), "THE WORLD IN ONE DAY", font=f, fill=NAVY)
    r = "make.fun  ·  WORLD NEWS"
    tw = d.textlength(r, font=f)
    d.text((W - M - tw, 14 * S), r, font=f, fill=GREY)
    rule(d, M, W - M, 34 * S, NAVY, 3)

    # ---- masthead
    t = "FRIDAY 4 DECEMBER 2026"
    size = 58
    while True:
        f = F(SERIF_B, size)
        if d.textlength(t, font=f) <= CW or size <= 30:
            break
        size -= 2
    tw = d.textlength(t, font=f)
    d.text(((W - tw) / 2, 44 * S), t, font=f, fill=NAVY)
    f = F(SERIF, 19)
    deck = ("3 tankers mined in Hormuz  ·  62 killed in Papua riots  ·  "
            "Kyiv hit again  ·  US sheds 6,000 jobs")
    block(d, M, 116 * S, wrap(d, deck, f, CW), f, RED, align="center", max_w=CW)
    rule(d, M, W - M, 152 * S, NAVY, 3)
    rule(d, M, W - M, 157 * S, RULE, 1)

    # ---- stat strip
    stats = [("3", "tankers struck mines in the Strait of Hormuz"),
             ("62", "killed in riots in Indonesia's Papua region"),
             ("5", "killed in a blast at Russia's Sarov nuclear centre"),
             ("-6,000", "US jobs lost in November; jobless rate 4.0%"),
             ("$100bn", "more TSMC investment in the United States"),
             ("63", "Trump pardons and commutations")]
    y0, y1 = 166 * S, 228 * S
    cell = CW // 6
    for i, (num, lab) in enumerate(stats):
        x = M + i * cell
        if i:
            d.line([(x, y0 + 4 * S), (x, y1 - 4 * S)], fill=RULE, width=int(S))
        nf = F(SERIF_B, 26)
        nw = d.textlength(num, font=nf)
        d.text((x + (cell - nw) / 2, y0 + 2 * S), num, font=nf, fill=RED)
        lf = F(SANS, 11)
        block(d, x + 8 * S, y0 + 34 * S, wrap(d, lab, lf, cell - 16 * S)[:2],
              lf, INK, align="center", max_w=cell - 16 * S)
    rule(d, M, W - M, 234 * S, NAVY, 2)

    # ---- heroes
    y = 244 * S
    hw = 500 * S
    hero(d, M, y, hw, 254 * S, 1, "STRAIT OF HORMUZ · WAR", "AP · REUTERS",
         scene_hormuz, "THREE TANKERS MINED IN THE STRAIT OF HORMUZ",
         "Iran's Revolutionary Guard says three oil tankers struck naval "
         "mines on Friday; two more turned back. The claim could not be "
         "independently verified.")
    hero(d, M + hw + 20 * S, y, CW - hw - 20 * S, 254 * S, 2,
         "KYIV · UKRAINE", "REUTERS · AFP", scene_kyiv,
         "KYIV HIT AGAIN — BALLISTIC MISSILES",
         "Russia bombed the capital a third day running, with a fresh "
         "ballistic-missile attack on Friday evening. France called an "
         "emergency UN Security Council meeting.")
    y += 254 * S + 12 * S

    # ---- mid row
    mw = 314 * S
    mid(d, M, y, mw, 208 * S, 3, "PAPUA · INDONESIA", "REUTERS · AP", scene_papua,
        "62 KILLED IN PAPUA RIOTS",
        "Police say 62 died and 69 were hurt; 11,111 fled. A hoax about a "
        "dormitory arson set off the unrest.")
    mid(d, M + mw + 15 * S, y, mw, 208 * S, 4, "SAROV · RUSSIA", "AP · BBC",
        scene_sarov, "BLAST KILLS 5 AT NUCLEAR CENTRE",
        "An explosion at Russia's main nuclear research centre in Sarov "
        "killed five; officials say no radiation leaked.")
    mid(d, M + 2 * (mw + 15 * S), y, mw, 208 * S, 5, "US JOBS", "BBC · REUTERS",
        scene_jobs, "US SHEDS 6,000 JOBS IN NOVEMBER",
        "Employers unexpectedly cut jobs; unemployment dipped to 4.0% "
        "days before the Fed's rate decision.")
    y += 208 * S + 12 * S

    # ---- small row
    small(d, M, y, mw, 124 * S, 6, "ARIZONA · CHIPS", scene_tsmc,
          "TSMC INVESTS $100BN MORE",
          "On top of $265bn already planned, CEO C.C. Wei says.")
    small(d, M + mw + 15 * S, y, mw, 124 * S, 7, "DAVOS · ECONOMY", scene_davos,
          "LAGARDE ELECTED WEF CHAIR",
          "Outgoing ECB chief elected chair after Klaus Schwab.")
    small(d, M + 2 * (mw + 15 * S), y, mw, 124 * S, 8, "WASHINGTON · COURTS",
          scene_court, "BOLTON JAILED FOR SIX MONTHS",
          "Ex-Trump adviser sentenced for mishandling classified material.")
    y += 124 * S + 12 * S

    # ---- briefs
    rule(d, M, W - M, y, NAVY, 2)
    f = F(SANS_B, 13)
    d.text((M, y + 6 * S), "MORE FROM THE DAY", font=f, fill=NAVY)
    briefs = [
        ("G20 SUMMIT", "Putin to skip Florida summit; Lavrov to lead Russia."),
        ("MARKETS", "Bitcoin hits a two-year low, nearing $50,000."),
        ("LEBANON", "Hezbollah calls a 'day of rage' over the arms plan."),
        ("BRUSSELS", "EU duties of up to 24% on China tyres and paper."),
        ("ECONOMY", "OECD lifts 2026 global growth forecast to 3.2%."),
        ("AFRICA", "Somalia cholera hits a yearly high: 2,500 in a week."),
        ("OMAHA", "Warren Buffett buried in a small private ceremony."),
        ("LONDON", "FTSE 100 breaks 11,000 points for the first time."),
    ]
    bf = F(SANS_B, 12)
    tf = F(SANS, 12)
    by = y + 26 * S
    colw = CW // 2
    for i, (k, t) in enumerate(briefs):
        cx = M + (i // 4) * colw
        cy = by + (i % 4) * 20 * S
        d.text((cx, cy), "• " + k + " — ", font=bf, fill=RED)
        kw = d.textlength("• " + k + " — ", font=bf)
        d.text((cx + kw, cy), t, font=tf, fill=INK)
    y = by + 4 * 20 * S + 8 * S

    # ---- footer
    rule(d, M, W - M, y, RULE, 1)
    f = F(SANS_B, 12)
    d.text((M, y + 8 * S), "DATE CHECK", font=f, fill=RED)
    f = F(SANS, 12)
    d.text((M + 92 * S, y + 8 * S),
           "Every story above was reported on Friday 4 December 2026.",
           font=f, fill=INK)
    f = F(SANS, 11)
    src = "Sources: Reuters · AP · BBC · Al Jazeera · CNBC · Xinhua. Figures as reported; nothing speculative shown as fact."
    sw = d.textlength(src, font=f)
    d.text((W - M - sw, y + 26 * S), src, font=f, fill=GREY)

    img = img.resize((1024, 1024), Image.LANCZOS)
    img.save(OUT, optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
