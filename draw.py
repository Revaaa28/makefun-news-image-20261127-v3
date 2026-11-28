#!/usr/bin/env python3
"""Render entry.png for the make.fun news-image-20261127 entry (v3).

Draws a broadsheet front page summing up Friday 27 November 2026 at
2048x2048 with PIL, then Lanczos-downscales to 1024x1024. Deterministic:
fixed data, fixed fonts, no randomness, no clock.
"""
import os
from PIL import Image, ImageDraw, ImageFont

S = 2                      # supersampling factor
W = 1024 * S               # canvas size at render scale
H = 1024 * S
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

NOTO = "/usr/share/fonts/truetype/noto"
SERIF_BLACK = f"{NOTO}/NotoSerif-Black.ttf"
SERIF_BOLD = f"{NOTO}/NotoSerif-Bold.ttf"
SERIF = f"{NOTO}/NotoSerif-Regular.ttf"
SERIF_IT = f"{NOTO}/NotoSerif-BoldItalic.ttf"
SANS = f"{NOTO}/NotoSans-Regular.ttf"
SANS_B = f"{NOTO}/NotoSans-Bold.ttf"
COND_B = f"{NOTO}/NotoSans-CondensedBold.ttf"
COND = f"{NOTO}/NotoSans-Condensed.ttf"

INK = (26, 23, 18)
PAPER = (247, 242, 231)
RED = (163, 31, 31)
DARKRED = (122, 22, 22)
GREY = (96, 88, 76)
RULE = (60, 52, 40)
WHITE = (255, 255, 255)

_fonts = {}


def F(path, size):
    """Font at 1024-space size, scaled to render scale."""
    key = (path, size)
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(path, int(round(size * S)))
    return _fonts[key]


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def X(v):
    return v * S


def rect(x, y, w, h, fill=None, outline=None, width=1):
    d.rectangle([X(x), X(y), X(x + w), X(y + h)], fill=fill,
                outline=outline, width=max(1, int(width * S)))


def line(x0, y0, x1, y1, fill=INK, width=1):
    d.line([X(x0), X(y0), X(x1), X(y1)], fill=fill, width=max(1, int(width * S)))


def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((X(x), X(y)), s, font=font, fill=fill, anchor=anchor)


def text_c(cx, y, s, font, fill=INK):
    d.text((X(cx), X(y)), s, font=font, fill=fill, anchor="ma")


def tw(s, font):
    return d.textlength(s, font=font) / S


