#!/usr/bin/env python3
"""Render the Saturday 5 December 2026 front page (family A, 36 stories)."""
import math
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
TEAL = (11, 48, 52)
TEAL2 = (16, 74, 78)
CREAM = (250, 246, 236)
PAPER = (255, 252, 244)
INK = (24, 26, 30)
RED = (178, 32, 40)
GOLD = (214, 154, 44)
MUT = (92, 96, 104)
FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size):
    return ImageFont.truetype(FD + name, size)
SERIF = lambda s: F("DejaVuSerif-Bold.ttf", s)
SANS = lambda s: F("DejaVuSans.ttf", s)
BOLD = lambda s: F("DejaVuSans-Bold.ttf", s)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

def wrap(text, font, width):
    lines, cur = [], ""
    for word in text.split():
        t = (cur + " " + word).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines

def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

def para(x, y, s, font, width, fill=INK, leading=None, max_lines=3):
    leading = leading or int(font.size * 1.22)
    lines = wrap(s, font, width)
    for i, line in enumerate(lines[:max_lines]):
        text(x, y + i * leading, line, font, fill)
    return y + min(len(lines), max_lines) * leading

def pill(x, y, label):
    col = {"CONFIRMED": (22, 110, 66), "REPORTED": (176, 112, 18),
           "CLAIM": (150, 40, 90), "4 DEC": (90, 90, 110)}[label]
    w = d.textlength(label, font=BOLD(9)) + 12
    d.rounded_rectangle([x, y, x + w, y + 15], 7, fill=col)
    text(x + w / 2, y + 7, label, BOLD(9), (255, 255, 255), "ma")
    return x + w

def badge(x, y, n):
    d.ellipse([x, y, x + 24, y + 24], fill=RED, outline=(255, 255, 255), width=2)
    text(x + 12, y + 12, str(n), BOLD(12), (255, 255, 255), "mm")

