#!/usr/bin/env python3
"""Draw THE WORLD TODAY - Saturday 5 December 2026, one-page newspaper.
Variant A (default): lead banner story + 11-card grid + locator map cell.
Variant B: 12 equal cards, no lead banner.
Run: python3 draw.py [a|b]  -> writes entry.png (variant A) or variant-b.png
All text drawn by hand with PIL; no external assets, no network.
"""
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 246, 236)
INK = (18, 18, 18)
RED = (178, 34, 34)
NAVY = (24, 52, 96)
GREY = (90, 86, 78)
LINE = (120, 112, 100)
CARD_BG = (255, 253, 248)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, font, width):
    """Wrap text to fit pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def scene(d, box, kind):
    """Draw a small drawn scene (not a generic icon) in box (x0,y0,x1,y1)."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    if kind == "plane":  # Havana skyline, plane, leaflets
        d.rectangle(box, fill=(168, 205, 232))
        d.rectangle([x0, y1 - 34, x1, y1], fill=(120, 140, 130))
        for bx, bw, bh in [(4, 26, 30), (36, 18, 44), (60, 30, 26), (96, 20, 52)]:
            d.rectangle([x0 + bx, y1 - 34 - bh, x0 + bx + bw, y1 - 34], fill=(70, 80, 90))
        d.polygon([(x0 + 8, y0 + 26), (x0 + 58, y0 + 20), (x0 + 96, y0 + 30),
                   (x0 + 58, y0 + 34)], fill=(240, 240, 235))  # plane body
        d.polygon([(x0 + 70, y0 + 22), (x0 + 92, y0 + 12), (x0 + 96, y0 + 20)], fill=(178, 34, 34))
        for lx, ly in [(30, 52), (48, 62), (66, 54), (84, 66)]:
            d.rectangle([x0 + lx, y0 + ly, x0 + lx + 7, y0 + ly + 9], fill=(255, 255, 255),
                        outline=(120, 120, 120))
        d.ellipse([x1 - 26, y0 + 8, x1 - 8, y0 + 26], fill=(255, 214, 90))
    elif kind == "fire":  # Papua unrest: flames over rooftops
        d.rectangle(box, fill=(58, 48, 44))
        d.rectangle([x0, y1 - 30, x1, y1], fill=(30, 26, 24))
        for bx in (6, 42, 78):
            d.polygon([(x0 + bx, y1 - 30), (x0 + bx + 12, y1 - 58),
                       (x0 + bx + 24, y1 - 30)], fill=(220, 90, 30))
            d.polygon([(x0 + bx + 6, y1 - 30), (x0 + bx + 12, y1 - 48),
                       (x0 + bx + 18, y1 - 30)], fill=(255, 190, 60))
        d.ellipse([x0 + 8, y0 + 6, x0 + 22, y0 + 20], fill=(255, 220, 120))
    elif kind == "blast":  # Kyiv strikes: skyline + blast cloud
        d.rectangle(box, fill=(196, 200, 205))
        for bx, bw, bh in [(4, 24, 40), (34, 20, 56), (60, 26, 34), (92, 18, 48)]:
            d.rectangle([x0 + bx, y1 - bh, x0 + bx + bw, y1], fill=(80, 84, 92))
        d.ellipse([x0 + 62, y0 + 10, x0 + 108, y0 + 48], fill=(255, 170, 60))
        d.ellipse([x0 + 74, y0 + 22, x0 + 96, y0 + 44], fill=(240, 120, 40))
        for sx, sy in [(20, 60), (40, 72), (96, 66)]:
            d.ellipse([x0 + sx, y0 + sy, x0 + sx + 5, y0 + sy + 5], fill=(255, 200, 90))
    elif kind == "atom":  # Sarov: atom + flask
        d.rectangle(box, fill=(216, 228, 240))
        d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], outline=NAVY, width=3)
        d.ellipse([cx - 26, cy - 10, cx + 26, cy + 10], outline=NAVY, width=2)
        d.ellipse([cx - 10, cy - 26, cx + 10, cy + 26], outline=NAVY, width=2)
        d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=RED)
    elif kind == "bank":  # RBI: bank columns + rising chart
        d.rectangle(box, fill=(232, 222, 200))
        d.polygon([(x0 + 10, y0 + 34), (cx, y0 + 12), (x1 - 10, y0 + 34)], fill=NAVY)
        for px in (16, 44, 72, 100):
            d.rectangle([x0 + px, y0 + 38, x0 + px + 10, y1 - 14], fill=(250, 250, 245))
        d.rectangle([x0 + 10, y1 - 14, x1 - 10, y1 - 8], fill=NAVY)
        d.line([(x0 + 14, y0 + 66), (x0 + 44, y0 + 52), (x0 + 74, y0 + 58),
                (x0 + 104, y0 + 34)], fill=RED, width=4)
        d.polygon([(x0 + 96, y0 + 34), (x0 + 106, y0 + 34), (x0 + 104, y0 + 44)], fill=RED)
    elif kind == "court":  # Bolton: courthouse + gavel
        d.rectangle(box, fill=(220, 216, 208))
        d.rectangle([x0 + 14, y0 + 40, x1 - 14, y1 - 10], fill=(250, 248, 242))
        d.polygon([(x0 + 8, y0 + 40), (cx, y0 + 18), (x1 - 8, y0 + 40)], fill=(90, 80, 70))
        for px in (26, 54, 82):
            d.rectangle([x0 + px, y0 + 48, x0 + px + 8, y1 - 10], fill=(120, 110, 96))
        d.rectangle([x0 + 78, y0 + 66, x0 + 102, y0 + 74], fill=(90, 60, 40))
    elif kind == "coin":  # Bitcoin: coin falling on a chart
        d.rectangle(box, fill=(30, 34, 48))
        d.line([(x0 + 10, y0 + 70), (x0 + 40, y0 + 56), (x0 + 66, y0 + 62),
                (x0 + 96, y0 + 30)], fill=(90, 200, 120), width=3)
        d.ellipse([cx - 22, cy - 8, cx + 22, cy + 36], fill=(247, 147, 26))
        d.ellipse([cx - 16, cy - 2, cx + 16, cy + 30], outline=(255, 255, 255), width=2)
        d.text((cx - 7, cy + 1), "B", font=F(SANS_B, 24), fill=(255, 255, 255))
    elif kind == "factory":  # US jobs: factory + down arrow
        d.rectangle(box, fill=(206, 220, 226))
        d.rectangle([x0 + 12, y0 + 44, x1 - 12, y1 - 8], fill=(110, 120, 130))
        d.polygon([(x0 + 12, y0 + 44), (x0 + 30, y0 + 28), (x0 + 48, y0 + 44)], fill=(90, 100, 110))
        d.rectangle([x0 + 66, y0 + 16, x0 + 76, y0 + 44], fill=(90, 100, 110))
        d.ellipse([x0 + 78, y0 + 8, x0 + 92, y0 + 22], fill=(200, 200, 200))
        d.line([(x0 + 96, y0 + 22), (x0 + 96, y0 + 58)], fill=RED, width=4)
        d.polygon([(x0 + 88, y0 + 50), (x0 + 104, y0 + 50), (x0 + 96, y0 + 64)], fill=RED)
    elif kind == "lock":  # P-256: padlock + browser window
        d.rectangle(box, fill=(228, 232, 238))
        d.rectangle([x0 + 10, y0 + 12, x1 - 10, y0 + 30], fill=(70, 90, 120))
        d.ellipse([x0 + 16, y0 + 17, x0 + 22, y0 + 23], fill=RED)
        d.ellipse([x0 + 28, y0 + 17, x0 + 34, y0 + 23], fill=(255, 200, 60))
        d.ellipse([x0 + 40, y0 + 17, x0 + 46, y0 + 23], fill=(90, 200, 120))
        d.rectangle([cx - 20, cy - 2, cx + 20, cy + 26], fill=(240, 190, 60))
        d.arc([cx - 13, cy - 18, cx + 13, cy + 8], 180, 360, fill=(60, 60, 60), width=5)
        d.ellipse([cx - 3, cy + 6, cx + 3, cy + 12], fill=(60, 60, 60))
    elif kind == "crown":  # King Charles + AI
        d.rectangle(box, fill=(40, 44, 80))
        d.polygon([(x0 + 22, y0 + 58), (x0 + 22, y0 + 30), (cx - 12, y0 + 44),
                   (cx, y0 + 20), (cx + 12, y0 + 44), (x1 - 22, y0 + 30),
                   (x1 - 22, y0 + 58)], fill=(240, 200, 80))
        d.rectangle([x0 + 22, y0 + 58, x1 - 22, y0 + 66], fill=(240, 200, 80))
        d.ellipse([x0 + 84, y0 + 74, x0 + 108, y0 + 96], outline=(120, 200, 255), width=3)
        d.text((x0 + 92, y0 + 76), "AI", font=F(SANS_B, 13), fill=(120, 200, 255))
    elif kind == "chess":  # Gukesh vs Sindarov
        d.rectangle(box, fill=(236, 228, 210))
        s = 13
        ox, oy = x0 + 8, y0 + 14
        for r in range(4):
            for c in range(4):
                if (r + c) % 2 == 0:
                    d.rectangle([ox + c * 2 * s, oy + r * 2 * s,
                                 ox + (c * 2 + 1) * s, oy + (r * 2 + 1) * s],
                                fill=(60, 50, 40))
                else:
                    d.rectangle([ox + (c * 2 + 1) * s, oy + r * 2 * s,
                                 ox + (c * 2 + 2) * s, oy + (r * 2 + 1) * s],
                                fill=(60, 50, 40))
        d.ellipse([ox + 6, oy + 6, ox + 22, oy + 22], fill=(250, 250, 245), outline=INK)
        d.ellipse([ox + 86, oy + 82, ox + 102, oy + 98], fill=(30, 30, 30))
    elif kind == "flags":  # Kim in China: two flags + handshake table
        d.rectangle(box, fill=(210, 224, 232))
        d.rectangle([x0 + 12, y0 + 14, x0 + 52, y0 + 44], fill=(220, 40, 40))
        d.ellipse([x0 + 26, y0 + 22, x0 + 38, y0 + 34], fill=(255, 255, 255))
        d.rectangle([x0 + 68, y0 + 14, x0 + 108, y0 + 44], fill=(220, 40, 40))
        for sx in (74, 82, 90, 98):
            d.ellipse([x0 + sx, y0 + 18, x0 + sx + 4, y0 + 22], fill=(255, 220, 60))
        d.rectangle([x0 + 16, y1 - 26, x1 - 16, y1 - 14], fill=(120, 90, 60))
        d.rectangle([x0 + 30, y1 - 46, x0 + 44, y1 - 26], fill=(40, 40, 40))
        d.rectangle([x0 + 76, y1 - 46, x0 + 90, y1 - 26], fill=(60, 60, 60))
    else:  # globe fallback
        d.rectangle(box, fill=(180, 210, 235))
        d.ellipse([cx - 34, cy - 34, cx + 34, cy + 34], fill=(90, 160, 110))
        d.ellipse([cx - 34, cy - 34, cx + 34, cy + 34], outline=NAVY, width=2)


