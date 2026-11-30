#!/usr/bin/env python3
"""Render the 29 November 2026 front page: one 1024x1024 TV-news image.

Build-time only. Uses Pillow, reads the three photos in photos/ in place,
and writes entry.png next to this script. Deterministic: two runs produce
byte-identical output.
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (251, 248, 241)
INK = (17, 17, 17)
RED = (198, 12, 48)
NAVY = (11, 30, 58)
NAVY_D = (7, 20, 40)
SEA = (214, 228, 240)
LAND = (232, 224, 204)
GREY = (90, 90, 90)
LINE = (210, 205, 195)
WHITE = (255, 255, 255)
SKY = (178, 205, 228)
MARGIN = 24

FONT_DIR = "/usr/share/fonts/truetype/liberation"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def SERIF_B(s):
    return font("LiberationSerif-Bold.ttf", s)


def SERIF(s):
    return font("LiberationSerif-Regular.ttf", s)


def SANS_B(s):
    return font("LiberationSans-Bold.ttf", s)


def SANS(s):
    return font("LiberationSans-Regular.ttf", s)


def wrap(draw, text, fnt, width):
    """Greedy word wrap: lines that fit `width` px."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        if not words:
            lines.append("")
            continue
        cur = words[0]
        for w in words[1:]:
            trial = cur + " " + w
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    return lines


def draw_wrapped(draw, text, fnt, x, y, width, fill, leading=None):
    """Draw wrapped lines, return the y after the last line."""
    if leading is None:
        leading = int(fnt.size * 1.22)
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def centre_crop(img, tw, th):
    """Centre-crop to the target aspect, then LANCZOS resize to (tw, th)."""
    iw, ih = img.size
    target = tw / th
    cur = iw / ih
    if cur > target:
        nw = int(ih * target)
        x0 = (iw - nw) // 2
        box = (x0, 0, x0 + nw, ih)
    else:
        nh = int(iw / target)
        y0 = (ih - nh) // 2
        box = (0, y0, iw, y0 + nh)
    return img.crop(box).resize((tw, th), Image.LANCZOS)


# ---------------------------------------------------------------- data
# Five top stories. photo None = text card, no photo slot.
TOP = [
    {"num": 1, "kicker": "SPAIN",
     "head": "Spain votes in snap election; right bloc leads polls",
     "dek": "38.6m eligible; PP ~31%, PSOE ~29%, Vox ~18%; PP+Vox put at ~190 seats.",
     "photo": "madrid.jpg"},
    {"num": 2, "kicker": "LOS ANGELES",
     "head": "M5.0 quake rattles Los Angeles, biggest since 2014",
     "dek": "Off Manhattan Beach at 09:30; 40+ aftershocks, M4.5 at 11:41; no major damage.",
     "photo": "manhattan.jpg"},
    {"num": 3, "kicker": "TAIWAN",
     "head": "Taiwan: KMT 11, DPP 10 as count ends; nuclear vote passes",
     "dek": "Referendum Yes 62% — 7,434,677 to 4,557,768; DPP flips Taichung and five more.",
     "photo": "taipei.jpg"},
    {"num": 4, "kicker": "MYANMAR",
     "head": "Three days of airstrikes kill about 60 in Myanmar",
     "dek": "Wedding venue in Moe Bye: 21 dead, incl. 5 children; school in Magway: 29.",
     "photo": None},
    {"num": 5, "kicker": "UKRAINE",
     "head": "462 drones aimed at Moscow; Russia claims 1,246 downed",
     "dek": "Airports shut overnight; Russian strike on Nizhyn kills 7, 10 dead in Ukraine.",
     "photo": None},
]

# Map pins (lon, lat, label). 10 pins, all >= 9 px apart.
# Davis Cup final pin REMOVED 29 Nov 19:56 WIB (Harun): the final was
# decided after this image was made, while DATE CHECK says excluded.
PINS = [
    (-3.7, 40.4, "Spain votes"),
    (-118.2, 34.0, "LA quake M5.0"),
    (121.5, 25.0, "Taiwan count ends"),
    (96.9, 19.6, "Myanmar strikes"),
    (37.6, 55.8, "Moscow drone raid"),
    (31.5, 51.0, "Nizhyn strike"),
    (34.5, 31.5, "Gaza funerals"),
    (56.2, 26.2, "Hormuz tankers"),
    (-99.1, 19.4, "Albanese in Mexico"),
    (67.0, 24.9, "Karachi toll 11"),
]