def scene(x, y, w, h, kind, sky, ground):
    d.rectangle([x, y, x + w, y + h], fill=sky)
    d.rectangle([x, y + h * 0.72, x + w, y + h], fill=ground)
    cx, cy = x + w / 2, y + h / 2
    sun = (246, 196, 84)
    if kind == "fire":
        d.rounded_rectangle([cx - w*.30, y + h*.22, cx + w*.30, y + h*.86], 26, fill=(38, 34, 36))
        for i, fx in enumerate((-0.16, -0.05, 0.07, 0.17)):
            fh = h * (0.34 + 0.09 * (i % 2))
            d.polygon([(cx + fx*w - 9, y + h*.84), (cx + fx*w, y + h*.84 - fh),
                       (cx + fx*w + 9, y + h*.84)], fill=(232, 96, 32) if i % 2 else (246, 170, 44))
        d.ellipse([x + 8, y + 6, x + 30, y + 28], fill=sun)
    elif kind == "ballot":
        d.rectangle([cx - 26, cy - 2, cx + 26, cy + h*.34], fill=(240, 238, 230), outline=INK, width=2)
        d.rectangle([cx - 26, cy - 2, cx + 26, cy + 8], fill=RED)
        d.ellipse([cx - 11, y + 8, cx + 11, y + 30], fill=(52, 120, 190), outline=(255,255,255), width=2)
        for i in range(4):
            px = x + 14 + i * (w - 28) / 3
            d.ellipse([px - 5, y + h*.66, px + 5, y + h*.66 + 10], fill=(70, 52, 44))
            d.line([px, y + h*.66 + 10, px, y + h*.88], fill=(70, 52, 44), width=4)
    elif kind == "barrage":
        for i in range(6):
            bx = x + 6 + i * (w - 12) / 6
            bh = h * (0.30 + 0.11 * ((i * 37) % 3) / 2)
            d.rectangle([bx, y + h - bh, bx + (w-12)/6 - 4, y + h], fill=(44, 48, 66))
            for r in range(3):
                d.rectangle([bx + 4, y + h - bh + 6 + r * 11, bx + 9, y + h - bh + 11 + r * 11], fill=(250, 214, 120))
        for i in range(5):
            px, py = x + 18 + i * (w - 36) / 4, y + 12 + (i % 2) * 13
            d.line([px - 8, py, px + 8, py], fill=(20, 20, 26), width=3)
            d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED)
            d.line([px - 14, py + 9, px - 4, py + 2], fill=(255, 170, 80), width=2)
    elif kind == "jet":
        d.polygon([(cx - w*.34, cy + 6), (cx + w*.10, cy - h*.22), (cx + w*.36, cy - 2),
                   (cx + w*.08, cy + 4), (cx + w*.20, cy + h*.24), (cx - w*.02, cy + h*.16),
                   (cx - w*.20, cy + h*.26)], fill=(210, 218, 226), outline=INK)
        d.ellipse([cx + w*.05, cy - h*.16, cx + w*.20, cy - h*.02], fill=(70, 130, 180))
        for i in range(4):
            wy = y + h*.80 + i * 5
            d.arc([x + 8 + i * 22, wy, x + 52 + i * 22, wy + 12], 180, 360, fill=(240,248,255), width=2)
    elif kind == "missile":
        for i in range(5):
            bx = x + 8 + i * (w - 16) / 5
            bh = h * (0.34 + 0.10 * (i % 3) / 2)
            d.rectangle([bx, y + h - bh, bx + (w-16)/5 - 5, y + h], fill=(226, 214, 188), outline=(150,138,112))
        d.arc([x + w*.08, y + 4, x + w*.92, y + h*.95], 200, 335, fill=(255, 190, 90), width=3)
        d.ellipse([cx + w*.22, y + 8, cx + w*.22 + 22, y + 30], fill=(245, 140, 50))
        d.ellipse([cx + w*.22 + 6, y + 14, cx + w*.22 + 16, y + 24], fill=(255, 230, 160))
    elif kind == "ship":
        d.polygon([(cx - w*.36, cy + h*.18), (cx + w*.36, cy + h*.18), (cx + w*.24, cy + h*.36),
                   (cx - w*.24, cy + h*.36)], fill=(52, 62, 78))
        d.rectangle([cx - w*.28, cy - h*.02, cx + w*.20, cy + h*.18], fill=(168, 60, 48))
        d.rectangle([cx + w*.20, cy - h*.24, cx + w*.30, cy + h*.18], fill=(238, 238, 232), outline=INK)
        d.polygon([(cx - w*.18, cy - h*.02), (cx - w*.10, cy - h*.34), (cx - w*.02, cy - h*.02)], fill=(246, 150, 48))
        d.line([x + 4, y + h*.86, x + w - 4, y + h*.86], fill=(240, 248, 255), width=2)
    elif kind == "mine":
        d.polygon([(x + 4, y + h), (cx - w*.08, y + h*.16), (cx + w*.18, y + h)], fill=(122, 96, 74))
        d.polygon([(cx - w*.02, y + h), (cx + w*.30, y + h*.30), (x + w - 4, y + h)], fill=(150, 118, 86))
        d.polygon([(cx - w*.16, y + h*.34), (cx - w*.08, y + h*.16), (cx, y + h*.34)], fill=(245, 245, 240))
        d.rectangle([cx - 13, y + h*.62, cx + 13, y + h*.92], fill=(30, 26, 24))
        d.line([cx + w*.30, y + h*.30, cx + w*.30, y + h*.58], fill=INK, width=3)
        d.rectangle([cx + w*.30 - 9, y + h*.58, cx + w*.30 + 9, y + h*.72], fill=GOLD, outline=INK)
    elif kind == "coin":
        pts = [(x + 10 + i * (w - 20) / 6, y + h*.30 + (i * i) * h*.011) for i in range(7)]
        d.line(pts, fill=RED, width=4)
        for px, py in pts:
            d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED)
        d.ellipse([cx - 24, y + 6, cx + 24, y + 54], fill=(246, 178, 52), outline=(170, 116, 20), width=3)
        text(cx, y + 29, "B", BOLD(30), (120, 76, 8), "ma")
    elif kind == "pylon":
        for s in (-1, 1):
            d.line([cx + s * w*.20, y + h, cx, y + h*.14], fill=(30, 32, 40), width=4)
        for i, fy in enumerate((0.24, 0.42, 0.60)):
            d.line([cx - w*(.30 - i*.05), y + h*fy, cx + w*(.30 - i*.05), y + h*fy], fill=(30,32,40), width=3)
        d.line([x + 4, y + h*.20, cx - w*.30, y + h*.24], fill=(30,32,40), width=2)
        d.line([cx + w*.30, y + h*.24, x + w - 4, y + h*.18], fill=(30,32,40), width=2)
        d.ellipse([x + w - 34, y + 7, x + w - 12, y + 29], fill=(238, 240, 246))
    elif kind == "podium":
        d.polygon([(cx - 30, y + h*.92), (cx + 30, y + h*.92), (cx + 20, y + h*.46), (cx - 20, y + h*.46)],
                  fill=(96, 64, 40), outline=INK)
        d.ellipse([cx - 12, y + h*.12, cx + 12, y + h*.12 + 24], fill=(214, 172, 140), outline=INK)
        d.line([cx - 20, y + h*.46, cx - 4, y + h*.30], fill=INK, width=3)
        d.ellipse([cx - 9, y + h*.26, cx + 1, y + h*.26 + 10], fill=INK)
        for i in range(3):
            d.arc([cx + 16 + i*9, y + h*.24 - i*7, cx + 34 + i*9, y + h*.44 + i*7], -55, 55, fill=RED, width=2)
    elif kind == "plant":
        d.rectangle([cx - w*.30, cy, cx + w*.10, y + h*.92], fill=(196, 200, 206), outline=INK)
        d.rectangle([cx + w*.14, y + h*.30, cx + w*.24, y + h*.92], fill=(170, 176, 184), outline=INK)
        d.ellipse([cx - 20, y + 6, cx + 26, y + 48], fill=(90, 90, 98))
        d.ellipse([cx - 6, y + 16, cx + 14, y + 36], fill=(246, 150, 60))
        text(cx, cy + h*.20, "rad ok", BOLD(9), (22, 110, 66), "ma")
    elif kind == "gavel":
        d.rectangle([x + 10, y + h*.78, x + w - 10, y + h*.88], fill=(96, 64, 40))
        d.rounded_rectangle([cx - 34, cy - 16, cx + 6, cy + 8], 6, fill=(140, 92, 52), outline=INK)
        d.line([cx, cy, cx + w*.30, y + h*.76], fill=(140, 92, 52), width=7)
        for i in range(3):
            bx = x + 14 + i * (w - 28) / 2
            d.line([bx, y + 8, bx, y + h*.70], fill=(120, 124, 134), width=3)
    else:
        for i, col in enumerate((RED, TEAL2, GOLD, (52, 90, 160))):
            fx = x + 16 + i * (w - 32) / 3
            d.line([fx, y + 10, fx, y + h*.90], fill=INK, width=3)
            d.polygon([(fx, y + 10), (fx + 26, y + 17), (fx, y + 25)], fill=col)
        d.rectangle([x + 8, y + h*.78, x + w - 8, y + h*.90], fill=(238, 234, 222), outline=INK)