CARDS = [
    ("plane", "MYSTERY PLANE DROPS LEAFLETS OVER HAVANA",
     "A small plane flew over Havana dropping leaflets for a free Cuba; a Cuban jet scrambled after it. Diaz-Canel calls it a flagrant violation.",
     "REUTERS / CNN"),
    ("fire", "62 KILLED IN PAPUA UNREST",
     "Police say 62 dead and 69 hurt as riots spread after a dormitory arson and false reports; 11,000 flee Wamena.",
     "AP / AL JAZEERA"),
    ("blast", "25 KILLED IN KYIV STRIKES",
     "Russian strikes kill 25 in Kyiv and damage the German embassy; Berlin summons Moscow's envoy.",
     "AP"),
    ("atom", "5 DEAD AT NUCLEAR CENTRE",
     "An explosion at Russia's Sarov nuclear weapons research centre kills five; officials say no radiation risk.",
     "NBC"),
    ("bank", "INDIA RAISES RATE TO 6%",
     "The Reserve Bank lifts its repo rate by 50 points to 6% to tame inflation.",
     "REUTERS"),
    ("court", "BOLTON JAILED FOR 6 MONTHS",
     "Former Trump adviser John Bolton is sentenced to six months in prison over classified information.",
     "REUTERS"),
    ("coin", "BITCOIN SLIDES UNDER $50,000",
     "Bitcoin falls below $50,000 as encryption-security fears shake crypto markets.",
     "WSJ"),
    ("factory", "US SHEDS JOBS IN NOVEMBER",
     "The economy unexpectedly lost jobs in November; unemployment falls to 4%, complicating Fed plans.",
     "REUTERS"),
    ("lock", "GOOGLE, MOZILLA DITCH P-256",
     "The browsers drop a widely used encryption standard after an NSA warning on AI-driven discoveries.",
     "REUTERS"),
    ("crown", "KING CHARLES SETS AI PRINCIPLES",
     "King Charles III and tech leaders unveil principles on the existential risks of artificial intelligence.",
     "BBC"),
    ("chess", "GUKESH HELD TO DRAW IN GAME 9",
     "Gukesh and Sindarov draw in 41 moves; the Uzbek keeps a two-point lead.",
     "THE HINDU"),
    ("flags", "KIM ENDS FIRST CHINA STATE VISIT",
     "Kim Jong Un wraps up his first state visit to China after talks with Xi Jinping.",
     "REUTERS"),
]

