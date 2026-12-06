#!/usr/bin/env python3
"""THE WORLD TODAY - Saturday 5 December 2026.
Draws entry.png (1024x1024, <1 MiB) from scratch with Pillow.
Every scene is drawn with shapes in code: no photos, no downloaded art.
Run: python3 draw.py  (writes entry.png next to this file)
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (246, 241, 229)
PAPER = (252, 249, 240)
INK = (22, 22, 22)
RED = (176, 30, 36)
NAVY = (27, 58, 107)
GOLD = (201, 162, 39)
GREY = (90, 86, 76)
LIGHT = (214, 206, 188)

FDIR = "/usr/share/fonts/truetype/dejavu/"
def font(name, size):
    return ImageFont.truetype(FDIR + name, size)

SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

def wrap(text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def para(x, y, text, fnt, maxw, leading, color=INK, max_lines=None):
    lines = wrap(text, fnt, maxw)
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y

def hline(y, color=INK, width=2, x0=16, x1=1008):
    d.line([(x0, y), (x1, y)], fill=color, width=width)

# ---------- top red bar ----------
d.rectangle([0, 0, W, 8], fill=RED)

# ---------- masthead ----------
d.text((W // 2, 14), "THE WORLD TODAY", font=SERIF_B(58), fill=INK,
       anchor="ma")
d.text((W // 2, 82), "SATURDAY,  5  DECEMBER  2026", font=SANS_B(23),
       fill=NAVY, anchor="ma")
hline(112, INK, 2)
d.text((16, 118), "THE WORLD'S NEWS IN ONE PAGE  \u00b7  44 STORIES, ALL 5 DECEMBER 2026",
       font=SANS_B(11), fill=INK)
d.text((1008, 118), "WORLD SOIL DAY", font=SANS_B(11), fill=RED, anchor="ra")
hline(136, INK, 1)

# ---------- lead story: Havana ----------
LX, LY, LW, LH = 16, 144, 992, 100
d.rectangle([LX, LY, LX + LW, LY + LH], outline=INK, width=2, fill=PAPER)
# scene: sky, sea, capitol dome, plane, leaflets
sx, sy, sw, sh = LX + 2, LY + 2, 296, LH - 4
d.rectangle([sx, sy, sx + sw, sy + sh], fill=(158, 198, 232))
d.rectangle([sx, sy + 74, sx + sw, sy + sh], fill=(96, 140, 120))  # sea
d.ellipse([sx + 252, sy + 8, sx + 272, sy + 28], fill=(250, 214, 90))  # sun
# capitol dome
d.rectangle([sx + 18, sy + 52, sx + 118, sy + 74], fill=(232, 224, 200))
d.rectangle([sx + 44, sy + 44, sx + 92, sy + 54], fill=(214, 178, 90))
d.pieslice([sx + 48, sy + 24, sx + 88, sy + 56], 180, 360, fill=(214, 178, 90))
for cx in (30, 52, 74, 96):
    d.rectangle([sx + cx, sy + 58, sx + cx + 6, sy + 74], fill=(120, 110, 88))
# skyline blocks
for bx, bh in ((140, 26), (168, 38), (198, 20), (224, 32)):
    d.rectangle([sx + bx, sy + 74 - bh, sx + bx + 22, sy + 74], fill=(70, 80, 96))
# plane + leaflets
d.polygon([(sx + 150, sy + 34), (sx + 200, sy + 28), (sx + 212, sy + 34),
           (sx + 200, sy + 40), (sx + 150, sy + 40)], fill=(245, 245, 245))
d.polygon([(sx + 168, sy + 28), (sx + 176, sy + 16), (sx + 184, sy + 28)],
          fill=(200, 40, 40))
d.polygon([(sx + 150, sy + 34), (sx + 142, sy + 26), (sx + 146, sy + 40)],
          fill=(220, 220, 220))
for fx, fy in ((170, 48), (182, 56), (194, 50), (176, 64)):
    d.rectangle([sx + fx, sy + fy, sx + fx + 6, sy + fy + 8], fill=(255, 255, 255),
                outline=(150, 150, 150))
tx = LX + 312
d.text((tx, LY + 8), "MYSTERY PLANE DROPS LEAFLETS OVER HAVANA",
       font=SANS_B(20), fill=INK)
para(tx, LY + 36,
     "A Canadian pilot flew a tiny ultralight over Havana scattering leaflets "
     "calling for free elections \u2014 and packets of beef jerky. A Cuban jet "
     "scrambled after him; he crash-landed back in the Florida Keys and was "
     "freed without charge.  SOURCE: REUTERS / AP",
     SANS(12), 668, 16, max_lines=4)

# ---------- scene painters (each draws inside box x,y,w,h) ----------
def scene_kyiv(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 32, 58))
    d.ellipse([x + w - 26, y + 8, x + w - 8, y + 26], fill=(235, 225, 190))
    for bx, bw, bh in ((6, 22, 52), (32, 18, 70), (54, 24, 44), (82, 16, 60)):
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(12, 16, 30))
        for wy in range(y + h - bh + 6, y + h - 4, 12):
            d.rectangle([x + bx + 5, wy, x + bx + 10, wy + 5], fill=(250, 200, 90))
    # explosion + streaks
    cx, cy = x + 52, y + 26
    for ang in range(0, 360, 45):
        import math
        ex = cx + 14 * math.cos(math.radians(ang))
        ey = cy + 14 * math.sin(math.radians(ang))
        d.line([(cx, cy), (ex, ey)], fill=(255, 150, 40), width=3)
    d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=(255, 190, 60))
    d.line([(x + 8, y + 12), (x + 40, y + 34)], fill=(255, 220, 120), width=2)
    d.line([(x + 70, y + 8), (x + 88, y + 30)], fill=(255, 220, 120), width=2)

def scene_rekodiq(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 206, 150))
    d.ellipse([x + w - 28, y + 8, x + w - 10, y + 26], fill=(250, 200, 80))
    d.polygon([(x, y + h), (x + 34, y + 34), (x + 68, y + h)], fill=(176, 138, 92))
    d.polygon([(x + 56, y + h), (x + 92, y + 48), (x + 108, y + h)], fill=(150, 112, 70))
    # mine headframe
    d.line([(x + 18, y + h), (x + 26, y + 30)], fill=(60, 48, 36), width=3)
    d.line([(x + 42, y + h), (x + 34, y + 30)], fill=(60, 48, 36), width=3)
    d.line([(x + 22, y + 52), (x + 38, y + 52)], fill=(60, 48, 36), width=3)
    d.line([(x + 20, y + 72), (x + 40, y + 72)], fill=(60, 48, 36), width=3)
    d.rectangle([x + 24, y + 22, x + 36, y + 32], fill=(90, 70, 50))
    d.rectangle([x + 66, y + h - 22, x + 104, y + h - 8], fill=(120, 96, 66))
    d.polygon([(x + 66, y + h - 22), (x + 85, y + h - 34), (x + 104, y + h - 22)],
              fill=(90, 70, 50))

def scene_forthood(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(186, 214, 235))
    d.rectangle([x, y + h - 22, x + w, y + h], fill=(110, 140, 96))
    d.rectangle([x + 14, y + 10, x + 18, y + h - 22], fill=(90, 80, 70))
    # flag
    for i in range(7):
        col = (178, 34, 52) if i % 2 == 0 else (245, 245, 245)
        d.rectangle([x + 18, y + 12 + i * 6, x + 62, y + 18 + i * 6], fill=col)
    d.rectangle([x + 18, y + 12, x + 38, y + 30], fill=(30, 50, 110))
    for sx in (23, 29, 35):
        for sy in (16, 22, 27):
            d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=(255, 255, 255))
    # gate blocks
    d.rectangle([x + 68, y + h - 52, x + 82, y + h - 22], fill=(150, 140, 120))
    d.rectangle([x + 86, y + h - 44, x + 100, y + h - 22], fill=(170, 160, 140))
    d.text((x + 68, y + h - 20), "", font=SANS(8))

def scene_bitcoin(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 24, 44))
    # chart line falling
    pts = [(x + 8, y + 22), (x + 28, y + 18), (x + 48, y + 30), (x + 66, y + 44),
           (x + 86, y + 66), (x + 100, y + 88)]
    d.line(pts, fill=(90, 200, 120), width=2)
    d.ellipse([x + 30, y + 34, x + 92, y + 96], fill=(247, 147, 26))
    d.ellipse([x + 36, y + 40, x + 86, y + 90], outline=(255, 255, 255), width=2)
    d.text((x + 50, y + 48), "B", font=SANS_B(34), fill=(255, 255, 255))
    # red down arrow, bottom right corner
    d.polygon([(x + 92, y + 96), (x + 100, y + 96), (x + 100, y + 112),
               (x + 106, y + 112), (x + 96, y + 126), (x + 86, y + 112),
               (x + 92, y + 112)], fill=(220, 60, 60))

def scene_f16(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(140, 190, 225))
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(36, 90, 140))
    d.ellipse([x + w - 26, y + 8, x + w - 8, y + 26], fill=(250, 214, 90))
    # jet in profile
    d.polygon([(x + 12, y + 36), (x + 84, y + 30), (x + 98, y + 36),
               (x + 84, y + 42), (x + 12, y + 40)], fill=(70, 80, 96))
    d.polygon([(x + 48, y + 30), (x + 58, y + 16), (x + 66, y + 30)], fill=(56, 66, 82))
    d.polygon([(x + 48, y + 42), (x + 58, y + 54), (x + 66, y + 42)], fill=(56, 66, 82))
    d.polygon([(x + 12, y + 36), (x + 4, y + 30), (x + 8, y + 42)], fill=(56, 66, 82))
    d.ellipse([x + 78, y + 32, x + 90, y + 40], fill=(200, 220, 240))
    # drone boat
    d.polygon([(x + 34, y + h - 22), (x + 74, y + h - 22), (x + 68, y + h - 10),
               (x + 40, y + h - 10)], fill=(240, 240, 240))
    d.line([(x + 54, y + h - 22), (x + 54, y + h - 34)], fill=(60, 60, 60), width=2)
    d.ellipse([x + 52, y + h - 38, x + 56, y + h - 34], fill=(220, 60, 60))

def scene_fujian(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(120, 118, 110))
    d.pieslice([x + 14, y + 14, x + w - 14, y + h + 30], 180, 360, fill=(30, 28, 26))
    d.ellipse([x + 38, y + 46, x + 70, y + 78], fill=(255, 140, 30))
    d.ellipse([x + 46, y + 56, x + 62, y + 72], fill=(255, 210, 80))
    # smoke
    for sx, sy, r in ((24, 22, 9), (38, 14, 11), (72, 16, 10), (86, 26, 8)):
        d.ellipse([x + sx - r, y + sy - r, x + sx + r, y + sy + r], fill=(200, 198, 192))
    # bus
    d.rectangle([x + 16, y + h - 30, x + 92, y + h - 10], fill=(40, 90, 140))
    for wx in range(22, 88, 12):
        d.rectangle([x + wx, y + h - 26, x + wx + 7, y + h - 19], fill=(190, 220, 240))
    d.ellipse([x + 24, y + h - 10, x + 32, y + h - 2], fill=(20, 20, 20))
    d.ellipse([x + 76, y + h - 10, x + 84, y + h - 2], fill=(20, 20, 20))

def scene_tianwen(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(10, 12, 28))
    for sx, sy in ((10, 12), (30, 30), (88, 14), (96, 52), (14, 60), (60, 8), (78, 84)):
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=(255, 255, 255))
    # asteroid
    d.polygon([(x + 58, y + 56), (x + 78, y + 48), (x + 96, y + 62), (x + 92, y + 84),
               (x + 72, y + 92), (x + 58, y + 78)], fill=(150, 142, 128))
    d.ellipse([x + 68, y + 62, x + 76, y + 70], fill=(120, 112, 100))
    # spacecraft
    d.rectangle([x + 14, y + 30, x + 42, y + 52], fill=(212, 175, 55))
    d.rectangle([x + 2, y + 36, x + 14, y + 46], fill=(40, 90, 180))
    d.rectangle([x + 42, y + 36, x + 54, y + 46], fill=(40, 90, 180))
    d.line([(x + 42, y + 44), (x + 58, y + 56)], fill=(220, 220, 220), width=2)
    d.ellipse([x + 24, y + 38, x + 32, y + 46], fill=(240, 240, 240))

def scene_bolton(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(228, 222, 208))
    d.polygon([(x + 10, y + 34), (x + 54, y + 10), (x + 98, y + 34)], fill=(120, 110, 92))
    d.ellipse([x + 48, y + 20, x + 60, y + 32], fill=(176, 150, 90))
    for cx in (18, 38, 58, 78):
        d.rectangle([x + cx, y + 36, x + cx + 8, y + h - 22], fill=(250, 248, 240),
                    outline=(120, 110, 92))
    d.rectangle([x + 8, y + h - 22, x + 100, y + h - 14], fill=(150, 140, 120))
    d.rectangle([x + 8, y + h - 14, x + 100, y + h - 6], fill=(130, 120, 100))

def scene_king(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(22, 28, 64))
    # crown
    d.polygon([(x + 18, y + 74), (x + 18, y + 38), (x + 32, y + 54), (x + 46, y + 26),
               (x + 54, y + 48), (x + 62, y + 26), (x + 76, y + 54), (x + 90, y + 38),
               (x + 90, y + 74)], fill=(212, 175, 55))
    for cx, cy in ((18, 38), (46, 26), (62, 26), (90, 38)):
        d.ellipse([x + cx - 4, y + cy - 4, x + cx + 4, y + cy + 4], fill=(240, 240, 240))
    d.rectangle([x + 18, y + 74, x + 90, y + 84], fill=(176, 30, 36))
    for jx in (30, 54, 78):
        d.ellipse([x + jx - 4, y + 76, x + jx + 4, y + 84], fill=(240, 240, 240))
    d.ellipse([x + 42, y + 92, x + 66, y + 100], fill=(212, 175, 55))

def scene_jobs(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(210, 222, 232))
    d.rectangle([x, y + h - 34, x + w, y + h], fill=(120, 128, 120))
    # factory
    d.rectangle([x + 10, y + h - 62, x + 58, y + h - 34], fill=(90, 96, 104))
    d.rectangle([x + 62, y + h - 76, x + 70, y + h - 34], fill=(90, 96, 104))
    d.rectangle([x + 76, y + h - 70, x + 84, y + h - 34], fill=(90, 96, 104))
    d.polygon([(x + 10, y + h - 62), (x + 34, y + h - 78), (x + 58, y + h - 62)],
              fill=(70, 76, 84))
    for wx in range(16, 54, 12):
        d.rectangle([x + wx, y + h - 54, x + wx + 6, y + h - 44], fill=(250, 220, 120))
    # red down arrow
    d.polygon([(x + 84, y + 12), (x + 100, y + 12), (x + 100, y + 34), (x + 108, y + 34),
               (x + 92, y + 54), (x + 76, y + 34), (x + 84, y + 34)], fill=(200, 40, 40))

def scene_chess(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 228, 200))
    sq = 12
    ox, oy = x + 6, y + 8
    for r in range(8):
        for c in range(8):
            col = (60, 48, 36) if (r + c) % 2 else (245, 240, 225)
            d.rectangle([ox + c * sq, oy + r * sq, ox + (c + 1) * sq, oy + (r + 1) * sq],
                        fill=col)
    # white king + black queen
    d.ellipse([ox + 2 * sq + 1, oy + 1 * sq + 1, ox + 3 * sq - 1, oy + 2 * sq - 1],
              fill=(255, 255, 255), outline=(40, 40, 40))
    d.ellipse([ox + 5 * sq + 1, oy + 5 * sq + 1, ox + 6 * sq - 1, oy + 6 * sq - 1],
              fill=(20, 20, 20), outline=(200, 200, 200))
    d.ellipse([ox + 3 * sq + 2, oy + 4 * sq + 2, ox + 4 * sq - 2, oy + 5 * sq - 2],
              fill=(255, 255, 255), outline=(40, 40, 40))

# ---------- main cards ----------
# (title, body, source, scene)
CARDS = [
    ("MISSILES HIT KYIV AND A KEY DAM",
     "Overnight Russian strikes kill at least 12 across Ukraine; 2 dead and 17 "
     "hurt in Kyiv as ballistic missiles hit homes and the Kaniv dam is targeted.",
     "REUTERS", scene_kyiv),
    ("SIEGE ENDS AT REKO DIQ MINE",
     "Gunmen storm a copper-gold mine in Pakistan; 8 hostages are killed \u2014 1 "
     "Australian, 2 South Africans, 5 Pakistanis \u2014 before troops kill all 7 attackers.",
     "AP", scene_rekodiq),
    ("FORT HOOD SHOOTER EXECUTED",
     "Nidal Hasan dies by firing squad at 1:17 p.m., the first US military "
     "execution since 1961 \u2014 and the first by firing squad since World War II.",
     "AP", scene_forthood),
    ("BITCOIN SLIDES UNDER $50,000",
     "Bitcoin falls below $50,000 for the first time since 2024 as AI-driven "
     "encryption fears shake crypto markets; down over 60% from its peak.",
     "WSJ", scene_bitcoin),
    ("F-16 DOWN NEAR HORMUZ",
     "A US fighter goes down by the Strait of Hormuz; the pilot ejects and a "
     "drone boat pulls him from the sea. The cause is still under investigation.",
     "WSJ", scene_f16),
    ("26 DIE IN TUNNEL FIRE",
     "A truck tyre catches fire in a Fujian expressway tunnel; smoke traps a bus "
     "behind it. 22 die at the scene, 4 more in hospital.",
     "XINHUA", scene_fujian),
    ("CHINA SAMPLES AN ASTEROID",
     "Tianwen-2 touches asteroid Kamo'oalewa and scoops up rock, making China "
     "the third nation to sample an asteroid. Samples return in 2027.",
     "CNSA", scene_tianwen),
    ("BOLTON JAILED FOR 6 MONTHS",
     "Ex-Trump adviser John Bolton is sentenced to six months in prison for "
     "mishandling classified notes; he also pays a $2.25m fine.",
     "WSJ", scene_bolton),
    ("KING CHARLES SETS AI RULES",
     "Charles III and tech chiefs unveil 10 \u201cDumfries House\u201d principles for "
     "AI: safe, honest, human-controlled. \u201cWe have little time to lose.\u201d",
     "REUTERS", scene_king),
    ("US SHEDS JOBS IN NOVEMBER",
     "Payrolls fall 6,000 against hopes of a 90,000 rise, but unemployment dips "
     "to 4.0%, its lowest since January 2025.",
     "REUTERS", scene_jobs),
    ("GUKESH HELD TO DRAW IN GAME 9",
     "Gukesh and Sindarov draw in 41 moves after a wild game; the Uzbek keeps "
     "a two-point lead with five games left.",
     "CHESS.COM", scene_chess),
]

GX, GY = 16, 252
CW, CH, GAP = 326, 136, 7
for i, (title, body, src, scene) in enumerate(CARDS):
    r, c = divmod(i, 3)
    x = GX + c * (CW + GAP)
    y = GY + r * (CH + GAP)
    d.rectangle([x, y, x + CW, y + CH], outline=INK, width=1, fill=PAPER)
    scene(x + 1, y + 1, 106, CH - 2)
    d.line([(x + 107, y), (x + 107, y + CH)], fill=LIGHT, width=1)
    tx = x + 114
    tlines = wrap(title, SANS_B(13), CW - 122)
    ty = y + 6
    for ln in tlines[:2]:
        d.text((tx, ty), ln, font=SANS_B(13), fill=INK)
        ty += 16
    by = ty + 2
    blines = wrap(body, SANS(10), CW - 122)
    for ln in blines[:4]:
        d.text((tx, by), ln, font=SANS(10), fill=INK)
        by += 13
    d.text((tx, y + CH - 15), "SOURCE: " + src, font=SANS_B(8), fill=RED)

# ---------- locator map (12th cell) ----------
mx = GX + 2 * (CW + GAP)
my = GY + 3 * (CH + GAP)
d.rectangle([mx, my, mx + CW, my + CH], outline=INK, width=1, fill=(222, 234, 222))
d.text((mx + 8, my + 5), "WHERE IT HAPPENED", font=SANS_B(11), fill=NAVY)
# rough continents
d.polygon([(mx + 18, my + 34), (mx + 52, my + 28), (mx + 74, my + 40),
           (mx + 66, my + 62), (mx + 40, my + 66), (mx + 22, my + 52)],
          fill=(168, 196, 150))  # N America
d.polygon([(mx + 52, my + 72), (mx + 70, my + 70), (mx + 76, my + 92),
           (mx + 62, my + 108), (mx + 52, my + 90)], fill=(168, 196, 150))  # S America
d.polygon([(mx + 150, my + 30), (mx + 176, my + 26), (mx + 188, my + 40),
           (mx + 178, my + 56), (mx + 156, my + 52)], fill=(168, 196, 150))  # Europe
d.polygon([(mx + 158, my + 60), (mx + 182, my + 58), (mx + 192, my + 78),
           (mx + 182, my + 100), (mx + 164, my + 92)], fill=(168, 196, 150))  # Africa
d.polygon([(mx + 196, my + 28), (mx + 250, my + 24), (mx + 292, my + 36),
           (mx + 300, my + 62), (mx + 262, my + 74), (mx + 214, my + 66),
           (mx + 196, my + 48)], fill=(168, 196, 150))  # Asia
d.polygon([(mx + 268, my + 92), (mx + 292, my + 90), (mx + 298, my + 104),
           (mx + 278, my + 110)], fill=(168, 196, 150))  # Australia
dots = [("Havana", 46, 52), ("Kyiv", 172, 38), ("London", 158, 32),
        ("Fort Hood", 34, 48), ("Fujian", 272, 52), ("Reko Diq", 226, 52),
        ("Banjul", 158, 72), ("Geneva", 166, 44), ("Abu Dhabi", 214, 58)]
for name, dx, dy in dots:
    d.ellipse([mx + dx - 3, my + dy - 3, mx + dx + 3, my + dy + 3],
              fill=RED, outline=(255, 255, 255))
d.text((mx + 8, my + CH - 14),
       "Havana \u00b7 Kyiv \u00b7 London \u00b7 Fort Hood \u00b7 Fujian \u00b7 Reko Diq \u00b7 Banjul",
       font=SANS(8), fill=GREY)

# ---------- UTC strip ----------
UY = GY + 4 * CH + 3 * GAP + 8
d.rectangle([16, UY, 1008, UY + 26], fill=NAVY)
d.text((24, UY + 6), "THE DAY IN UTC", font=SANS_B(11), fill=(250, 214, 90))
utc_text = ("01:45 Kyiv strikes  \u00b7  03:59 Tianwen-2 samples  \u00b7  "
            "08:00 Gambia polls open  \u00b7  ~13:00 Hadjar F1 pole  \u00b7  "
            "~16:00 Reko Diq ends  \u00b7  17:00 Gambia polls close  \u00b7  "
            "19:17 Fort Hood execution")
for _size in (10, 9, 8):
    _f = SANS(_size)
    if d.textlength(utc_text, font=_f) <= 1008 - 150 - 16:
        break
d.text((150, UY + 7), utc_text, font=_f, fill=(255, 255, 255))

# ---------- DATE CHECK strip ----------
DY = UY + 32
d.text((16, DY),
       "DATE CHECK \u2014 Every story happened or was first reported on 5 Dec 2026. "
       "Friday stories appear only where first reported in Asia\u2013Pacific on 5 Dec.",
       font=SANS_B(10), fill=RED)

# ---------- ALSO ON 5 DECEMBER ----------
AY = DY + 22
d.text((16, AY), "ALSO ON 5 DECEMBER", font=SANS_B(13), fill=RED)
hline(AY + 18, INK, 1)
ALSO = [
    "Google, Mozilla ditch P-256 after NSA warning",
    "Nvidia misses SEC filing deadline; cites \u201cmaterial weaknesses\u201d",
    "Hadjar takes first F1 pole in Abu Dhabi, 1:23.956",
    "Marchand smashes 400m medley world record, 3:52.23",
    "Douglass breaks 50m freestyle world record twice",
    "Gambia votes; Barrow seeks 3rd term, Touray first woman",
    "Gunmen kill 50+ in Nigeria\u2019s Plateau villages",
    "Boat sinks off Tunisia: 23 migrants dead, 4 children",
    "Papua unrest toll now 64; 11 named suspects",
    "Trump names Mike Waltz press secretary from Jan 1",
    "Trump pardons Billie Holiday, 67 years after her death",
    "MI6 chief warns of \u201cpotentially catastrophic\u201d AI risks",
    "Seoul court cuts Yoon\u2019s sentence to 23 years",
    "Iran says five tankers hit near Hormuz \u2014 claim unverified",
    "Saudi Arabia vows military response against Houthis",
    "Gaza camps flooded; meningitis outbreak 4x bigger",
    "Ebola cases pass 12,500; 6,166 dead, Africa CDC says",
    "Russia summons British and French envoys",
    "EU, NATO, Ukraine urge Russia to set a talks date",
    "France to halve tourist visas for Russians",
    "Inter fight back from 3 down to draw 4-4 at Frosinone",
    "Man Utd v Coventry delayed 95 min by fan blockade",
    "Tiger Woods shoots 75 in Hero World Challenge return",
    "Platini sues FIFA over 2015 events",
    "Chinese chef dies after NYC subway attack; boy, 12, charged",
    "Astronaut to run a marathon on the station treadmill",
    "Greek tax portal taken offline by cyber-attack",
    "Belgium coalition talks called for Monday",
    "South Sudan voter roll closes at 2,862,400",
    "Trump seeks a $1.5 trillion defence budget",
    "China \u201caided by AI\u201d said to have hacked US agencies",
    "Anthropic, OpenAI step up AI safeguards",
    "Chinese researcher freed from ICE detention in Virginia",
]
colw = (1008 - 16 - 16) // 3
rows = 11
for i, item in enumerate(ALSO):
    c, r = divmod(i, rows)
    x = 16 + c * colw
    y = AY + 24 + r * 12
    d.text((x, y), "\u2013 " + item, font=SANS(9), fill=INK)

img.save("entry.png", optimize=True)
print("saved entry.png")