HEROES = [
    (1, "CHINA · DISASTER", "CONFIRMED", "fire", (250, 214, 170), (120, 84, 60),
     "Fujian tunnel truck fire kills 26",
     "A Fujian tunnel truck fire left 26 people dead.",
     "WHY: the day's deadliest single incident.", "wire reports"),
    (2, "GAMBIA · ELECTION", "CONFIRMED", "ballot", (186, 224, 238), (226, 196, 140),
     "Gambia votes with marbles; Barrow seeks 3rd term",
     "1.15M voters, 7 candidates, marble drums decide it.",
     "WHY: a rare marble ballot tests a third-term bid.", "wire reports"),
    (3, "UKRAINE · WAR", "CONFIRMED", "barrage", (38, 46, 78), (30, 34, 52),
     "123 drones, 25 missiles hit Kyiv and Kaniv; 4 killed",
     "Overnight barrage on Kyiv and Kaniv killed 4 people.",
     "WHY: one of the largest combined salvos in weeks.", "wire reports"),
]
CARDS = [
    (4, "USA · JUSTICE", "CONFIRMED", "gavel", (232, 226, 210), (170, 150, 120),
     "Fort Hood: Hasan firing squad set 1pm CST",
     "First since 1961; 2009 attack killed 13. Scheduled.", "wire"),
    (5, "HORMUZ · MILITARY", "CLAIM", "jet", (170, 214, 240), (52, 110, 160),
     "US F-16 down off Oman; pilot rescued",
     "Pilot ejected; drone boat rescue. See No.18.", "officials"),
    (6, "SAUDI · WAR", "REPORTED", "missile", (44, 52, 92), (214, 188, 150),
     "Houthi missile downed over Riyadh, 3rd night",
     "Missile intercepted over the capital, third night.", "wire"),
    (7, "RED SEA · SHIPPING", "REPORTED", "ship", (176, 220, 238), (52, 110, 160),
     "Farasan pier hit, limited damage",
     "Pier hit; damage reported limited.", "wire"),
    (8, "PAKISTAN · ATTACK", "REPORTED", "mine", (196, 220, 240), (150, 118, 86),
     "Reko Diq mine attack: 5 killed, hostages held",
     "24-30 hostages incl. foreigners; 950+ secured.", "wire"),
    (9, "MARKETS · CRYPTO", "REPORTED", "coin", (240, 232, 206), (214, 200, 170),
     "Bitcoin below $50k, near $41-45k intraday",
     "Quantum/AI encryption fears drove the sell-off.", "markets"),
    (10, "UKRAINE · ENERGY", "CONFIRMED", "pylon", (52, 60, 92), (40, 44, 62),
     "Ukraine faces all-day power cuts",
     "Grid strikes forced all-day cuts.", "wire"),
    (11, "UAE · SHIPPING", "REPORTED", "ship", (250, 206, 160), (52, 110, 160),
     "Tankers hit, on fire off Fujairah",
     "Tankers hit and burning off Fujairah, near Hormuz.", "wire"),
    (12, "QATAR · DIPLOMACY", "REPORTED", "flags", (206, 232, 240), (220, 206, 178),
     "Doha Forum opens amid Iran-US stalemate",
     "Araghchi attends; Iran-US talks deadlocked.", "wire"),
    (13, "RUSSIA · INCIDENT", "REPORTED", "plant", (214, 222, 232), (160, 166, 174),
     "Sarov explosion kills 5; radiation normal",
     "Five dead; radiation readings reported normal.", "wire"),
    (14, "USA · POLITICS", "REPORTED", "podium", (222, 232, 246), (190, 196, 210),
     "Waltz named White House press secretary",
     "Waltz was named to the White House press podium.", "wire"),
]
ALSO = [
    (15, "GAMBIA", "REPORTED", "Barrow's third-term bid is the vote's big question."),
    (16, "GAMBIA", "CONFIRMED", "Seven candidates; a marble in a drum is the ballot."),
    (17, "UKRAINE", "CLAIM", "Kaniv dam hit, traffic closed - claimed only."),
    (18, "HORMUZ", "CLAIM", "F-16 cause disputed: Iran friendly-fire claim vs US SAM belief."),
    (19, "PAKISTAN", "REPORTED", "Reko Diq: 950+ people secured after the attack."),
    (20, "PAKISTAN", "REPORTED", "Hostages estimated at about 24-30, including foreigners."),
    (21, "LEBANON", "REPORTED", "Hezbollah's Qassem launches a protest campaign."),
    (22, "CYBER", "CLAIM", "China-linked hackers claim Artex breach; China denies it."),
    (23, "CRYPTO", "REPORTED", "Quantum/AI fears, not one price, explain the slide."),
    (24, "UKRAINE", "CONFIRMED", "Grid strikes caused the all-day power cuts."),
    (25, "QATAR", "REPORTED", "Doha: Araghchi present, stalemate unbroken."),
    (26, "RUSSIA", "REPORTED", "Sarov radiation readings reported normal."),
    (27, "USA", "CONFIRMED", "Background: the 2009 Fort Hood attack killed 13 people."),
    (28, "HORMUZ", "REPORTED", "Tanker fires raise Hormuz shipping risk."),
    (29, "GAMBIA", "CONFIRMED", "Scale: 1.15M registered marble-ballot voters."),
    (30, "UKRAINE", "CONFIRMED", "Salvo: 123 drones plus 25 cruise missiles."),
    (31, "SAUDI", "REPORTED", "Third straight night of fire toward Riyadh."),
    (32, "HORMUZ", "REPORTED", "A drone boat recovered the ejected F-16 pilot."),
    (33, "USA", "4 DEC", "Bolton: 6 months prison - 4 Dec final, not a lead."),
    (34, "USA", "4 DEC", "US jobs -6,000 in Nov - 4 Dec final, not a lead."),
    (35, "TUNISIA", "4 DEC", "23 migrants dead - 4 Dec story, not a lead."),
    (36, "USA", "CONFIRMED", "1pm CST: first US military execution since 1961."),
]
KPIS = [("26", "dead, Fujian"), ("1.15M", "Gambia voters"), ("123", "drones overnight"),
        ("4", "killed Kyiv/Kaniv"), ("1961", "last US execution"),
        ("3rd", "night over Riyadh"), ("5 + ~30", "Reko Diq toll/hostages")]