ALSO = [
    "Iran ready for dialogue with US, president says",
    "Vance meets Qatar, UAE envoys on Iran outreach",
    "Grenade attack wounds 3 soldiers in Lebanon",
    "US Supreme Court lets Fort Hood execution go ahead",
    "ICE agent shoots man in Texas; he survives",
    "Nvidia's Huang transcript released by Congress",
    "Huang to face House intel panel on 10 Dec",
    "Tesla's FSD launches in China as Level 2 aid",
    "TSMC pledges another $100bn in the US",
    "US women lose 1-0 to Jamaica; World Cup worry",
    "Gagan Narang takes over as India Olympic chief",
    "Cheetah in Kuno has 4 cubs; India total now 66",
    "UN seeks $2.8bn to fight hunger in Horn of Africa",
    "Syria won't pay Assad-era debts to Russia, Iran",
    "Joshua Wong appeals 10-year Hong Kong sentence",
    "China jails US researcher Min Zin before summit",
    "Hasina plans return to Bangladesh in early Dec",
    "Gaza camps flooded as winter rains hit",
    "WMO: supersized El Nino to persist into 2027",
    "Russell Brand appeals rape conviction",
    "SpiceJet grounds flights from 5 to 10 Dec",
    "Amarinder Singh rejoins Congress in Punjab",
    "Mamata apologises to Bengal voters",
    "Rangers sign Tarasenko on one-year deal",
    "Pistons' Cunningham out vs Celtics, knee injury",
    "Germany summons Russian envoy over Kyiv blast",
    "Kremlin: France, UK planning nuclear war with Russia",
]