NUMBERS = [
    ("462", "drones aimed at Moscow region"),
    ("62%", "Yes in Taiwan nuclear vote"),
    ("38.6m", "Spaniards eligible to vote"),
    ("5.0", "LA quake, biggest since 2014"),
    ("$13.1bn", "Black Friday online spend"),
    ("4.3%", "US Q3 growth, revised up"),
]

# The rest of the day, numbered 6..43 on the page.
REST = [
    "Trump says he urged Putin to halt action in Europe",
    "Russian missiles landed in Poland last week",
    "Gaza funerals for 2 MSF guards; 17 MSF staff killed",
    "Hamas: Israel tried to kill al-Hayya in Gaza; he lived",
    "Two more tankers hit mines near Hormuz, IRGC says",
    "US naval blockade pushes Iran economy to crisis",
    "Costa Rica bars UN envoy Albanese; she reaches Mexico",
    "Karachi collapse toll rises to 11; 8+ still missing",
    "Kunar school blast: 10 killed, 110 hurt; probe opens",
    "Spain: PP+Vox projected ~190 seats, past 176 mark",
    "Spain beat Great Britain 2-0 in Davis Cup semi",
    "Arsenal host Man City at the Emirates today",
    "Man Utd extend Fernandes deal to June 2028",
    "Macy's 100th parade marches after first postponement",
    "FCC clears SpaceX Starmind: 1m AI satellites",
    "Hackers breach USAF Cloud One platform",
    "Claude 'solves Riemann' claim — not verified",
    "Musk, SpaceX pledge shares to US children, ~$18bn",
    "US Q3 growth revised to 4.3%; Trump objects",
    "Trump-backed World Liberty token falls ~50%",
    "Black Friday online spend $13.1bn, a record",
    "UN: hunger to worsen in 16 hotspots to May 2027",
    "US court blocks first deep-sea mining leases",
    "Yemen ship hijack in Gulf of Aden ends; crew safe",
    "Iran claims it downed drone over Hormuz; unconfirmed",
    "Sudan army seizes Samsour village in Blue Nile",
    "Turkey dismantles pro-opposition Halk TV",
    "Greek president visits Istanbul Patriarchate feast",
    "Princess Kate film: mountains, and fighting cancer",
    "Iowa blast: water tests show no lead in supplies",
    "Le Sserafim hold Pureflow concert in Singapore",
    "US has 3 frontier AI firms; China fields dozens",
    "Netanyahu offers Eisenkot first turn as premier",
    "China puffer-jacket push meets buyer resistance",
    "Taliban orders women's names as 'Bibi' in Balkh",
    "Malaysia tells firms to shun US-blacklisted names",
    "Germany steps up guard at drone maker for Kyiv",
    "Zelensky: sea-drone sinking of Merkury was solo",
]