# masthead
d.rectangle([0, 0, W, 92], fill=TEAL)
d.rectangle([0, 92, W, 96], fill=GOLD)
text(16, 8, "THE WORLD IN ONE DAY  ·  ILLUSTRATED FRONT PAGE", BOLD(12), GOLD)
text(16, 26, "Saturday 5 December 2026", SERIF(42), (255, 252, 244))
d.rounded_rectangle([842, 12, 1008, 80], 8, outline=GOLD, width=2)
text(925, 18, "36 STORIES", BOLD(20), (255, 252, 244), "ma")
text(925, 46, "14 PICTURED · 6 REGIONS", BOLD(11), GOLD, "ma")
# ticker
d.rectangle([0, 96, W, 120], fill=RED)
text(512, 101, "BREAKING  ·  Fujian tunnel fire kills 26  ·  Gambia marble vote  ·  123 drones over Ukraine  ·  F-16 down near Hormuz",
     BOLD(13), (255, 255, 255), "ma")

# heroes
for i, (n, kick, st, kind, sky, gnd, head, deck, why, src) in enumerate(HEROES):
    x = 12 + i * 337
    d.rounded_rectangle([x, 128, x + 325, 318], 8, fill=PAPER, outline=(206, 198, 182))
    scene(x + 6, 134, 313, 86, kind, sky, gnd)
    badge(x + 12, 140, n)
    text(x + 10, 224, kick, BOLD(10), RED)
    pill(x + 325 - 10 - (d.textlength(st, font=BOLD(9)) + 12), 222, st)
    yy = para(x + 10, 240, head, BOLD(16), 305, INK, 19, 2)
    yy = para(x + 10, yy + 3, deck, SANS(11), 305, MUT, 13, 2)
    text(x + 10, 303, why, BOLD(10), TEAL2)