def wrap(s, font, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(t, font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def block(x, y, s, font, maxw, lh, fill=INK, max_lines=None):
    lines = wrap(s, font, maxw)
    if max_lines:
        lines = lines[:max_lines]
    for i, ln in enumerate(lines):
        text(x, y + i * lh, ln, font, fill)
    return y + len(lines) * lh


def chip(x, y, label, wch):
    """Small verdict chip, right-aligned ending at x. wch = chip width."""
    col = {"REPORTED": (38, 92, 52), "CLAIM": (176, 116, 20)}.get(label, GREY)
    rect(x - wch, y, wch, 13, fill=col)
    text_c(x - wch / 2, y + 2.5, label, F(COND_B, 8), WHITE)


# ---------------------------------------------------------------- data

STATS = [
    ("155", "DRONES IN RUSSIA'S ONE-NIGHT BARRAGE ON UKRAINE"),
    ("$96.57", "BRENT'S SETTLE AS HORMUZ TENSIONS SPIKED"),
    ("961,000", "US CUSTOMERS DARK AT THE STORM'S PEAK"),
    ("+4.2%", "CSI 300'S BEST DAY SINCE OCTOBER 2024"),
    ("65 OF 130", "NZ COALITION SEATS — ONE SHORT OF A MAJORITY"),
    ("€45BN", "UKRAINE LOAN CAUGHT IN THE EU BUDGET FIGHT"),
]

REGIONS = [  # (label, count, colour) — counts match news-notes.md
    ("N.AMER", 4, (44, 78, 110)), ("LATAM", 3, (74, 116, 84)),
    ("W.EUR", 6, (70, 96, 140)), ("E.EUR", 5, (140, 62, 62)),
    ("M.EAST", 6, (176, 116, 20)), ("E.ASIA", 7, (163, 31, 31)),
    ("S.ASIA", 3, (196, 132, 44)), ("SE.ASIA", 2, (96, 140, 96)),
    ("AFRICA", 7, (120, 84, 40)), ("OCEANIA", 3, (52, 110, 120)),
    ("WORLD", 3, (96, 88, 76)),
]

TIMELINE = [
    ("0030", "US outages peak at 961,000"),
    ("0100", "NZ final count lands: 65–65"),
    ("0140", "Brent at $96.19 in Asia trade"),
    ("0700", "Shanghai closes; CSI 300 +4.2%"),
    ("0806", "Kyiv counts 155 drones, 110 downed"),
    ("0925", "CPTPP accession talks open"),
    ("1215", "Plateau toll hits 17"),
    ("1400", "Taiwan campaigning ends"),
    ("1756", "Uganda quits Congo town"),
    ("1921", "Durban gets an MK mayor"),
]

HEROES = [
    dict(n=1, region="EASTERN EUROPE", scene="drones", chip="REPORTED",
         head="RUSSIA SENDS 155 DRONES IN ONE NIGHT",
         body="Ukraine's air force counted 155 attack and decoy drones "
              "launched from 18:00 Thursday; by 08:00 Friday 110 were "
              "downed or jammed, but strikes hit 27 places. Power was "
              "cut across six regions; two died in Nizhyn.",
         src="UKRINFORM / UKRAINIAN AIR FORCE"),
    dict(n=2, region="MIDDLE EAST", scene="hormuz", chip="REPORTED",
         head="MINES, MISSILES AND A $96 BARREL",
         body="Iran's Guards said two tankers struck sea mines north of "
              "Khasab and caught fire — one a supertanker with over two "
              "million barrels. A projectile hit Saudi Arabia's Jazan "
              "refinery, killing a Nepali worker. Brent settled at "
              "$96.57, a three-week high.",
         src="REUTERS"),
    dict(n=3, region="NORTH AMERICA", scene="storm", chip="REPORTED",
         head="STORM LEAVES 961,000 IN THE DARK",
         body="A Thanksgiving nor'easter cut power to 961,000 US "
              "customers at its peak; over 600,000 were still out on "
              "Friday. Gusts hit 112 kph and 454 flights were cancelled. "
              "New York postponed the 100th Macy's parade to Saturday — "
              "a first in 100 years.",
         src="REUTERS / POWEROUTAGE.US"),
]

CARDS = [
    dict(n=4, region="MIDDLE EAST", scene="kuwait", chip="REPORTED",
         head="DRONE KILLS TWO ITALIANS IN KUWAIT",
         body="Drone hits air-defence station. Kuwait, Italy blame Iran; "
              "Tehran denies. — CNN"),
    dict(n=5, region="EAST ASIA", scene="rally", chip="REPORTED",
         head="BEIJING UNLEASHES THE NATIONAL TEAM",
         body="Huijin role flagged; CSI 300 +4.2%, chips +19% — best "
              "since Oct 2024. — REUTERS"),
    dict(n=6, region="WESTERN EUROPE", scene="brussels", chip="REPORTED",
         head="BRUSSELS TALKS END WITH NO DEAL",
         body="No 2028–34 budget; Ukraine loan call deferred to "
              "17–18 December. — XINHUA"),
    dict(n=7, region="OCEANIA", scene="wellington", chip="REPORTED",
         head="ONE SEAT SHORT IN WELLINGTON",
         body="Coalition 65 of 130, one short; Opportunity's 7 hold "
              "the balance. — AP"),
    dict(n=8, region="EAST ASIA", scene="kim", chip="REPORTED",
         head="KIM TOURS NUCLEAR PLANTS",
         body="Kim inspects nuclear plants, calls for more weapons "
              "and wider use. — AP / KCNA"),
    dict(n=9, region="EAST ASIA", scene="tokyo", chip="REPORTED",
         head="TOKYO INFLATION AT A 16-MONTH HIGH",
         body="Core CPI +2.9%, above target a third month; December "
              "hike expected. — REUTERS"),
    dict(n=10, region="EAST ASIA", scene="taipei", chip="REPORTED",
         head="TAIWAN VOTES ON SATURDAY",
         body="Campaigning ended 22:00 in all 22 cities and counties; "
              "polls Saturday. — REUTERS"),
    dict(n=11, region="WESTERN EUROPE", scene="boat", chip="REPORTED",
         head="EIGHT DEAD ON MIGRANT BOAT",
         body="Eight dead on a boat of about 100 rescued; arrivals "
              "hit a record. — REUTERS"),
    dict(n=12, region="AFRICA", scene="plateau", chip="REPORTED",
         head="GUNMEN KILL 17 IN PLATEAU VILLAGES",
         body="Armed men killed at least 17 villagers in Plateau "
              "state, police say. — REUTERS"),
    dict(n=13, region="MIDDLE EAST", scene="gaza", chip="CLAIM",
         head="HAMAS CHIEF'S SON SURVIVES STRIKE",
         body="Izzeldeen al-Hayya survived a dawn strike, Hamas "
              "says; kin wounded. — REUTERS"),
    dict(n=14, region="AFRICA", scene="durban", chip="REPORTED",
         head="DURBAN GETS AN MK MAYOR",
         body="MK Party's Mxolisi Phakathi elected mayor, 139 votes "
              "to the DA's 75. — ANA"),
]

ALSO = [
    (15, "WASHINGTON — Judge orders Voice of America restored (reports)"),
    (16, "WASHINGTON — Trump: I asked Putin to pull back (Reuters)"),
    (17, "NEW YORK — Black Friday shoppers ditch screens for malls (Reuters)"),
    (18, "SAN JOSE — Costa Rica bars UN rapporteur (Reuters)"),
    (19, "MEXICO CITY — Mexico challenges SpaceX on airspace use (Reuters)"),
    (20, "QUITO — Ecuador says Colombian bomb fell on its soil (reports)"),
    (21, "MADRID — Sanchez vows to defy polls; Spain votes Sunday (Reuters)"),
    (22, "FRANKFURT — Hernandez de Cos to lead the ECB (Reuters)"),
    (23, "BERLIN — Bundestag passes €556bn budget, 317–260 (Reuters)"),
    (24, "PARIS — Cyberattack knocks news agency AFP offline (reports)"),
    (25, "TALLINN — Estonia scrambles NATO jets on drone warning (reports)"),
    (26, "ST PETERSBURG — Ukraine drones reach city; 45 downed, Russia says"),
    (27, "MEDITERRANEAN — Russia flotilla to Libya turns back (Reuters)"),
    (28, "YEREVAN — Armenia says Russian border guards to depart (reports)"),
    (29, "BAGHDAD — Trump backs PM's drive for state control (Reuters)"),
    (30, "YEMEN — Coalition says 50 Houthi targets destroyed (reports)"),
    (31, "THE GULF — US sends second carrier to Middle East (reports)"),
    (32, "BEIJING — Factory profits grow fastest in five months (Reuters)"),
    (33, "WASHINGTON — Chip curbs threaten China's AI developers (Reuters)"),
    (34, "SEOUL — Korea to co-chair ASEAN+3 finance talks (Yonhap)"),
    (35, "DHAKA — Brands shift $254m of orders to India amid unrest (Reuters)"),
    (36, "NEW DELHI — Cabinet backs bigger parliament, quota (Reuters)"),
    (37, "NEW DELHI — Police free 164 foreigners from fraud racket (Reuters)"),
    (38, "MANILA — Philippines posts record $6.95bn trade gap (PSA)"),
    (39, "THE HAGUE — Duterte ICC trial opens Monday (scheduled)"),
    (40, "BISSAU — Guinea-Bissau puts off elections until 2028 (Reuters)"),
    (41, "NAIROBI — Kenyan cult leader convicted of terrorism (Reuters)"),
    (42, "KAMPALA — Uganda to quit DR Congo town (France 24)"),
    (43, "KHARTOUM — 15,000 flee Kordofan fighting (UN News)"),
    (44, "JUBA — South Sudan ends emergency rule in four states (reports)"),
    (45, "FLINDERS ISLAND — Fire burns 15,000 hectares (AAP)"),
    (46, "CANBERRA — Bushfire risk high in six of eight states (AFAC)"),
    (47, "ROME — Hunger to worsen in 16 hotspots (FAO/WFP)"),
    (48, "HANOI — CPTPP opens three accession talks (Reuters)"),
    (49, "VIENNA — OPEC+ meets Sunday on 2027 output (scheduled)"),
]

DATECHECK = [
    "Cairo fuel-tanker fire kills 31 — that was WEDNESDAY (Reuters)",
    "Shenzhou-24 launch — WEDNESDAY (Xinhua)",
    "Houthis' Ras Tanura refinery claim — WEDNESDAY (Reuters)",
    "Russian corvette sunk at Benghazi — 22 NOVEMBER (Reuters); "
    "Friday brought the flotilla's retreat",
]


# ---------------------------------------------------------------- scenes
# Each scene draws inside box (x, y, w, h) in 1024-space. Flat, iconic.

def _sky(x, y, w, h, top, bot):
    steps = 24
    for i in range(steps):
        t = i / steps
        c = tuple(int(top[k] + (bot[k] - top[k]) * t) for k in range(3))
        rect(x, y + h * i / steps, w, h / steps + 1, fill=c)


def _drone(cx, cy, s, col=INK):
    line(cx - s, cy - s * 0.5, cx + s, cy + s * 0.5, col, 1.6)
    line(cx - s, cy + s * 0.5, cx + s, cy - s * 0.5, col, 1.6)
    for dx, dy in ((-s, -s * 0.5), (s, -s * 0.5), (-s, s * 0.5), (s, s * 0.5)):
        d.ellipse([X(cx + dx - 2.4), X(cy + dy - 2.4), X(cx + dx + 2.4),
                   X(cy + dy + 2.4)], outline=col, width=max(1, S))


def scene_drones(x, y, w, h):
    _sky(x, y, w, h, (24, 28, 48), (70, 60, 70))
    d.ellipse([X(x + w * 0.78), X(y + h * 0.10), X(x + w * 0.90),
               X(y + h * 0.10 + w * 0.12)], fill=(232, 226, 200))
    for cx, cy, s in ((0.22, 0.30, 13), (0.45, 0.20, 10), (0.62, 0.38, 15),
                      (0.34, 0.48, 8)):
        _drone(x + w * cx, y + h * cy, s, (235, 230, 215))
    # skyline
    bx = x
    for bw, bh in ((26, 26), (18, 40), (30, 20), (16, 34), (24, 46),
                   (20, 24), (28, 36), (18, 28), (26, 42), (22, 22),
                   (30, 32), (20, 26)):
        rect(bx, y + h - bh * h / 100, bw * w / 300, bh * h / 100,
             fill=(16, 16, 22))
        bx += bw * w / 300 + 2
    # explosion flashes
    for fx, fy in ((0.30, 0.86), (0.68, 0.90)):
        cx, cy = x + w * fx, y + h * fy
        for ang in range(0, 360, 45):
            import math
            ex = cx + 9 * math.cos(math.radians(ang))
            ey = cy + 9 * math.sin(math.radians(ang))
            line(cx, cy, ex, ey, (255, 176, 66), 2)


def scene_hormuz(x, y, w, h):
    _sky(x, y, w, h, (250, 176, 92), (214, 96, 54))
    d.ellipse([X(x + w * 0.06), X(y + h * 0.08), X(x + w * 0.20),
               X(y + h * 0.08 + w * 0.14)], fill=(255, 214, 130))
    rect(x, y + h * 0.58, w, h * 0.42, fill=(38, 84, 110))  # sea
    for i in range(5):  # headlands
        rect(x + w * (0.04 + i * 0.2), y + h * 0.52, w * 0.13, h * 0.08,
             fill=(90, 62, 44))
    # tanker
    tx, ty = x + w * 0.30, y + h * 0.60
    d.polygon([X(tx), X(ty), X(tx + w * 0.42), X(ty), X(tx + w * 0.37),
               X(ty + h * 0.12), X(tx + w * 0.05), X(ty + h * 0.12)],
              fill=(30, 30, 34))
    rect(tx + w * 0.30, ty - h * 0.10, w * 0.05, h * 0.10, fill=(30, 30, 34))
    rect(tx + w * 0.08, ty - h * 0.05, w * 0.16, h * 0.05, fill=(120, 40, 32))
    # flame + smoke on the tanker
    d.polygon([X(tx + w * 0.18), X(ty - h * 0.02), X(tx + w * 0.22),
               X(ty - h * 0.20), X(tx + w * 0.26), X(ty - h * 0.02)],
              fill=(255, 140, 40))
    d.ellipse([X(tx + w * 0.17), X(ty - h * 0.34), X(tx + w * 0.30),
               X(ty - h * 0.20)], fill=(70, 64, 60))
    # mines
    for mx, my in ((0.12, 0.82), (0.80, 0.78), (0.90, 0.90)):
        cx, cy = x + w * mx, y + h * my
        d.ellipse([X(cx - 6), X(cy - 6), X(cx + 6), X(cy + 6)],
                  fill=(24, 24, 28))
        for dx, dy in ((0, -9), (7, -6), (-7, -6), (8, 3), (-8, 3)):
            line(cx, cy, cx + dx, cy + dy, (24, 24, 28), 1.6)


def scene_storm(x, y, w, h):
    _sky(x, y, w, h, (52, 58, 74), (96, 104, 118))
    for cx, cy, cw in ((0.18, 0.16, 0.42), (0.55, 0.10, 0.5), (0.85, 0.2, 0.4)):
        d.ellipse([X(x + w * (cx - cw / 2)), X(y + h * cy), X(x + w * (cx + cw / 2)),
                   X(y + h * (cy + 0.26))], fill=(38, 42, 54))
    # lightning
    lx, ly = x + w * 0.60, y + h * 0.30
    d.polygon([X(lx), X(ly), X(lx + w * 0.07), X(ly), X(lx + w * 0.02),
               X(ly + h * 0.20), X(lx + w * 0.09), X(ly + h * 0.20),
               X(lx - w * 0.03), X(ly + h * 0.44), X(lx + w * 0.005),
               X(ly + h * 0.24), X(lx - w * 0.05), X(ly + h * 0.24)],
              fill=(255, 214, 64))
    # rain
    for i in range(26):
        rx = x + w * (0.04 + (i * 37 % 92) / 100)
        ry = y + h * (0.34 + (i * 23 % 30) / 100)
        line(rx, ry, rx - 3, ry + h * 0.09, (170, 190, 210), 1.2)
    # dark houses
    for hx, hw in ((0.06, 0.20), (0.33, 0.24), (0.66, 0.22)):
        bx, by = x + w * hx, y + h * 0.98
        rect(bx, by - h * 0.20, w * hw, h * 0.20, fill=(22, 24, 30))
        d.polygon([X(bx - 3), X(by - h * 0.20), X(bx + w * hw / 2),
                   X(by - h * 0.32), X(bx + w * hw + 3), X(by - h * 0.20)],
                  fill=(14, 15, 20))
    # one lit candle window
    rect(x + w * 0.40, y + h * 0.86, 5, 6, fill=(255, 196, 84))


def scene_kuwait(x, y, w, h):
    _sky(x, y, w, h, (236, 196, 128), (206, 150, 92))
    rect(x, y + h * 0.78, w, h * 0.22, fill=(178, 138, 84))  # sand
    # radar mast + dish
    mx = x + w * 0.30
    line(mx, y + h * 0.80, mx, y + h * 0.30, INK, 3)
    d.arc([X(mx - w * 0.13), X(y + h * 0.10), X(mx + w * 0.13),
           X(y + h * 0.42)], start=300, end=120, fill=INK,
          width=max(1, 2 * S))
    line(mx, y + h * 0.26, mx + w * 0.08, y + h * 0.18, INK, 2)
    rect(x + w * 0.55, y + h * 0.62, w * 0.30, h * 0.16, fill=(60, 58, 50))
    _drone(x + w * 0.78, y + h * 0.26, 12, (40, 36, 30))
    d.polygon([X(x + w * 0.66), X(y + h * 0.52), X(x + w * 0.70),
               X(y + h * 0.40), X(x + w * 0.74), X(y + h * 0.52)],
              fill=(255, 140, 40))


def scene_rally(x, y, w, h):
    _sky(x, y, w, h, (30, 44, 66), (44, 66, 96))
    # candles
    for i, (o_, c_) in enumerate(((0.30, 0.42), (0.38, 0.50), (0.44, 0.62),
                                  (0.52, 0.74), (0.60, 0.92))):
        cx = x + w * (0.12 + i * 0.17)
        top = y + h * (1 - c_)
        bot = y + h * (1 - o_)
        rect(cx - w * 0.05, top, w * 0.10, bot - top, fill=(52, 178, 92))
        line(cx, top - h * 0.06, cx, bot + h * 0.04, (52, 178, 92), 2)
    d.polygon([X(x + w * 0.80), X(y + h * 0.10), X(x + w * 0.97),
               X(y + h * 0.10), X(x + w * 0.885), X(y + h * 0.30)],
              fill=(255, 196, 64))


def scene_brussels(x, y, w, h):
    _sky(x, y, w, h, (36, 52, 96), (58, 78, 128))
    import math
    cx, cy, r = x + w * 0.5, y + h * 0.44, w * 0.30
    for i in range(12):
        a = math.radians(i * 30 - 90)
        sx, sy = cx + r * math.cos(a), cy + r * 0.62 * math.sin(a)
        d.polygon([X(sx), X(sy - 5), X(sx + 1.8), X(sy - 1), X(sx + 5),
                   X(sy - 1), X(sx + 2.6), X(sy + 1.6), X(sx + 3.4),
                   X(sy + 5), X(sx), X(sy + 2.4), X(sx - 3.4), X(sy + 5),
                   X(sx - 2.6), X(sy + 1.6), X(sx - 5), X(sy - 1),
                   X(sx - 1.8), X(sy - 1)], fill=(255, 204, 0))
    rect(x + w * 0.18, y + h * 0.80, w * 0.64, h * 0.14, fill=(24, 30, 48))
    for i in range(6):
        rect(x + w * (0.22 + i * 0.105), y + h * 0.83, w * 0.05, h * 0.07,
             fill=(140, 170, 220))


def scene_wellington(x, y, w, h):
    _sky(x, y, w, h, (120, 168, 200), (168, 200, 218))
    # beehive
    cx = x + w * 0.34
    for i in range(5):
        ww = w * (0.30 - i * 0.045)
        rect(cx - ww / 2, y + h * (0.78 - i * 0.13), ww, h * 0.12,
             fill=(104, 92, 74))
    # balance scale: 65 vs 65
    bx, by = x + w * 0.72, y + h * 0.30
    line(bx, by, bx, y + h * 0.80, INK, 2.4)
    line(bx - w * 0.17, by, bx + w * 0.17, by, INK, 2.4)
    for sgn in (-1, 1):
        px = bx + sgn * w * 0.17
        line(px, by, px - 6, by + h * 0.16, INK, 1.4)
        line(px, by, px + 6, by + h * 0.16, INK, 1.4)
        d.arc([X(px - 11), X(by + h * 0.13), X(px + 11), X(by + h * 0.26)],
              start=0, end=180, fill=INK, width=max(1, 2 * S))
    text_c(bx, y + h * 0.86, "65 — 65", F(SANS_B, 11), INK)


def scene_kim(x, y, w, h):
    _sky(x, y, w, h, (52, 54, 66), (84, 84, 96))
    # centrifuge rows
    for r_ in range(3):
        for i in range(7):
            cx = x + w * (0.10 + i * 0.125)
            cy = y + h * (0.34 + r_ * 0.22)
            d.ellipse([X(cx - 6), X(cy - 11), X(cx + 6), X(cy + 11)],
                      outline=(210, 208, 198), width=max(1, 2 * S))
    d.polygon([X(x + w * 0.86), X(y + h * 0.06), X(x + w * 0.885),
               X(y + h * 0.135), X(x + w * 0.96), X(y + h * 0.15),
               X(x + w * 0.90), X(y + h * 0.20), X(x + w * 0.925),
               X(y + h * 0.27), X(x + w * 0.86), X(y + h * 0.225),
               X(x + w * 0.80), X(y + h * 0.27), X(x + w * 0.825),
               X(y + h * 0.20), X(x + w * 0.765), X(y + h * 0.15),
               X(x + w * 0.84), X(y + h * 0.135)], fill=(216, 48, 49))


def scene_tokyo(x, y, w, h):
    _sky(x, y, w, h, (238, 232, 214), (226, 214, 186))
    # rising steps
    pts = [(0.06, 0.78), (0.30, 0.78), (0.30, 0.60), (0.54, 0.60),
           (0.54, 0.42), (0.78, 0.42), (0.78, 0.24), (0.96, 0.24)]
    for i in range(len(pts) - 1):
        line(x + w * pts[i][0], y + h * pts[i][1], x + w * pts[i + 1][0],
             y + h * pts[i + 1][1], RED, 3)
    d.polygon([X(x + w * 0.90), X(y + h * 0.16), X(x + w * 0.99),
               X(y + h * 0.24), X(x + w * 0.90), X(y + h * 0.32)],
              fill=RED)
    # yen coin
    cx, cy = x + w * 0.20, y + h * 0.30
    d.ellipse([X(cx - 13), X(cy - 13), X(cx + 13), X(cy + 13)],
              fill=(216, 178, 60), outline=(150, 118, 30),
              width=max(1, 2 * S))
    text_c(cx, cy - 8, "¥", F(SERIF_BOLD, 15), (90, 66, 10))


def scene_taipei(x, y, w, h):
    _sky(x, y, w, h, (126, 178, 214), (178, 214, 232))
    # tower silhouette
    tx = x + w * 0.16
    for i in range(4):
        rect(tx - (14 - i * 3), y + h * (0.70 - i * 0.16), (14 - i * 3) * 2,
             h * 0.15, fill=(44, 74, 96))
    line(tx, y + h * 0.06, tx, y + h * 0.10, (44, 74, 96), 2)
    # ballot box
    bx, by = x + w * 0.52, y + h * 0.52
    rect(bx, by, w * 0.36, h * 0.36, fill=(163, 31, 31))
    rect(bx + w * 0.06, by + h * 0.10, w * 0.24, h * 0.05, fill=(60, 16, 16))
    d.polygon([X(bx + w * 0.10), X(by - h * 0.16), X(bx + w * 0.26),
               X(by - h * 0.16), X(bx + w * 0.22), X(by + h * 0.08),
               X(bx + w * 0.14), X(by + h * 0.08)], fill=WHITE,
              outline=GREY)
    line(bx + w * 0.145, by - h * 0.10, bx + w * 0.175, by - h * 0.045,
         (38, 92, 52), 2.4)
    line(bx + w * 0.175, by - h * 0.045, bx + w * 0.225, by - h * 0.125,
         (38, 92, 52), 2.4)


def scene_boat(x, y, w, h):
    _sky(x, y, w, h, (240, 178, 96), (226, 138, 84))
    rect(x, y + h * 0.56, w, h * 0.44, fill=(36, 78, 104))
    for i in range(4):
        wy = y + h * (0.64 + i * 0.09)
        for j in range(6):
            wx = x + w * ((j * 17 + i * 8) % 92) / 100
            d.arc([X(wx), X(wy), X(wx + w * 0.07), X(wy + h * 0.06)],
                  start=180, end=360, fill=(150, 196, 220),
                  width=max(1, S))
    bx, by = x + w * 0.24, y + h * 0.50
    d.polygon([X(bx), X(by), X(bx + w * 0.52), X(by), X(bx + w * 0.44),
               X(by + h * 0.13), X(bx + w * 0.08), X(by + h * 0.13)],
              fill=(52, 40, 30))
    for i in range(5):
        cx = bx + w * (0.10 + i * 0.085)
        d.ellipse([X(cx - 3.4), X(by - h * 0.10), X(cx + 3.4),
                   X(by - h * 0.10 + 6.8)], fill=(30, 26, 22))


def scene_plateau(x, y, w, h):
    _sky(x, y, w, h, (238, 186, 110), (214, 140, 74))
    d.polygon([X(x), X(y + h * 0.72), X(x + w * 0.4), X(y + h * 0.44),
               X(x + w * 0.72), X(y + h * 0.66), X(x + w), X(y + h * 0.52),
               X(x + w), X(y + h)], fill=(146, 104, 58))
    rect(x, y + h * 0.80, w, h * 0.20, fill=(120, 84, 46))
    for hx, hw in ((0.10, 0.20), (0.42, 0.24), (0.74, 0.18)):
        bx, by = x + w * hx, y + h * 0.94
        rect(bx, by - h * 0.16, w * hw, h * 0.16, fill=(88, 60, 34))
        d.polygon([X(bx - 3), X(by - h * 0.16), X(bx + w * hw / 2),
                   X(by - h * 0.30), X(bx + w * hw + 3), X(by - h * 0.16)],
                  fill=(64, 42, 22))
    # smoke
    d.ellipse([X(x + w * 0.50), X(y + h * 0.10), X(x + w * 0.60),
               X(y + h * 0.24)], fill=(96, 88, 80))
    d.ellipse([X(x + w * 0.55), X(y + h * 0.02), X(x + w * 0.68),
               X(y + h * 0.16)], fill=(110, 102, 94))


def scene_gaza(x, y, w, h):
    _sky(x, y, w, h, (226, 168, 120), (196, 128, 92))
    d.ellipse([X(x + w * 0.80), X(y + h * 0.08), X(x + w * 0.94),
               X(y + h * 0.08 + w * 0.14)], fill=(250, 220, 150))
    bx = x
    for bw, bh in ((30, 40), (20, 58), (26, 34), (18, 50), (30, 44),
                   (22, 62), (28, 38), (20, 48)):
        rect(bx, y + h - bh * h / 110, bw * w / 190, bh * h / 110,
             fill=(74, 62, 54))
        bx += bw * w / 190 + 2
    d.ellipse([X(x + w * 0.30), X(y + h * 0.16), X(x + w * 0.44),
               X(y + h * 0.34)], fill=(88, 80, 74))
    d.ellipse([X(x + w * 0.36), X(y + h * 0.04), X(x + w * 0.54),
               X(y + h * 0.22)], fill=(102, 94, 86))


def scene_durban(x, y, w, h):
    _sky(x, y, w, h, (140, 186, 214), (186, 216, 230))
    rect(x, y + h * 0.74, w, h * 0.26, fill=(52, 110, 140))
    # city hall dome
    cx = x + w * 0.42
    rect(cx - w * 0.20, y + h * 0.50, w * 0.40, h * 0.24, fill=(196, 178, 148))
    d.pieslice([X(cx - w * 0.15), X(y + h * 0.26), X(cx + w * 0.15),
                X(y + h * 0.56)], start=180, end=360, fill=(150, 128, 96))
    rect(cx - 2, y + h * 0.22, 4, h * 0.08, fill=(150, 128, 96))
    for i in range(4):
        rect(cx - w * 0.15 + i * w * 0.085, y + h * 0.56, w * 0.045,
             h * 0.10, fill=(120, 104, 78))
    # ballot check badge
    d.ellipse([X(x + w * 0.74), X(y + h * 0.14), X(x + w * 0.92),
               X(y + h * 0.14 + w * 0.18)], fill=(38, 92, 52))
    line(x + w * 0.785, y + h * 0.235, x + w * 0.815, y + h * 0.275,
         WHITE, 3)
    line(x + w * 0.815, y + h * 0.275, x + w * 0.875, y + h * 0.185,
         WHITE, 3)


SCENES = {
    "drones": scene_drones, "hormuz": scene_hormuz, "storm": scene_storm,
    "kuwait": scene_kuwait, "rally": scene_rally, "brussels": scene_brussels,
    "wellington": scene_wellington, "kim": scene_kim, "tokyo": scene_tokyo,
    "taipei": scene_taipei, "boat": scene_boat, "plateau": scene_plateau,
    "gaza": scene_gaza, "durban": scene_durban,
}

# ---------------------------------------------------------------- map
# Land as (lon_min, lon_max, lat_min, lat_max) rectangles, rasterised to dots.
LAND = [
    (-168, -140, 55, 71), (-140, -110, 42, 70), (-125, -95, 30, 49),
    (-110, -85, 25, 49), (-95, -75, 30, 47), (-85, -70, 25, 40),
    (-88, -79, 25, 31), (-118, -86, 14, 32), (-92, -77, 7, 19),
    (-59, -22, 59, 80),
    (-79, -62, 8, 12), (-75, -50, -5, 8), (-70, -52, -20, -5),
    (-72, -54, -38, -20), (-73, -62, -52, -38),
    (-9, 2, 43, 50), (-5, 8, 48, 55), (-5, 0, 50, 54), (-2, 2, 54, 59),
    (3, 18, 47, 55), (5, 31, 55, 63), (18, 31, 59, 70), (8, 28, 45, 48),
    (19, 29, 40, 46), (10, 20, 38, 44), (23, 36, 35, 42),
    (-17, 3, 15, 32), (3, 32, 12, 32), (32, 43, 12, 31),
    (-17, 12, -18, 4), (12, 28, -35, -5), (28, 41, -26, -5),
    (40, 51, -12, 11), (43, 50, -25, -12),
    (35, 60, 12, 42), (44, 63, 24, 40), (60, 75, 23, 37),
    (72, 80, 8, 21), (75, 88, 20, 28), (61, 75, 29, 37),
    (50, 88, 38, 55), (88, 122, 20, 53), (100, 108, 6, 20),
    (98, 104, -2, 8), (122, 130, 31, 40), (126, 142, 35, 46),
    (130, 140, 31, 38), (95, 107, -6, 5), (107, 119, -8, 2),
    (119, 131, -3, 2), (131, 141, -4, 3), (117, 122, 5, 13),
    (120, 122, 13, 18), (79, 82, 6, 10),
    (30, 60, 55, 68), (60, 120, 55, 72), (120, 180, 55, 75),
    (142, 180, 50, 55),
    (113, 129, -22, -12), (129, 141, -38, -20), (141, 150, -39, -27),
    (146, 154, -27, -19), (167, 173, -45, -38), (174, 178, -41, -34),
    (131, 147, -9, -1),
]

PINS = [  # (number, lon, lat)
    (1, 31, 50), (2, 56, 27), (3, -74, 40), (4, 48, 29), (5, 116, 40),
    (6, 4, 51), (7, 175, -41), (8, 126, 39), (9, 140, 36),
    (10, 121, 25), (11, -16, 28), (12, 9, 10), (13, 34, 31),
    (14, 31, -30),
]


def draw_map(x, y, w, h):
    cols, rows = 118, 40
    lon0, lon1, lat0, lat1 = -180, 180, 78, -58
    for r_ in range(rows):
        lat = lat0 - (lat1 - lat0) * (r_ + 0.5) / rows * -1
        lat = lat0 - (lat0 - lat1) * (r_ + 0.5) / rows
        for c_ in range(cols):
            lon = lon0 + (lon1 - lon0) * (c_ + 0.5) / cols
            for a, b, la, lb in LAND:
                if a <= lon <= b and la <= lat <= lb:
                    cx = x + w * (c_ + 0.5) / cols
                    cy = y + h * (r_ + 0.5) / rows
                    d.ellipse([X(cx - 1.5), X(cy - 1.5), X(cx + 1.5),
                               X(cy + 1.5)], fill=(120, 106, 84))
                    break
    for n, lon, lat in PINS:
        cx = x + w * (lon - lon0) / (lon1 - lon0)
        cy = y + h * (lat0 - lat) / (lat0 - lat1)
        d.ellipse([X(cx - 7.5), X(cy - 7.5), X(cx + 7.5), X(cy + 7.5)],
                  fill=RED, outline=WHITE, width=max(1, S))
        text_c(cx, cy - 5.2, str(n), F(SANS_B, 8.5), WHITE)


# ---------------------------------------------------------------- layout
M = 26                      # margin
CW = 1024 - 2 * M           # content width = 972

# top band
rect(0, 0, 1024, 26, fill=RED)
text_c(512, 6, "49 STORIES · 11 REGIONS · EVERY ONE DATED FRIDAY "
               "27 NOVEMBER 2026", F(COND_B, 12.5), WHITE)

# masthead
text_c(512, 34, "THE FRIDAY LEDGER", F(SERIF_BLACK, 58), INK)
text_c(512, 100, "Friday, the twenty-seventh of November, two thousand "
                 "and twenty-six", F(SERIF_IT, 14), GREY)
line(M, 124, 1024 - M, 124, RULE, 2.2)
line(M, 128, 1024 - M, 128, RULE, 0.8)

# strapline
text_c(512, 136, "155 DRONES OVER UKRAINE · MINES AND MISSILES IN THE "
                 "GULF · A STORM DARKENS THANKSGIVING",
       F(COND_B, 13), DARKRED)

# stat strip
sy = 158
cellw = CW / 6
for i, (num, cap) in enumerate(STATS):
    cx = M + cellw * i + cellw / 2
    text_c(cx, sy, num, F(SERIF_BLACK, 25), INK)
    for j, ln in enumerate(wrap(cap, F(COND_B, 8.5), cellw - 10)):
        text_c(cx, sy + 34 + j * 10.5, ln, F(COND_B, 8.5), GREY)
    if i:
        line(M + cellw * i, sy + 2, M + cellw * i, sy + 50, (196, 186, 168), 1)
line(M, sy + 56, 1024 - M, sy + 56, RULE, 1)

# region bar
ry = 224
text(M, ry, "THE 49 STORIES BY REGION", F(COND_B, 9.5), INK)
by = ry + 13
bx = M
total = sum(c for _, c, _ in REGIONS)
for label, count, col in REGIONS:
    wseg = CW * count / total
    rect(bx, by, wseg - 1.5, 20, fill=col)
    text_c(bx + (wseg - 1.5) / 2, by + 5, f"{label} {count}",
           F(COND_B, 8.5), WHITE)
    bx += wseg

# timeline
ty = 264
text(M, ty, "THE DAY IN WIRES (UTC)", F(COND_B, 9.5), INK)
line(M, ty + 13, 1024 - M, ty + 13, RULE, 0.8)
colw = CW / 5
for idx, (tm, ev) in enumerate(TIMELINE):
    cx = M + colw * (idx % 5)
    cy = ty + 20 + (idx // 5) * 36
    text(cx, cy, tm + " GMT", F(SANS_B, 10), RED)
    block(cx, cy + 12.5, ev, F(SANS, 9), colw - 12, 11)

# heroes
hy = 352
hw = (CW - 24) / 3
for i, hz in enumerate(HEROES):
    hx = M + i * (hw + 12)
    SCENES[hz["scene"]](hx, hy, hw, 74)
    ky = hy + 80
    text(hx, ky, f"{hz['n']} · {hz['region']}", F(COND_B, 9.5), DARKRED)
    chip(hx + hw, ky - 1, hz["chip"], 52)
    yy = block(hx, ky + 15, hz["head"], F(SERIF_BOLD, 17.5), hw, 20)
    block(hx, yy + 3, hz["body"], F(SANS, 9.5), hw, 12.5, max_lines=5)
    text(hx, hy + 188, "SOURCE: " + hz["src"], F(COND, 7.5), GREY)
    if i:
        line(hx - 6, hy, hx - 6, hy + 196, (196, 186, 168), 1)
line(M, hy + 198, 1024 - M, hy + 198, RULE, 1)

# pictured cards: two rows of six (cards 4-9, then 10-14 + legend)
cy0 = hy + 208
cw6 = (CW - 5 * 9) / 6
ch = 106


def card(cx, cyy, cd):
    SCENES[cd["scene"]](cx, cyy, cw6, 34)
    text(cx, cyy + 38, f"{cd['n']} · {cd['region']}", F(COND_B, 7.5),
         DARKRED)
    chip(cx + cw6, cyy + 37, cd["chip"], 40)
    yy = block(cx, cyy + 49, cd["head"], F(COND_B, 11), cw6 - 2, 12.5)
    block(cx, yy + 2, cd["body"], F(SANS, 8.5), cw6 - 2, 10.5,
          max_lines=3)


for r_ in range(2):
    for c_ in range(6):
        idx = r_ * 6 + c_
        cx = M + c_ * (cw6 + 9)
        cyy = cy0 + r_ * (ch + 6)
        if idx < len(CARDS):
            card(cx, cyy, CARDS[idx])
        else:  # legend cell
            rect(cx, cyy, cw6, ch, outline=RULE, width=1)
            text(cx + 7, cyy + 7, "READING THE PAGE", F(COND_B, 9), INK)
            block(cx + 7, cyy + 21,
                  "REPORTED — wire-confirmed. CLAIM — one side's "
                  "account. Times are GMT; sources are named on "
                  "every panel.", F(SANS, 8.5), cw6 - 14, 10.5)

# bottom row: map (left) + date check (right)
byy = cy0 + 2 * ch + 18
text(M, byy, "THE 14 PICTURED STORIES, PINNED", F(COND_B, 9.5), INK)
draw_map(M, byy + 14, 556, 92)
dx = M + 580
dw = 1024 - M - dx
rect(dx, byy - 2, dw, 108, outline=RULE, width=1)
text(dx + 9, byy + 6, "DATE CHECK — BIG STORIES THAT ARE NOT FRIDAY'S",
     F(COND_B, 9.5), RED)
dyy = byy + 22
for item in DATECHECK:
    dyy = block(dx + 9, dyy, "· " + item, F(SANS, 9), dw - 18, 12) + 3

# also list
ay = byy + 110
text(M, ay, "ALSO ON FRIDAY 27 NOVEMBER", F(COND_B, 9.5), INK)
line(M, ay + 13, 1024 - M, ay + 13, RULE, 0.8)
acolw = CW / 3
for idx, (n, s) in enumerate(ALSO):
    cx = M + acolw * (idx // 12)
    yy = ay + 19 + (idx % 12) * 8.6
    text(cx, yy, f"{n}. {s}", F(SANS, 7.5), INK)

img = img.resize((1024, 1024), Image.LANCZOS)
img.save(OUT, optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes")