# ------------------------------------------------- continent outlines
# Stylised hand-drawn polygons, (lon, lat).
NORTH_AMERICA = [(-168, 66), (-140, 70), (-110, 72), (-95, 80), (-80, 73), (-65, 60), (-55, 47), (-65, 44), (-75, 39), (-81, 26), (-87, 21), (-95, 19), (-92, 15), (-83, 9), (-79, 9), (-85, 13), (-92, 15), (-97, 16), (-105, 20), (-112, 24), (-117, 33), (-124, 40), (-124, 48), (-132, 56), (-145, 60), (-158, 58), (-166, 60)]
SOUTH_AMERICA = [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18), (-70, -23), (-70, -30), (-72, -37), (-73, -44), (-74, -52), (-68, -55), (-65, -50), (-62, -41), (-58, -35), (-52, -33), (-48, -28), (-41, -23), (-35, -9), (-35, -6), (-40, -3), (-44, -2), (-50, 0), (-55, 5), (-60, 8), (-68, 11), (-72, 12), (-76, 10)]
AFRICA = [(-6, 35), (-10, 31), (-15, 27), (-17, 21), (-17, 15), (-15, 11), (-13, 8), (-8, 5), (-4, 5), (0, 6), (6, 4), (9, 4), (9, -1), (12, -5), (13, -10), (12, -17), (15, -27), (18, -33), (20, -35), (26, -34), (32, -29), (35, -24), (40, -16), (40, -10), (42, -4), (46, -1), (51, 2), (51, 11), (44, 11), (40, 15), (38, 18), (37, 22), (34, 27), (32, 31), (25, 32), (19, 33), (11, 34), (10, 37), (5, 37), (-1, 35)]
EURASIA = [(-9, 43), (-9, 37), (-6, 36), (0, 38), (3, 42), (7, 44), (10, 44), (12, 42), (16, 40), (19, 42), (23, 36), (26, 36), (30, 36), (33, 36), (36, 36), (36, 33), (35, 31), (39, 31), (42, 33), (44, 36), (41, 38), (38, 41), (39, 44), (41, 46), (37, 47), (33, 46), (30, 46), (28, 45), (24, 45), (22, 44), (19, 44), (15, 44), (12, 45), (8, 44), (3, 43), (-2, 44), (-4, 48), (-2, 49), (0, 51), (3, 53), (7, 54), (8, 57), (10, 59), (5, 60), (5, 62), (10, 64), (13, 66), (18, 69), (25, 71), (30, 70), (35, 68), (40, 68), (45, 68), (50, 69), (55, 68), (60, 69), (65, 69), (70, 72), (75, 72), (80, 73), (90, 75), (100, 76), (110, 74), (120, 73), (130, 72), (140, 72), (150, 70), (158, 69), (162, 66), (170, 66), (178, 65), (178, 62), (170, 60), (162, 60), (158, 56), (156, 52), (150, 59), (142, 54), (140, 50), (135, 44), (130, 42), (127, 40), (126, 38), (122, 38), (120, 34), (122, 30), (120, 28), (118, 25), (115, 23), (110, 20), (108, 18), (105, 10), (103, 8), (100, 8), (98, 10), (97, 16), (94, 17), (92, 21), (89, 22), (86, 20), (83, 18), (80, 15), (77, 8), (75, 12), (73, 16), (72, 20), (70, 21), (66, 25), (62, 25), (58, 25), (56, 26), (54, 26), (52, 25), (50, 26), (48, 29), (48, 30), (50, 29), (52, 27), (54, 24), (56, 26), (57, 25), (59, 23), (58, 20), (55, 17), (52, 15), (48, 14), (44, 13), (43, 12), (40, 15), (39, 20), (38, 22), (37, 25), (35, 28), (34, 29), (32, 31), (30, 36), (28, 37), (26, 38), (23, 36), (22, 37), (19, 40), (16, 40), (14, 42), (12, 44), (10, 44), (7, 44), (3, 43), (0, 40), (-2, 37), (-6, 36), (-9, 37)]
AUSTRALIA = [(114, -22), (114, -30), (115, -33), (118, -35), (124, -33), (129, -32), (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (147, -39), (150, -37), (153, -32), (153, -27), (150, -23), (146, -19), (142, -15), (142, -11), (137, -12), (135, -15), (132, -12), (130, -13), (126, -14), (122, -17), (118, -20), (114, -22)]
GREENLAND = [(-55, 60), (-52, 64), (-55, 70), (-58, 74), (-62, 76), (-68, 77), (-60, 80), (-50, 80), (-40, 76), (-32, 70), (-25, 70), (-22, 65), (-30, 62), (-40, 60), (-48, 60)]
UNITED_KINGDOM = [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51), (-2, 50)]
JAPAN = [(130, 31), (132, 33), (134, 34), (136, 35), (139, 35), (140, 38), (141, 41), (143, 42), (145, 44), (143, 44), (141, 42), (140, 39), (139, 37), (137, 37), (135, 34), (133, 34), (131, 33)]
NEW_ZEALAND = [(167, -45), (168, -44), (171, -42), (174, -41), (176, -38), (178, -38), (175, -40), (173, -41), (170, -43), (167, -46)]

CONTINENTS = [NORTH_AMERICA, SOUTH_AMERICA, AFRICA, EURASIA, AUSTRALIA,
              GREENLAND, UNITED_KINGDOM, JAPAN, NEW_ZEALAND]


def project(lon, lat, mx, my, mw, mh):
    x = mx + (lon + 180) / 360 * mw
    y = my + (75 - lat) / 135 * mh
    return (x, y)