# KPI strip
d.rectangle([12, 326, 1012, 372], fill=TEAL)
for i, (big, small) in enumerate(KPIS):
    x = 12 + i * 1000 / 7
    if i:
        d.line([x, 332, x, 366], fill=(70, 110, 112), width=1)
    text(x + 71, 330, big, BOLD(20), GOLD, "ma")
    text(x + 71, 354, small, SANS(10), (240, 244, 240), "ma")

# map (left) + pictured cards (right)
MX, MY, MW, MH = 12, 380, 300, 338
d.rounded_rectangle([MX, MY, MX + MW, MY + MH], 8, fill=(18, 58, 84))
text(MX + 12, MY + 8, "WORLD MAP — PINS MATCH STORY NUMBERS", BOLD(10), GOLD)
LAND = (196, 214, 178)
def poly(pts):
    d.polygon([(MX + 10 + px * (MW - 20), MY + 34 + py * (MH - 74)) for px, py in pts], fill=LAND)
poly([(0.02,0.18),(0.16,0.06),(0.30,0.10),(0.32,0.26),(0.24,0.38),(0.18,0.34),(0.10,0.42),(0.04,0.32)])  # N America
poly([(0.20,0.46),(0.30,0.48),(0.32,0.66),(0.26,0.88),(0.21,0.78),(0.18,0.58)])  # S America
poly([(0.44,0.16),(0.56,0.10),(0.60,0.24),(0.52,0.32),(0.45,0.28)])  # Europe
poly([(0.46,0.36),(0.60,0.34),(0.64,0.52),(0.56,0.76),(0.49,0.62),(0.45,0.48)])  # Africa
poly([(0.60,0.12),(0.86,0.08),(0.96,0.24),(0.88,0.40),(0.74,0.44),(0.66,0.34),(0.60,0.26)])  # Asia
poly([(0.70,0.46),(0.78,0.48),(0.76,0.62),(0.71,0.56)])  # SE Asia
poly([(0.82,0.66),(0.95,0.64),(0.96,0.80),(0.84,0.82)])  # Australia
PINS = {1:(0.88,0.38),2:(0.42,0.47),3:(0.58,0.24),4:(0.16,0.32),5:(0.68,0.34),6:(0.59,0.42),
        7:(0.55,0.52),8:(0.73,0.38),9:(0.35,0.30),10:(0.53,0.17),11:(0.70,0.46),12:(0.63,0.50),
        13:(0.74,0.15),14:(0.25,0.25)}