UTC_STRIP = [
    ("~15:55", "Havana leaflet plane"),
    ("~04:30", "RBI rate to 6%"),
    ("~04:50", "Papua toll 62"),
    ("~15:10", "US jobs fall"),
    ("~19:00", "Gukesh draw"),
    ("~00:10", "P-256 dropped"),
]


def draw_map(d, box):
    """Stylised world locator: simplified continents + story dots."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(214, 230, 240), outline=LINE)
    d.text((x0 + 6, y0 + 4), "WHERE IT HAPPENED", font=F(SANS_B, 10), fill=NAVY)
    # simplified continents (rough blobs)
    land = (150, 185, 150)
    d.polygon([(x0 + 30, y0 + 40), (x0 + 70, y0 + 32), (x0 + 92, y0 + 48),
               (x0 + 78, y0 + 66), (x0 + 48, y0 + 70), (x0 + 30, y0 + 56)], fill=land)  # N America
    d.polygon([(x0 + 66, y0 + 78), (x0 + 88, y0 + 76), (x0 + 92, y0 + 96),
               (x0 + 76, y0 + 104)], fill=land)  # S America
    d.polygon([(x0 + 150, y0 + 34), (x0 + 196, y0 + 30), (x0 + 210, y0 + 52),
               (x0 + 186, y0 + 66), (x0 + 158, y0 + 58)], fill=land)  # Europe/Asia
    d.polygon([(x0 + 150, y0 + 68), (x0 + 176, y0 + 66), (x0 + 184, y0 + 88),
               (x0 + 162, y0 + 96)], fill=land)  # Africa
    d.polygon([(x0 + 232, y0 + 60), (x0 + 268, y0 + 56), (x0 + 282, y0 + 78),
               (x0 + 250, y0 + 92)], fill=land)  # E Asia / Oceania
    dots = [("Havana", 62, 58), ("Kyiv", 178, 42), ("Sarov", 196, 38),
            ("Mumbai", 224, 62), ("Papua", 272, 82), ("Beijing", 252, 52),
            ("London", 158, 40), ("Washington", 56, 50)]
    for name, dx, dy in dots:
        d.ellipse([x0 + dx - 4, y0 + dy - 4, x0 + dx + 4, y0 + dy + 4],
                  fill=RED, outline=(255, 255, 255))
    d.text((x0 + 6, y1 - 14), "Havana - Kyiv - Sarov - Mumbai - Papua - Beijing - London - Washington",
           font=F(SANS, 8), fill=GREY)


def draw_card(d, box, kind, headline, body, source):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=CARD_BG, outline=LINE)
    sw = 108  # scene width
    scene(d, (x0 + 1, y0 + 1, x0 + sw, y1 - 1), kind)
    tx = x0 + sw + 8
    tw = x1 - tx - 6
    f_head = F(SANS_B, 14)
    f_body = F(SANS, 11)
    f_src = F(SANS_B, 9)
    lines = wrap(d, headline, f_head, tw)
    yy = y0 + 6
    for ln in lines[:2]:
        d.text((tx, yy), ln, font=f_head, fill=INK)
        yy += 16
    for ln in wrap(d, body, f_body, tw)[:3]:
        d.text((tx, yy), ln, font=f_body, fill=(40, 40, 40))
        yy += 13
    d.text((tx, y1 - 14), source, font=f_src, fill=RED)


def build(variant):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # ---- masthead ----
    d.rectangle([0, 0, W, 10], fill=RED)
    d.text((W // 2, 16), "THE WORLD TODAY", font=F(SERIF_B, 58),
           fill=INK, anchor="ma")
    d.text((W // 2, 82), "SATURDAY, 5 DECEMBER 2026", font=F(SANS_B, 24),
           fill=NAVY, anchor="ma")
    d.line([(16, 116), (W - 16, 116)], fill=INK, width=2)
    d.text((16, 122), "THE WORLD'S NEWS IN ONE PAGE  -  39 STORIES, ALL REPORTED 5 DECEMBER 2026",
           font=F(SANS_B, 11), fill=GREY)
    d.text((W - 16, 122), "WORLD SOIL DAY", font=F(SANS_B, 11), fill=GREY, anchor="ra")

    y = 146
    if variant == "a":
        # lead banner: Cuba, scene left 300 wide
        x0, y0, x1, y1 = 16, y, W - 16, y + 128
        d.rectangle([x0, y0, x1, y1], fill=CARD_BG, outline=LINE, width=2)
        scene(d, (x0 + 1, y0 + 1, x0 + 300, y1 - 1), "plane")
        tx = x0 + 312
        d.text((tx, y0 + 8), "MYSTERY PLANE DROPS LEAFLETS OVER HAVANA",
               font=F(SANS_B, 21), fill=INK)
        d.text((tx, y0 + 38),
               "A small plane flew over Havana dropping leaflets calling for a free Cuba;",
               font=F(SANS, 14), fill=(40, 40, 40))
        d.text((tx, y0 + 58),
               "a Cuban military jet scrambled after it. President Diaz-Canel calls the",
               font=F(SANS, 14), fill=(40, 40, 40))
        d.text((tx, y0 + 78),
               "incursion a flagrant violation of Cuban airspace. The pilot, a Canadian,",
               font=F(SANS, 14), fill=(40, 40, 40))
        d.text((tx, y0 + 98),
               "flew back to Florida and made an emergency landing there.  SOURCE: REUTERS / CNN",
               font=F(SANS, 14), fill=(40, 40, 40))
        y = y1 + 8
        rest = CARDS[1:]
    else:
        rest = CARDS

    # ---- card grid: 3 cols ----
    cw = (W - 32 - 16) // 3  # 325
    ch = 118
    cells = []
    for i in range(12):
        r, c = divmod(i, 3)
        cells.append((16 + c * (cw + 8), y + r * (ch + 8),
                      16 + c * (cw + 8) + cw, y + r * (ch + 8) + ch))
    if variant == "a":
        # 11 cards + locator map in last cell
        for (kind, head, body, src), box in zip(rest, cells[:11]):
            draw_card(d, box, kind, head, body, src)
        draw_map(d, cells[11])
    else:
        for (kind, head, body, src), box in zip(rest, cells):
            draw_card(d, box, kind, head, body, src)
    y = y + 4 * ch + 3 * 8 + 8

    # ---- UTC strip ----
    d.rectangle([16, y, W - 16, y + 40], fill=NAVY)
    d.text((26, y + 5), "THE DAY IN UTC", font=F(SANS_B, 12), fill=(255, 220, 90))
    items = "   |   ".join("%s  %s" % (t, s) for t, s in UTC_STRIP)
    d.text((26, y + 22), items, font=F(SANS, 10), fill=(255, 255, 255))
    y += 48

    # ---- ALSO section ----
    d.text((16, y), "ALSO ON 5 DECEMBER", font=F(SANS_B, 15), fill=RED)
    d.line([(16, y + 20), (W - 16, y + 20)], fill=INK, width=2)
    y += 26
    f_also = F(SANS, 11)
    colw = (W - 32 - 16) // 3
    for i, item in enumerate(ALSO):
        c, r = divmod(i, 9)
        xx = 16 + c * (colw + 8)
        yy = y + r * 17
        d.text((xx, yy), "- " + item, font=f_also, fill=(30, 30, 30))
    y += 9 * 17 + 6

    # ---- footer / DATE CHECK ----
    d.line([(16, y), (W - 16, y)], fill=INK, width=2)
    d.text((16, y + 6),
           "DATE CHECK: Saturday 5 December 2026 - every story above was reported on 5 Dec 2026 in some time zone; "
           "Friday-evening stories reached Asia on 5 Dec.",
           font=F(SANS_B, 10), fill=NAVY)
    d.text((16, y + 22),
           "Sources: Reuters - AP - AFP - BBC - WSJ - The Hindu - Al Jazeera - CNN - NBC.  THE WORLD TODAY, 5 December 2026.",
           font=F(SANS, 10), fill=GREY)
    return img


if __name__ == "__main__":
    variant = sys.argv[1] if len(sys.argv) > 1 else "a"
    img = build(variant)
    out = "entry.png" if variant == "a" else "variant-b.png"
    img.save(out, optimize=True)
    print(out, img.size)