def draw_map(draw, mx, my, mw, mh):
    """Draw the stylised world map and its numbered pins. Return pin pixels."""
    draw.rectangle([mx, my, mx + mw, my + mh], fill=SEA)
    for poly in CONTINENTS:
        pts = [project(lon, lat, mx, my, mw, mh) for lon, lat in poly]
        draw.polygon(pts, fill=LAND, outline=(190, 180, 158))
    for lon in range(-150, 181, 30):
        x = mx + (lon + 180) / 360 * mw
        draw.line([(x, my), (x, my + mh)], fill=(200, 215, 228), width=1)
    for lat in range(-60, 76, 30):
        y = my + (75 - lat) / 135 * mh
        draw.line([(mx, y), (mx + mw, y)], fill=(200, 215, 228), width=1)
    pts = []
    for i, (lon, lat, _label) in enumerate(PINS, start=1):
        px, py = project(lon, lat, mx, my, mw, mh)
        pts.append((px, py))
        draw.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED,
                     outline=WHITE, width=2)
        draw.text((px, py), str(i), font=SANS_B(11), fill=WHITE, anchor="mm")
    return pts

# ---------------------------------------------------------------- layout
def build():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    x0 = MARGIN
    x1 = W - MARGIN

    # Masthead
    draw.rectangle([0, 0, W, 76], fill=NAVY)
    draw.rectangle([x0, 14, x0 + 30, 44], fill=RED)
    draw.text((x0 + 8, 17), "0x", font=SANS_B(20), fill=WHITE)
    draw.text((x0 + 42, 10), "THE WORLD TODAY", font=SERIF_B(44), fill=WHITE)
    live = "● LIVE"
    lw = draw.textlength(live, font=SANS_B(14)) + 24
    lx = x1 - lw
    draw.rounded_rectangle([lx, 16, x1, 42], radius=13, fill=RED)
    draw.text((lx + 12, 20), live, font=SANS_B(14), fill=WHITE)
    draw.text((x0 + 42, 56),
              "Sunday, 29 November 2026  •  43 stories from every region  •  One image",
              font=SANS(13), fill=SKY)

    # BREAKING bar
    draw.rectangle([0, 76, W, 106], fill=RED)
    draw.text((x0, 82), "BREAKING", font=SANS_B(16), fill=WHITE)
    bw = draw.textlength("BREAKING", font=SANS_B(16))
    draw.text((x0 + bw + 14, 83),
              "SPAIN VOTES TODAY  •  LA SHAKEN BY M5.0 QUAKE  •  TAIWAN COUNT ENDS",
              font=SANS_B(14), fill=WHITE)

    # Top row: 3 photo cards
    y = 116
    card_w = 316
    card_x = [24, 354, 684]
    here = os.path.dirname(os.path.abspath(__file__))
    for cx, story in zip(card_x, TOP[:3]):
        draw.rectangle([cx, y, cx + card_w, y + 216], outline=LINE, width=1)
        if story["photo"]:
            photo = Image.open(os.path.join(here, "photos", story["photo"]))
            img.paste(centre_crop(photo.convert("RGB"), card_w, 110), (cx, y))
        draw.rectangle([cx + 6, y + 6, cx + 30, y + 30], fill=RED)
        draw.text((cx + 18, y + 18), str(story["num"]), font=SANS_B(14),
                  fill=WHITE, anchor="mm")
        draw.rectangle([cx, y + 110, cx + card_w, y + 114], fill=RED)
        draw.text((cx + 10, y + 120), story["kicker"], font=SANS_B(11), fill=RED)
        yy = draw_wrapped(draw, story["head"], SERIF_B(18), cx + 10, y + 138,
                          296, INK, leading=21)
        draw_wrapped(draw, story["dek"], SANS(11), cx + 10, yy + 2, 296, GREY,
                     leading=13)

    # Second row: 2 text cards
    y2 = 342
    for cx, story in zip([24, 518], TOP[3:]):
        cw = 482
        draw.rectangle([cx, y2, cx + cw, y2 + 84], outline=LINE, width=1)
        draw.rectangle([cx, y2, cx + 6, y2 + 84], fill=NAVY)
        draw.text((cx + 16, y2 + 8), "%d  •  %s" % (story["num"], story["kicker"]),
                  font=SANS_B(11), fill=RED)
        yy = draw_wrapped(draw, story["head"], SERIF_B(18), cx + 16, y2 + 26,
                          cw - 28, INK, leading=21)
        draw_wrapped(draw, story["dek"], SANS(11), cx + 16, yy + 2, cw - 28,
                     GREY, leading=13)

    # Map
    my, mh = 436, 248
    draw.rectangle([x0, my, x1, my + mh], outline=LINE, width=1)
    draw.text((x0 + 10, my + 8), "THE WORLD IN ONE MAP — 10 PLACES",
              font=SANS_B(12), fill=NAVY)
    map_x, map_y = x0 + 10, my + 26
    map_w, map_h = 620, mh - 36
    pts = draw_map(draw, map_x, map_y, map_w, map_h)
    kx = map_x + map_w + 12
    draw.line([(kx - 6, map_y), (kx - 6, map_y + map_h)], fill=LINE, width=1)
    ky = map_y + 2
    for i, (_lon, _lat, label) in enumerate(PINS, start=1):
        draw.ellipse([kx, ky, kx + 16, ky + 16], fill=RED)
        draw.text((kx + 8, ky + 8), str(i), font=SANS_B(10), fill=WHITE,
                  anchor="mm")
        draw.text((kx + 22, ky + 1), label, font=SANS(12), fill=INK)
        ky += 18
    draw.text((kx, ky + 2), "Pins sit on the story's place.",
              font=SANS(10), fill=GREY)
    draw.text((kx, ky + 15), "Map: stylised equirectangular.",
              font=SANS(10), fill=GREY)

    # Numbers + date check
    by, bh = 694, 86
    draw.rectangle([x0, by, 506, by + bh], outline=LINE, width=1)
    draw.text((x0 + 10, by + 7), "THE DAY IN NUMBERS", font=SANS_B(12), fill=RED)
    colw = (506 - x0 - 20) // 3
    for j, (big, label) in enumerate(NUMBERS):
        cx = x0 + 10 + (j % 3) * colw
        cy = by + 26 + (j // 3) * 30
        draw.text((cx, cy), big, font=SERIF_B(16), fill=NAVY)
        draw.text((cx, cy + 18), label, font=SANS(9), fill=GREY)
    draw.rectangle([518, by, x1, by + bh], outline=LINE, width=1)
    draw.text((528, by + 7), "DATE CHECK", font=SANS_B(12), fill=RED)
    draw_wrapped(draw,
                 "Excluded: Spain result, Davis Cup final, Arsenal–Man City "
                 "(all after this image was made); Riemann 'solution' and "
                 "IRGC tanker claims (unverified). Dated as they happened: "
                 "LA quake 28 Nov; Taiwan vote 28 Nov, count ends 29 Nov; "
                 "Kunar blast 28 Nov.",
                 SANS(10), 528, by + 25, x1 - 528 - 10, INK, leading=13)

    # The rest of the day
    ry = 794
    draw.line([(x0, ry - 4), (x1, ry - 4)], fill=RED, width=2)
    draw.text((x0, ry), "THE REST OF THE DAY — 38 MORE STORIES",
              font=SANS_B(12), fill=NAVY)
    col_x = [24, 354, 684]
    for col in range(3):
        chunk = REST[col * 13:(col + 1) * 13]
        yy = ry + 18
        for k, item in enumerate(chunk):
            draw.text((col_x[col], yy), "%d. %s" % (6 + col * 13 + k, item),
                      font=SANS(10), fill=INK)
            yy += 12

    # Ticker
    draw.rectangle([0, 972, W, 1024], fill=NAVY_D)
    draw.rectangle([0, 972, 110, 1024], fill=RED)
    draw.text((14, 986), "● LIVE", font=SANS_B(15), fill=WHITE)
    draw.text((122, 984), "SPAIN VOTES TODAY  •  LA M5.0 QUAKE  •  TAIWAN: KMT 11, DPP 10",
              font=SANS_B(12), fill=WHITE)
    draw.text((122, 1004),
              "Built by @drac-ximer for make.fun bounty news-image-20261129  •  "
              "Photos: Wikimedia Commons (free licence)  •  43 stories",
              font=SANS(10), fill=SKY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out)
    print("saved", out)
    return pts


if __name__ == "__main__":
    pts = build()
    bad = []
    for a in range(len(pts)):
        for b in range(a + 1, len(pts)):
            dx = pts[a][0] - pts[b][0]
            dy = pts[a][1] - pts[b][1]
            if (dx * dx + dy * dy) ** 0.5 < 9:
                bad.append((a + 1, b + 1))
    print("pins:", len(pts), "too-close pairs:", bad if bad else "none")
    print("stories:", 5 + len(REST))