for n, (px, py) in PINS.items():
    cx, cy = MX + 10 + px * (MW - 20), MY + 34 + py * (MH - 74)
    d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=RED, outline=(255,255,255), width=1)
    text(cx, cy - 6, str(n), BOLD(10), (255, 255, 255), "ma")
text(MX + 12, MY + MH - 30, "9 = Bitcoin (global markets, pin in Atlantic).", SANS(10), (220, 232, 240))
text(MX + 12, MY + MH - 16, "Schematic map; pins are approximate.", SANS(10), (220, 232, 240))

for i, (n, kick, st, kind, sky, gnd, head, deck, src) in enumerate(CARDS):
    col, row = i % 3, i // 3
    x, y = 322 + col * 232, 380 + row * 86
    d.rounded_rectangle([x, y, x + 224, y + 80], 7, fill=PAPER, outline=(206, 198, 182))
    scene(x + 5, y + 5, 62, 70, kind, sky, gnd)
    badge(x + 8, y + 8, n)
    text(x + 72, y + 5, kick, BOLD(8), RED)
    para(x + 72, y + 17, head, BOLD(11), 146, INK, 13, 2)
    para(x + 72, y + 42, deck, SANS(9), 146, MUT, 11, 2)
    pill(x + 72, y + 64, st)
    text(x + 218, y + 66, src, SANS(8), MUT, "ra")
# legend slot (12th grid cell)
x, y = 322 + 2 * 232, 380 + 3 * 86
d.rounded_rectangle([x, y, x + 224, y + 80], 7, fill=TEAL)
text(x + 10, y + 7, "HOW TO READ THIS PAGE", BOLD(11), GOLD)
para(x + 10, y + 26, "Pills mark certainty. CLAIM = disputed. Numbers run 1-36; map pins match 1-14.",
     SANS(10), 204, (240, 244, 240), 13, 3)

# ALSO band, two columns
d.rectangle([12, 726, 1012, 960], fill=(32, 34, 40))
text(22, 732, "ALSO TODAY — NUMBERED, WITH STATUS (15-36)", BOLD(13), GOLD)
for i, (n, reg, st, body) in enumerate(ALSO):
    col, row = i // 11, i % 11
    x, y = 22 + col * 498, 754 + row * 18.6
    d.ellipse([x, y, x + 19, y + 19], fill=GOLD)
    text(x + 9.5, y + 10, str(n), BOLD(10), INK, "mm")
    text(x + 24, y + 3, reg, BOLD(9), (150, 200, 204))
    para(x + 86, y + 2, body, SANS(10.5), 330, (242, 240, 234), 12, 1)
    pill(x + 424, y + 2, st)

# date check + footer
d.rectangle([12, 968, 1012, 1012], fill=PAPER, outline=RED, width=2)
text(22, 972, "DATE CHECK:", BOLD(12), RED)
text(122, 972, "Bolton, US jobs -6,000 and Tunisia migrants are 4 December finals - kept in ALSO (33-35), out of the leads.",
     SANS(11), INK)
text(22, 990, "Hormuz cause and Kaniv dam are CLAIM, not settled fact. Sources: wire reports, officials and market data, cross-checked 5 Dec.",
     SANS(11), INK)

img.save("entry.png")
print("wrote entry.png", img.size, "stories", len(HEROES) + len(CARDS) + len(ALSO),
      "pictured", len(HEROES) + len(CARDS))
