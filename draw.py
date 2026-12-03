#!/usr/bin/env python3
"""Render the news-image-20261203 entry: one 1024x1024 broadsheet.

Dev-machine only (Pillow). Deterministic: fixed strings, no clock, no
network. Writes assets/entry.png next to this file.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "assets", "entry.png")
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

PAPER = (247, 243, 232)
INK = (17, 20, 24)
RED = (193, 18, 31)
NAVY = (15, 42, 74)
OCHRE = (217, 142, 0)
SLATE = (91, 100, 112)
LIGHT_SLATE = (203, 210, 216)
PALE_BLUE = (214, 226, 238)
WHITE = (255, 255, 255)
CREAM = (250, 246, 236)

W, H = 1024, 1024


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def badge(draw, x, y, label, fill):
    fnt = SANS_B(9)
    w = draw.textlength(label, font=fnt) + 10
    draw.rounded_rectangle([x, y, x + w, y + 15], radius=3, fill=fill)
    draw.text((x + 5, y + 2), label, font=fnt, fill=WHITE)
    return w


def num_disc(draw, x, y, n, r=11, fill=RED):
    draw.ellipse([x - r, y - r, x + r, y + r], fill=fill, outline=WHITE, width=2)
    fnt = SANS_B(11)
    t = str(n)
    draw.text((x - draw.textlength(t, font=fnt) / 2, y - 8), t, font=fnt, fill=WHITE)


# --- schematic world map (stylised, not to scale) ---
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 70),
     (-75, 62), (-60, 55), (-55, 47), (-70, 42), (-80, 32), (-90, 21),
     (-97, 16), (-105, 20), (-115, 30), (-125, 40), (-145, 60), (-165, 60)],
    [(-80, 10), (-60, 5), (-50, -5), (-35, -8), (-40, -20), (-50, -30),
     (-60, -40), (-70, -50), (-73, -35), (-75, -20), (-80, -5)],
    [(-10, 36), (-5, 43), (0, 50), (5, 58), (10, 57), (18, 55), (25, 60),
     (30, 62), (28, 70), (20, 70), (10, 62), (5, 55), (-2, 50), (-8, 43),
     (-10, 38)],
    [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (30, 31), (35, 28),
     (43, 12), (51, 10), (48, 0), (40, -10), (35, -20), (30, -30),
     (20, -35), (15, -28), (12, -18), (9, -5), (9, 4), (-8, 4), (-15, 10)],
    [(30, 62), (40, 70), (60, 72), (80, 73), (100, 76), (120, 72),
     (140, 72), (160, 70), (170, 66), (162, 60), (158, 52), (142, 45),
     (140, 38), (128, 35), (122, 30), (110, 20), (105, 10), (100, 8),
     (92, 16), (88, 22), (80, 15), (77, 8), (72, 20), (66, 25), (60, 25),
     (52, 28), (48, 30), (43, 36), (40, 42), (35, 45), (30, 50)],
    [(113, -22), (114, -30), (120, -34), (130, -32), (140, -38), (150, -37),
     (153, -27), (146, -19), (142, -11), (135, -12), (130, -13),
     (122, -14), (114, -21)],
]
# (number, lon, lat, legend text)
PINS = [
    (1, 77, 28, "NEW DELHI — India votes today"),
    (2, -16, 18, "MAURITANIA — 100+ feared dead"),
    (3, 30.5, 50.5, "KYIV — embassy hit, 24 killed"),
    (4, 116, 40, "BEIJING — Kim leaves for home"),
    (5, -0.1, 51.5, "LONDON — arrests; glasses ban"),
    (6, 6, 46, "GENEVA — Gukesh draws Game 7"),
    (7, -77, 39, "WASHINGTON — court; Epstein bill"),
    (8, 56, 26, "HORMUZ — Brent above $96"),
    (9, 72.8, 19, "MUMBAI — Sensex −852"),
    (10, 46.7, 24.6, "RIYADH — rain warnings"),
    (11, 7.5, 9, "ABUJA — N66.46trn budget"),
    (12, -57.6, -25.3, "ASUNCION — ex-first lady charged"),
]

LEADS = [
    ("RAJYA SABHA VOTES TODAY", "INDIA", "OFFICIAL",
     "Upper house decides the 132nd Amendment.",
     "163 to pass of 244"),
    ("100+ FEARED DEAD OFF MAURITANIA", "W. AFRICA", "REPORT",
     "Migrant boat sinks; count still under way.",
     "NDTV + BBC, 01:10"),
    ("KYIV EMBASSY HIT, 24 KILLED", "UKRAINE", "REPORT",
     "German embassy damaged in Russian strikes.",
     "BBC, 02:39"),
    ("KIM HEADS HOME TODAY", "CHINA", "EXPECTED",
     "Train left Beijing; due in Pyongyang today.",
     "S. Korea intel"),
    ("UK ARRESTS TWO OVER IRAN", "BRITAIN", "OFFICIAL",
     "Pair held on suspicion of assisting Iran.",
     "BBC, 05:06"),
    ("AAP MLAs QUIT FOR BJP", "INDIA", "REPORT",
     "Two more defect ahead of Punjab 2027 polls.",
     "The Hindu, 01:38"),
    ("GUKESH DRAWS GAME 7", "CHESS", "REPORT",
     "Holds Sindarov but still trails 2.5–4.5.",
     "India Today, 00:09"),
    ("NASA GROWS SPACE GREENS", "SCIENCE", "REPORT",
     "Strawberries, cucumbers, melons in chambers.",
     "Times of India"),
    ("US COURT WEIGHS GUN BANS", "USA", "REPORT",
     "Supreme Court hears state assault-rifle bans.",
     "Reported today"),
    ("UK BANS SMART GLASSES", "BRITAIN", "OFFICIAL",
     "Parliament bars them over privacy.",
     "Reported today"),
    ("WOMEN'S TROPHY FIXTURES OUT", "CRICKET", "OFFICIAL",
     "2027 schedule set; India open vs England.",
     "The Hindu, 03:03"),
    ("BRENT ABOVE $96", "ENERGY", "REPORT",
     "Hormuz fears lift oil; tanker hit 2 Dec.",
     "Jagran Josh"),
]

GRID = [
    "Kharge: coercion on bills; Shah hits back",
    "JD(U) MLA Anant Singh backs the Bills",
    "Modi appeals for unanimous RS vote",
    "Rajya Sabha adjourned till 11am; vote today",
    "Nigeria Senate passes N66.46trn budget",
    "Senate orders CBN audit of bank charges",
    "Dangote shares −10% after record IPO debut",
    "Greece to move migrants to Rwanda in April",
    "S. Africa probes funeral scam; 122 bodies",
    "S. Africa names Nigerians in car fraud probe",
    "58% of GBV survivors silent as EU acts",
    "Saudi Arabia: 13 rain warnings for 3 Dec",
    "US opposes renaming John Wayne Airport",
    "UK nursery pays £221,500 to abused children",
    "Ogun nurses begin seven-day strike",
    "Atiku pledges to release Osun LG funds",
    "NBA demands probe into Oyo chairman death",
    "Court bars EFCC from arresting Archbishop",
    "Google Pixel 11 is now cheaper",
    "Gunmaaster G9 box office, Day 6",
    "SMAT: Abhishek run-fest; Punjab down Mumbai",
    "Jitesh stars for Baroda in SMAT run-fest",
    "Barcelona vs Atlético Madrid tonight",
    "BJP MLA's son accused of wedding shooting",
    "Paraguay ex-first lady charged over Ueno",
    "Tata–Air India ₹11,500cr after ₹22,238cr loss",
    "Epstein bill reaches Trump (Senate 2 Dec)",
]


def draw_masthead(d):
    d.rectangle([0, 0, W, 76], fill=PAPER)
    d.rectangle([0, 0, W, 6], fill=RED)
    d.text((16, 14), "THE WORLD IN ONE DAY", font=SERIF_B(44), fill=INK)
    d.text((W - 16 - d.textlength("THURSDAY EDITION", font=SANS_B(13)),
            30), "THURSDAY EDITION", font=SANS_B(13), fill=RED)
    d.text((16, 62), "One picture of the world's news — every story first reported or happening today",
           font=SANS(11), fill=SLATE)
    d.line([16, 74, W - 16, 74], fill=INK, width=1)


def draw_datebar(d):
    d.rectangle([0, 76, W, 110], fill=INK)
    d.text((16, 83), "THURSDAY 3 DECEMBER 2026", font=SANS_B(24), fill=WHITE)
    d.text((W - 16 - d.textlength("40 STORIES  •  11 REGIONS  •  14 FIELDS", font=SANS_B(13)),
            88), "40 STORIES  •  11 REGIONS  •  14 FIELDS", font=SANS_B(13), fill=OCHRE)


def draw_strip(d):
    d.rectangle([0, 110, W, 130], fill=NAVY)
    d.text((16, 115), "RAJYA SABHA VOTES TODAY  •  KIM DUE HOME  •  100+ FEARED DEAD OFF MAURITANIA  •  KYIV EMBASSY HIT",
           font=SANS_B(11), fill=WHITE)


def draw_hero(d):
    d.rectangle([0, 130, W, 328], fill=PAPER)
    # left: drawn hemicycle of seats + ballot box
    d.rectangle([16, 146, 600, 312], fill=PALE_BLUE, outline=NAVY, width=2)
    cx, cy = 308, 330
    for row, (rad, n, col) in enumerate([(150, 13, NAVY), (120, 11, RED), (90, 9, OCHRE)]):
        for i in range(n):
            import math
            ang = math.pi * (0.12 + 0.76 * i / max(n - 1, 1))
            x = cx + rad * math.cos(math.pi - ang) * 1.35
            y = cy - rad * math.sin(ang) * 0.72
            d.ellipse([x - 9, y - 6, x + 9, y + 6], fill=col)
    d.rectangle([268, 268, 348, 312], fill=INK)
    d.rectangle([288, 246, 328, 268], fill=WHITE, outline=INK, width=2)
    d.text((308 - d.textlength("VOTE", font=SANS_B(11)) / 2, 250), "VOTE",
           font=SANS_B(11), fill=INK)
    d.text((24, 152), "LEAD  •  NEW DELHI", font=SANS_B(11), fill=RED)
    # right: lead panel
    d.rectangle([616, 146, 1008, 312], fill=NAVY)
    d.text((632, 156), "INDIA VOTES TODAY", font=SERIF_B(26), fill=WHITE)
    d.text((632, 188), "Rajya Sabha decides the", font=SANS_B(13), fill=WHITE)
    d.text((632, 206), "132nd Amendment Bill", font=SANS_B(13), fill=WHITE)
    d.line([632, 232, 992, 232], fill=OCHRE, width=2)
    for yy, txt in [(242, "163 TO PASS  •  244 SEATS"),
                    (262, "LOK SABHA 363–166, 1 DEC"),
                    (282, "550→850 SEATS  •  33% WOMEN  •  2029")]:
        d.text((632, yy), txt, font=SANS_B(12), fill=(255, 214, 120))
    d.text((632, 302 - 12), "", font=SANS(10), fill=WHITE)
    d.text((16, 316), "WHY IT MATTERS: the vote redraws India's electoral map and locks in the women's quota.",
           font=SANS_B(10), fill=RED)


def draw_map(d):
    d.rectangle([0, 328, W, 468], fill=CREAM)
    d.text((16, 336), "WHERE IT HAPPENED", font=SANS_B(15), fill=INK)
    d.text((230, 339), "12 pins — schematic map, not to scale", font=SANS(10), fill=SLATE)
    mx0, my0, mx1, my1 = 16, 358, 620, 464
    d.rectangle([mx0, my0, mx1, my1], fill=(226, 234, 240), outline=SLATE, width=1)

    def proj(lon, lat):
        x = mx0 + (lon + 180) / 360 * (mx1 - mx0)
        y = my0 + (75 - lat) / 135 * (my1 - my0)
        return (x, y)

    for poly in CONTINENTS:
        d.polygon([proj(lon, lat) for lon, lat in poly], fill=LIGHT_SLATE,
                  outline=NAVY)
    # nudge crowded Europe / Middle East / Asia pins apart, with a leader
    nudge = {3: (0, -12), 5: (-14, -10), 6: (2, 12), 8: (12, 10),
             9: (10, -12), 10: (-12, 12), 4: (0, -12)}
    for n, lon, lat, _txt in PINS:
        x, y = proj(lon, lat)
        dx, dy = nudge.get(n, (0, 0))
        if (dx, dy) != (0, 0):
            d.line([x, y, x + dx, y + dy], fill=RED, width=1)
            d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=RED)
        num_disc(d, x + dx, y + dy, n, r=8)
    # legend, two columns
    lx = 640
    d.text((lx, 336), "THE PINS", font=SANS_B(12), fill=RED)
    for i, (_n, _lon, _lat, txt) in enumerate(PINS):
        col = 0 if i < 6 else 1
        row = i if i < 6 else i - 6
        x = lx + col * 190
        y = 358 + row * 18
        d.text((x, y), txt, font=SANS(9), fill=INK)


def draw_cards(d):
    y0 = 468
    cw, chh, gap = 244, 88, 8
    for idx, (head, region, src, fact, stat) in enumerate(LEADS):
        r, c = divmod(idx, 4)
        x = 16 + c * (cw + gap)
        y = y0 + r * (chh + 4)
        d.rectangle([x, y, x + cw, y + chh], fill=WHITE, outline=SLATE, width=1)
        d.rectangle([x, y, x + cw, y + 3], fill=RED if idx == 0 else NAVY)
        num_disc(d, x + 13, y + 16, idx + 1, r=10)
        d.text((x + 28, y + 7), region, font=SANS_B(9), fill=SLATE)
        bw = badge(d, x + cw - 62, y + 6, src,
                   RED if src == "OFFICIAL" else (OCHRE if src == "EXPECTED" else NAVY))
        lines = wrap(d, head, SANS_B(11), cw - 16)
        yy = y + 24
        for ln in lines[:2]:
            d.text((x + 8, yy), ln, font=SANS_B(11), fill=INK)
            yy += 13
        fl = wrap(d, fact, SANS(9), cw - 16)
        if fl:
            d.text((x + 8, y + 52), fl[0], font=SANS(9), fill=SLATE)
        d.text((x + 8, y + 70), stat, font=SANS_B(9), fill=RED)


def draw_statband(d):
    d.rectangle([0, 740, W, 784], fill=INK)
    items = [("40", "STORIES"), ("11", "REGIONS"), ("14", "FIELDS"),
             ("100+", "FEARED DEAD"), ("24", "KILLED IN UKRAINE")]
    x = 40
    for num, lab in items:
        d.text((x, 748), num, font=SANS_B(22), fill=OCHRE)
        d.text((x + d.textlength(num, font=SANS_B(22)) + 8, 756), lab,
               font=SANS_B(11), fill=WHITE)
        x += 200


def draw_datecheck(d):
    d.rectangle([16, 792, W - 16, 846], outline=RED, width=2)
    d.text((28, 798), "DATE CHECK — NOT 3 DECEMBER, LEFT OUT ON PURPOSE:",
           font=SANS_B(11), fill=RED)
    d.text((28, 816),
           "Buffett died 1 Dec • Caine died 1 Dec • Alaska quake 29 Nov • Mexico quake 30 Nov • MSF Gaza attack 27 Nov",
           font=SANS(10), fill=INK)
    d.text((28, 830),
           "Lok Sabha passed 1 Dec • Kim arrived Beijing 1 Dec • 'Slopaganda' 1 Dec • IND–NZ draw 1 Dec • Hormuz tanker hit 2 Dec",
           font=SANS(10), fill=INK)


def draw_grid(d):
    y0 = 854
    d.text((16, y0), "THE REST OF THE DAY — 27 MORE STORIES, FIRST REPORTED 3 DECEMBER",
           font=SANS_B(12), fill=INK)
    d.line([16, y0 + 18, W - 16, y0 + 18], fill=INK, width=1)
    cw = 244
    for i, item in enumerate(GRID):
        r, c = divmod(i, 4)
        x = 16 + c * (cw + 8)
        y = y0 + 24 + r * 15
        d.text((x, y), f"{14 + i}.", font=SANS_B(9), fill=RED)
        lines = wrap(d, item, SANS(9), cw - 24)
        d.text((x + 22, y), lines[0] if lines else "", font=SANS(9), fill=INK)


def draw_footer(d):
    d.rectangle([0, 984, W, 1024], fill=INK)
    d.text((16, 992),
           "HOW SURE:  OFFICIAL = confirmed by an authority  •  REPORT = reported today  •  EXPECTED = scheduled or expected",
           font=SANS(9), fill=WHITE)
    d.text((16, 1006),
           "Sources: BBC, Reuters, The Hindu, India Today, NDTV, Times of India, Jagran Josh. All stories first reported or happening 3 Dec 2026 unless a date is printed.",
           font=SANS(9), fill=(200, 200, 200))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_datebar(d)
    draw_strip(d)
    draw_hero(d)
    draw_map(d)
    draw_cards(d)
    draw_statband(d)
    draw_datecheck(d)
    draw_grid(d)
    draw_footer(d)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, "PNG")
    import hashlib
    data = open(OUT, "rb").read()
    print("wrote %s (%d bytes, sha256 %s)" % (OUT, len(data),
          hashlib.sha256(data).hexdigest()))
    os.chmod(OUT, 0o644)


if __name__ == "__main__":
    main()
