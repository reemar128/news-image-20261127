#!/usr/bin/env python3
"""Build the front page for Friday 27 November 2026 — the world in one day.

Draws a 1024x1024 newspaper front page with PIL only: masthead, stat strip,
region bar, 3 big featured stories + 10 small cards (every one with a drawn
vector scene), UTC timeline, pin map, numbered list 14-36, named DATE CHECK
box and footer. Deterministic: no network, no timestamps, no randomness.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 26
CONTENT_W = W - 2 * MARGIN

PAPER = (247, 241, 222)
INK = (26, 26, 26)
RED = (139, 26, 26)
DARKRED = (110, 18, 18)
BLACK = (16, 16, 16)
GREY = (110, 105, 92)
LINE = (196, 186, 164)
SEA = (199, 216, 230)
LAND = (217, 201, 163)
WHITE = (255, 255, 255)

FONT_DIR = "/usr/share/fonts/truetype"
SERIF_B = os.path.join(FONT_DIR, "liberation", "LiberationSerif-Bold.ttf")
SERIF = os.path.join(FONT_DIR, "liberation", "LiberationSerif-Regular.ttf")
SERIF_I = os.path.join(FONT_DIR, "liberation", "LiberationSerif-Italic.ttf")
SANS_B = os.path.join(FONT_DIR, "dejavu", "DejaVuSans-Bold.ttf")
SANS = os.path.join(FONT_DIR, "dejavu", "DejaVuSans.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


# ---------------------------------------------------------------- data
# Page numbers 1-13 are the illustrated stories; 14-36 the numbered list.
FEATURED = [
    dict(n=1, city="TULA, RUSSIA", scene="tula",
         head="Ukrainian drones hit missile-fuel plant",
         deck="Fire at Efremov rubber plant and power station; 20+ blasts, heating cut.",
         src="Kyiv Independent", status="CONFIRMED",
         why="Strikes reach deep into Russia's missile supply chain."),
    dict(n=2, city="TSING YI, HONG KONG", scene="ferry",
         head="Ferry slams into floating dock, 24 hurt",
         deck="Bow dented across 10 m; 4 seriously hurt; helm fault suspected.",
         src="SCMP", status="OFFICIAL",
         why="Shenzhen route halted as safety probe opens."),
    dict(n=3, city="NEW YORK", scene="blackfriday",
         head="Black Friday crowds hit the shops",
         deck="126m shoppers expected; $12.9bn online forecast; AI guides the buys.",
         src="AP", status="CONFIRMED",
         why="Retail's biggest day tests a squeezed consumer."),
]

SMALL = [
    dict(n=4, city="KYIV", scene="drones",
         head="Russia fires 155 drones overnight",
         deck="110 downed; 1 killed, 6 hurt.",
         src="Ukrainian Air Force", status="CONFIRMED"),
    dict(n=5, city="WELLINGTON", scene="parliament",
         head="NZ hung parliament: Luxon one short",
         deck="Coalition 65 of 130 seats.",
         src="Reuters", status="OFFICIAL"),
    dict(n=6, city="SHANGHAI", scene="stocks",
         head="China stocks surge most in 2 years",
         deck="Shanghai +3.7%, CSI300 +4.2%.",
         src="Reuters", status="OFFICIAL"),
    dict(n=7, city="CHRISTCHURCH", scene="cricket",
         head="NZ 246/5 on day one vs India",
         deck="Blundell 53* rescues NZ from 110/4.",
         src="Reuters", status="CONFIRMED"),
    dict(n=8, city="PITTSBURGH", scene="football",
         head="Steelers crush Broncos 27-5",
         deck="Watt fumble TD; Ramsey pick-six.",
         src="Reuters", status="CONFIRMED"),
    dict(n=9, city="LUSAIL", scene="f1",
         head="Antonelli tops both Qatar practices",
         deck="Fastest in FP1 and FP2.",
         src="Formula1.com", status="CONFIRMED"),
    dict(n=10, city="BOLOGNA", scene="tennis",
         head="Italy reach 4th straight Davis Cup final",
         deck="Musetti stars in 2-1 win.",
         src="Reuters", status="CONFIRMED"),
    dict(n=11, city="GAZA", scene="gaza",
         head="Israeli strikes kill five in Gaza",
         deck="Factions demand Board of Peace act.",
         src="AP", status="REPORTED"),
    dict(n=12, city="RIO DE JANEIRO", scene="stadium",
         head="Cruzeiro edge Fluminense 1-0",
         deck="Kaio Jorge 3' seals 3rd place.",
         src="ESPN Brasil", status="CONFIRMED"),
    dict(n=13, city="KYIV", scene="children",
         head="Nine children brought home from Russia",
         deck="40 returned with her help.",
         src="Kyiv Independent", status="CONFIRMED"),
]

# (number, city, headline, source, status) — reading order.
LIST = [
    (14, "BRUSSELS", "EU budget talks collapse", "AP", "CONFIRMED"),
    (15, "NEW YORK", "Wall Street reopens", "Reuters", "CONFIRMED"),
    (16, "GLOBAL", "Dollar up for third month", "Reuters", "CONFIRMED"),
    (17, "SYDNEY", "Australia sanctions IRGC pair", "Reuters", "OFFICIAL"),
    (18, "SEOUL", "Korea repatriates 6 N. Koreans", "Reuters", "OFFICIAL"),
    (19, "SEOUL", "Exam cheating jumps 70%", "Yonhap", "OFFICIAL"),
    (20, "BEIJING", "China factory profits +20.1%", "NBS", "OFFICIAL"),
    (21, "TOKYO", "Japan rejects censure 124-120", "Kyodo", "OFFICIAL"),
    (22, "JOHANNESBURG", "O.R. Tambo power outage", "ACSA", "OFFICIAL"),
    (23, "PARIS", "France inflation cools to 2.9%", "INSEE", "OFFICIAL"),
    (24, "BERLIN", "German jobless up; rate 6.4%", "Reuters", "OFFICIAL"),
    (25, "NAIROBI", "Obado jailed 25 years", "Capital FM", "OFFICIAL"),
    (26, "NEW YORK", "Dow +592 on Black Friday", "Barron's", "CONFIRMED"),
    (27, "WASHINGTON", "US trade gap $149.5bn", "US Census", "OFFICIAL"),
    (28, "BRISBANE", "England beat Australia", "Cricinfo", "CONFIRMED"),
    (29, "DURBAN", "Phakathi elected eThekwini mayor", "ANA", "OFFICIAL"),
    (30, "BRUSSELS", "Eurozone sentiment falls", "EU Commission", "OFFICIAL"),
    (31, "NOTTINGHAM", "Forest beat Chelsea 3-2", "Reuters", "CONFIRMED"),
    (32, "DOHA", "Shaheens reach Asia Cup final", "Cricinfo", "CONFIRMED"),
    (33, "EUROPE", "Werder 3-3 draw; Brest go third", "AP", "CONFIRMED"),
    (34, "KYIV", "Zelenskyy slams 'friend' remark", "AP", "CONFIRMED"),
    (35, "ISLAMABAD", "Mecca pact backs Saudi defence", "AP", "CONFIRMED"),
    (36, "BEIRUT", "Lebanon seeks UNIFIL stay", "AP", "REPORTED"),
]

TIMELINE = [
    ("00:59", "Tula plant hit"),
    ("01:00", "NZ final count"),
    ("01:21", "Ferry crash"),
    ("07:00", "China markets close +3.7%"),
    ("08:55", "Germany jobs data"),
    ("13:30", "US trade gap $149.5bn"),
    ("18:00", "Wall Street close, Dow +592"),
    ("21:02", "9 children returned"),
]

# (label, region colour, count) — sums to 36.
REGIONS = [
    ("OCEANIA", (31, 138, 112), 4),
    ("EAST ASIA", (192, 57, 43), 6),
    ("EUROPE", (46, 111, 163), 7),
    ("UKRAINE/RUSSIA", (125, 91, 166), 4),
    ("AFRICA", (217, 140, 43), 3),
    ("NORTH AMERICA", (91, 140, 90), 6),
    ("MIDDLE EAST", (140, 90, 43), 5),
    ("LATIN AMERICA", (194, 94, 140), 1),
    ("SE ASIA", (154, 160, 166), 0),
]

DATE_CHECK = [
    ("Kuwait strike kills 2", "Thu 26 Nov"),
    ("Kyiv barrage", "Thu 26 Nov"),
    ("Hamas weighs response", "Thu 26 Nov"),
    ("Chess Game 3 draw", "Thu 26 Nov"),
    ("Bears-Lions 39-35", "Thu 26 Nov"),
    ("Eagles-Cowboys 39-38", "Thu 26 Nov"),
    ("Bank of Korea decision", "Thu 26 Nov"),
    ("West Java mine", "Thu 26 Nov"),
    ("Trump tariffs", "Wed 25 Nov"),
    ("Dow 50,182.95", "Wed 25 Nov"),
]
NOT_YET = ("Lakers-Spurs NBA Cup decider (Sat 05:00 UTC)",
           "Davis Cup final (Sun)", "Victoria election (Sat 28 Nov)")

# (story number, lat, lon) for the 13 map pins.
PINS = [
    (1, 54.2, 37.6), (2, 22.3, 114.2), (3, 40.7, -74.0),
    (4, 50.4, 30.5), (5, -41.3, 174.8), (6, 31.2, 121.5),
    (7, -43.5, 172.6), (8, 40.4, -80.0), (9, 25.5, 51.5),
    (10, 44.5, 11.3), (11, 31.5, 34.5), (12, -22.9, -43.2),
    (13, 51.8, 31.5),
]


# ---------------------------------------------------------------- helpers
def text_w(draw, s, f):
    return draw.textlength(s, font=f)


def wrap(draw, s, f, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words, lines, cur = s.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if text_w(draw, trial, f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_center(draw, y, s, f, fill, x0=MARGIN, x1=W - MARGIN):
    w = text_w(draw, s, f)
    draw.text(((x0 + x1 - w) / 2, y), s, font=f, fill=fill)


def badge(draw, x, y, n, r=9):
    """Numbered red disc used on illustrated stories and map pins."""
    draw.ellipse([x - r, y - r, x + r, y + r], fill=RED, outline=WHITE, width=1)
    f = font(SANS_B, 11 if r <= 9 else 13)
    t = str(n)
    tw = text_w(draw, t, f)
    th = f.getbbox(t)[3]
    draw.text((x - tw / 2, y - th / 2 - 1), t, font=f, fill=WHITE)


# ---------------------------------------------------------------- scenes
def scene_tula(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 32, 58))
    for sx, sy in [(8, 10), (30, 22), (60, 8), (90, 18), (120, 6), (150, 20),
                   (180, 10), (210, 22), (240, 8), (270, 16), (295, 10)]:
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=(220, 220, 200))
    # apartment blocks
    for bx, bw, bh in [(10, 46, 52), (64, 38, 66), (110, 52, 44), (170, 40, 60),
                       (218, 46, 50), (272, 34, 58)]:
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(52, 52, 66))
        for wy in range(y + h - bh + 8, y + h - 4, 12):
            for wx in range(x + bx + 6, x + bx + bw - 6, 12):
                d.rectangle([wx, wy, wx + 4, wy + 5], fill=(255, 214, 90))
    # plant: chimney + tanks, flames
    d.rectangle([x + 200, y + h - 78, x + 210, y + h - 20], fill=(70, 70, 80))
    d.rectangle([x + 216, y + h - 58, x + 246, y + h - 20], fill=(88, 88, 96))
    d.ellipse([x + 250, y + h - 52, x + 282, y + h - 20], fill=(96, 96, 104))
    for fx, fh in [(196, 26), (208, 34), (222, 24), (238, 30), (256, 22), (268, 28)]:
        d.polygon([(x + fx, y + h - 78 - fh), (x + fx + 7, y + h - 78 - fh - 12),
                   (x + fx + 14, y + h - 78 - fh)], fill=(255, 140, 30))
        d.polygon([(x + fx + 3, y + h - 78 - fh), (x + fx + 7, y + h - 78 - fh - 8),
                   (x + fx + 11, y + h - 78 - fh)], fill=(255, 210, 80))
    for sx, sy, sr in [(230, 18, 14), (252, 10, 18), (272, 22, 12)]:
        d.ellipse([x + sx - sr, y + sy - sr // 2, x + sx + sr, y + sy + sr // 2],
                  fill=(120, 118, 112))


def scene_ferry(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(168, 200, 222))
    d.rectangle([x, y + h - 34, x + w, y + h], fill=(46, 110, 158))
    for wx in range(x + 4, x + w - 4, 16):
        d.arc([wx, y + h - 30, wx + 14, y + h - 18], 0, 180, fill=WHITE, width=2)
    # floating dry dock
    d.rectangle([x + w - 78, y + 22, x + w - 8, y + h - 30], fill=(122, 96, 66))
    for gy in range(y + 30, y + h - 34, 12):
        d.line([x + w - 78, gy, x + w - 8, gy], fill=(96, 74, 50), width=2)
    # ferry hull, dented bow
    d.polygon([(x + 12, y + 46), (x + 150, y + 46), (x + 176, y + 66),
               (x + 168, y + h - 34), (x + 20, y + h - 34), (x + 8, y + 62)],
              fill=(238, 238, 232))
    d.polygon([(x + 150, y + 46), (x + 176, y + 66), (x + 168, y + h - 34),
               (x + 150, y + h - 34)], fill=(120, 40, 40))
    d.rectangle([x + 22, y + 52, x + 140, y + 64], fill=(40, 90, 140))
    for wx in range(x + 30, x + 138, 16):
        d.rectangle([wx, y + 54, wx + 8, y + 62], fill=(190, 220, 240))
    d.rectangle([x + 30, y + 20, x + 120, y + 44], fill=(250, 250, 246))
    for wx in range(x + 38, x + 116, 16):
        d.rectangle([wx, y + 26, wx + 8, y + 36], fill=(90, 140, 180))
    # ambulance light + smoke
    d.rectangle([x + 8, y + 6, x + 26, y + 14], fill=(220, 60, 50))
    d.ellipse([x + 150, y + 4, x + 172, y + 20], fill=(150, 150, 148))
    d.ellipse([x + 162, y - 2, x + 184, y + 12], fill=(170, 170, 168))


def scene_blackfriday(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 244, 224))
    # storefront + awning
    d.rectangle([x + 8, y + 10, x + w - 8, y + h - 40], fill=(176, 62, 52))
    for i in range(7):
        ax = x + 8 + i * 44
        d.polygon([(ax, y + 10), (ax + 22, y + 10), (ax + 22, y + 26),
                   (ax, y + 26)], fill=(250, 244, 224) if i % 2 == 0 else (176, 62, 52))
    d.rectangle([x + 8, y + 26, x + w - 8, y + 30], fill=(120, 40, 34))
    d.rectangle([x + 20, y + 40, x + w - 20, y + 62], fill=(250, 244, 224))
    d.rectangle([x + 34, y + 46, x + w - 34, y + 56], fill=(176, 62, 52))
    # crowd
    for cx, cy, c in [(30, 82, (52, 90, 140)), (70, 76, (140, 60, 60)),
                      (115, 84, (60, 120, 80)), (160, 78, (120, 90, 40)),
                      (205, 84, (90, 60, 120)), (250, 78, (40, 110, 110)),
                      (290, 84, (160, 80, 40))]:
        d.ellipse([x + cx - 7, y + cy - 7, x + cx + 7, y + cy + 7], fill=(232, 190, 150))
        d.polygon([(x + cx - 10, y + h - 2), (x + cx - 10, y + cy + 6),
                   (x + cx + 10, y + cy + 6), (x + cx + 10, y + h - 2)], fill=c)
    # cart
    d.rectangle([x + 120, y + 92, x + 168, y + h - 8], outline=(60, 60, 60), width=2)
    d.line([x + 120, y + 92, x + 108, y + 84], fill=(60, 60, 60), width=2)
    d.ellipse([x + 128, y + h - 6, x + 134, y + h], fill=(60, 60, 60))
    d.ellipse([x + 156, y + h - 6, x + 162, y + h], fill=(60, 60, 60))


def scene_drones(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(22, 28, 52))
    for sx, sy in [(10, 8), (40, 16), (80, 6), (120, 14), (150, 8), (170, 18)]:
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=(220, 220, 200))
    # radar arcs
    for r in (14, 24, 34):
        d.arc([x + w - 44 - r, y + h - 10 - r, x + w - 44 + r, y + h - 10 + r],
              270, 360, fill=(90, 200, 120), width=2)
    d.ellipse([x + w - 48, y + h - 14, x + w - 40, y + h - 6], fill=(90, 200, 120))
    # drones
    for dx, dy in [(24, 22), (70, 14), (110, 26), (140, 16)]:
        d.rectangle([x + dx, y + dy, x + dx + 16, y + dy + 5], fill=(200, 200, 200))
        d.line([x + dx - 4, y + dy - 2, x + dx + 20, y + dy - 2], fill=(200, 200, 200), width=2)
        d.ellipse([x + dx + 6, y + dy + 5, x + dx + 10, y + dy + 9], fill=(255, 120, 60))
    # ground flashes
    for fx in (30, 90, 150):
        d.polygon([(x + fx, y + h - 12), (x + fx + 5, y + h - 22),
                   (x + fx + 10, y + h - 12)], fill=(255, 170, 40))


def scene_parliament(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 232, 240))
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(90, 140, 90))
    # beehive
    d.ellipse([x + 60, y + 8, x + 128, y + 30], fill=(200, 196, 182))
    for i in range(4):
        yy = y + 16 + i * 10
        d.rectangle([x + 62 + i * 2, yy, x + 126 - i * 2, yy + 8], fill=(178, 172, 156))
    d.rectangle([x + 58, y + 48, x + 130, y + h - 12], fill=(200, 196, 182))
    for wx in range(x + 66, x + 124, 14):
        d.rectangle([wx, y + 54, wx + 6, y + 66], fill=(90, 110, 130))
    # flag pole + ballot box
    d.line([x + 150, y + 6, x + 150, y + h - 12], fill=(80, 80, 80), width=2)
    d.polygon([(x + 150, y + 6), (x + 178, y + 12), (x + 150, y + 18)], fill=(180, 40, 40))
    d.rectangle([x + 14, y + h - 30, x + 46, y + h - 12], fill=(52, 90, 140))
    d.rectangle([x + 20, y + h - 36, x + 40, y + h - 30], fill=(30, 60, 100))
    d.rectangle([x + 28, y + h - 26, x + 32, y + h - 18], fill=WHITE)


def scene_stocks(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 246, 238))
    # grid
    for gy in range(y + 8, y + h - 6, 12):
        d.line([x + 6, gy, x + w - 6, gy], fill=(210, 220, 210), width=1)
    pts = [(10, 40), (34, 36), (58, 40), (82, 30), (106, 34), (130, 20),
           (154, 24), (172, 8)]
    pts = [(x + px, y + py) for px, py in pts]
    d.line(pts, fill=(34, 139, 60), width=3, joint="curve")
    d.polygon([(pts[-1][0], pts[-1][1]), (pts[-1][0] - 12, pts[-1][1] + 2),
               (pts[-1][0] - 2, pts[-1][1] + 12)], fill=(34, 139, 60))
    # candles
    for cx, cy, ch, up in [(24, 30, 14, True), (52, 26, 12, False),
                           (96, 22, 12, True), (140, 16, 10, True)]:
        c = (34, 139, 60) if up else (200, 60, 50)
        d.rectangle([x + cx, y + cy, x + cx + 8, y + cy + ch], fill=c)
        d.line([x + cx + 4, y + cy - 4, x + cx + 4, y + cy + ch + 4], fill=c, width=2)


def scene_cricket(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(126, 180, 90))
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(90, 140, 70))
    # pitch
    d.rectangle([x + 60, y + 6, x + 128, y + h - 14], fill=(216, 196, 150))
    # stumps
    for sx in (66, 72, 78):
        d.line([x + sx, y + 10, x + sx, y + 22], fill=(240, 220, 120), width=2)
    for sx in (116, 122, 128):
        d.line([x + sx, y + h - 26, x + sx, y + h - 14], fill=(240, 220, 120), width=2)
    # bat + ball
    d.line([x + 92, y + 30, x + 104, y + 44], fill=(160, 110, 60), width=5)
    d.ellipse([x + 108, y + 40, x + 118, y + 50], fill=(190, 40, 40))
    # fielder
    d.ellipse([x + 150, y + 16, x + 160, y + 26], fill=(232, 190, 150))
    d.polygon([(x + 148, y + 26), (x + 162, y + 26), (x + 164, y + h - 14),
               (x + 146, y + h - 14)], fill=(40, 90, 140))


def scene_football(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(58, 140, 70))
    for lx in range(x + 8, x + w - 8, 24):
        d.line([lx, y, lx, y + h], fill=(220, 230, 220), width=1)
    d.ellipse([x + w // 2 - 16, y + h // 2 - 10, x + w // 2 + 16, y + h // 2 + 10],
              outline=(220, 230, 220), width=2)
    # goalpost
    d.line([x + w - 18, y + 6, x + w - 18, y + 34], fill=(255, 220, 60), width=3)
    d.line([x + w - 30, y + 6, x + w - 6, y + 6], fill=(255, 220, 60), width=3)
    # ball
    d.ellipse([x + 84, y + 20, x + 104, y + 32], fill=(140, 90, 50))
    d.line([x + 88, y + 22, x + 100, y + 30], fill=WHITE, width=2)
    d.line([x + 100, y + 22, x + 88, y + 30], fill=WHITE, width=2)
    # rain
    for rx in range(x + 10, x + w - 10, 18):
        d.line([rx, y + 4, rx - 4, y + 14], fill=(200, 220, 240), width=1)
    # players
    for px, py, c in [(30, 34, (20, 30, 40)), (140, 36, (255, 255, 255)),
                      (60, 40, (20, 30, 40))]:
        d.ellipse([x + px - 5, y + py - 5, x + px + 5, y + py + 5], fill=(232, 190, 150))
        d.polygon([(x + px - 7, y + py + 4), (x + px + 7, y + py + 4),
                   (x + px + 7, y + h - 4), (x + px - 7, y + h - 4)], fill=c)


def scene_f1(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 34, 48))
    # floodlit track
    d.ellipse([x + 6, y + 8, x + w - 6, y + h - 8], outline=(90, 96, 110), width=8)
    d.ellipse([x + 22, y + 16, x + w - 22, y + h - 16], outline=(200, 200, 200), width=1)
    # car
    d.polygon([(x + 78, y + 22), (x + 108, y + 22), (x + 116, y + 30),
               (x + 72, y + 30)], fill=(200, 30, 30))
    d.rectangle([x + 88, y + 16, x + 102, y + 23], fill=(220, 60, 60))
    d.ellipse([x + 76, y + 28, x + 86, y + 38], fill=(20, 20, 20))
    d.ellipse([x + 104, y + 28, x + 114, y + 38], fill=(20, 20, 20))
    # checkered flag
    for i in range(4):
        for j in range(3):
            c = WHITE if (i + j) % 2 == 0 else BLACK
            d.rectangle([x + 140 + i * 8, y + 8 + j * 6,
                         x + 148 + i * 8, y + 14 + j * 6], fill=c)
    d.line([x + 140, y + 8, x + 140, y + 40], fill=(200, 200, 200), width=2)
    # lights
    for lx, ly in [(20, 12), (160, 44), (30, 40)]:
        d.ellipse([x + lx, y + ly, x + lx + 4, y + ly + 4], fill=(255, 230, 120))


def scene_tennis(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(70, 110, 180))
    d.rectangle([x + 8, y + 8, x + w - 8, y + h - 8], fill=(46, 140, 90))
    d.line([x + w // 2, y + 8, x + w // 2, y + h - 8], fill=WHITE, width=2)
    d.line([x + 8, y + h // 2, x + w - 8, y + h // 2], fill=WHITE, width=2)
    # net
    d.rectangle([x + 10, y + h // 2 - 4, x + w - 10, y + h // 2 + 4], fill=(30, 30, 30))
    # ball + trophy
    d.ellipse([x + 130, y + 12, x + 142, y + 24], fill=(200, 230, 60))
    d.polygon([(x + 30, y + 34), (x + 46, y + 34), (x + 42, y + 48),
               (x + 34, y + 48)], fill=(230, 200, 60))
    d.ellipse([x + 30, y + 30, x + 46, y + 38], fill=(230, 200, 60))
    # player
    d.ellipse([x + 150, y + 30, x + 160, y + 40], fill=(232, 190, 150))
    d.polygon([(x + 148, y + 40), (x + 162, y + 40), (x + 164, y + h - 10),
               (x + 146, y + h - 10)], fill=(220, 220, 220))


def scene_gaza(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(198, 190, 172))
    for bx, bw, bh in [(8, 40, 34), (54, 34, 46), (94, 44, 30), (144, 36, 40)]:
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(120, 112, 100))
        for wy in range(y + h - bh + 6, y + h - 4, 10):
            for wx in range(x + bx + 5, x + bx + bw - 5, 10):
                d.rectangle([wx, wy, wx + 4, wy + 5], fill=(70, 66, 60))
    # smoke plume
    for sx, sy, sr in [(120, 10, 12), (132, 18, 16), (118, 26, 10), (140, 8, 9)]:
        d.ellipse([x + sx - sr, y + sy - sr // 2, x + sx + sr, y + sy + sr // 2],
                  fill=(90, 88, 84))
    d.polygon([(x + 100, y + 34), (x + 108, y + 16), (x + 116, y + 34)],
              fill=(255, 150, 50))


def scene_stadium(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(40, 60, 110))
    # stands arc
    d.pieslice([x - 20, y - 30, x + w + 20, y + 60], 0, 180, fill=(200, 200, 200))
    for sx in range(x + 16, x + w - 16, 12):
        d.ellipse([sx, y + 8, sx + 5, y + 13], fill=(60, 60, 60))
    # floodlights
    for lx in (20, w - 28):
        d.line([x + lx + 4, y + 2, x + lx + 4, y + 18], fill=(220, 220, 220), width=2)
        d.ellipse([x + lx, y, x + lx + 8, y + 8], fill=(255, 240, 160))
    # pitch + ball
    d.rectangle([x, y + h - 22, x + w, y + h], fill=(58, 140, 70))
    d.ellipse([x + w // 2 - 7, y + h - 18, x + w // 2 + 7, y + h - 4],
              fill=WHITE, outline=(40, 40, 40), width=1)
    d.polygon([(x + w // 2 - 3, y + h - 15), (x + w // 2 + 3, y + h - 15),
               (x + w // 2, y + h - 8)], fill=(40, 40, 40))


def scene_children(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 236, 244))
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(120, 150, 110))
    # sun
    d.ellipse([x + w - 30, y + 6, x + w - 12, y + 24], fill=(255, 214, 90))
    # checkpoint barrier
    d.rectangle([x + 10, y + 26, x + 70, y + 32], fill=(220, 60, 50))
    d.rectangle([x + 14, y + 32, x + 18, y + h - 14], fill=(90, 90, 90))
    d.rectangle([x + 62, y + 32, x + 66, y + h - 14], fill=(90, 90, 90))
    # mother + child
    d.ellipse([x + 100, y + 14, x + 112, y + 26], fill=(232, 190, 150))
    d.polygon([(x + 96, y + 26), (x + 116, y + 26), (x + 118, y + h - 14),
               (x + 94, y + h - 14)], fill=(140, 60, 90))
    d.ellipse([x + 122, y + 26, x + 130, y + 34], fill=(232, 190, 150))
    d.polygon([(x + 120, y + 34), (x + 132, y + 34), (x + 134, y + h - 14),
               (x + 118, y + h - 14)], fill=(52, 90, 140))
    # flag
    d.line([x + 152, y + 8, x + 152, y + 34], fill=(80, 80, 80), width=2)
    d.rectangle([x + 152, y + 8, x + 172, y + 14], fill=(60, 110, 200))
    d.rectangle([x + 152, y + 14, x + 172, y + 20], fill=(255, 220, 60))


SCENES = {
    "tula": scene_tula, "ferry": scene_ferry, "blackfriday": scene_blackfriday,
    "drones": scene_drones, "parliament": scene_parliament, "stocks": scene_stocks,
    "cricket": scene_cricket, "football": scene_football, "f1": scene_f1,
    "tennis": scene_tennis, "gaza": scene_gaza, "stadium": scene_stadium,
    "children": scene_children,
}

DESIGN_W, DESIGN_H = 316, 118


def paste_scene(img, key, x, y, w, h):
    """Render a scene at fixed design size, then scale it into its box."""
    layer = Image.new("RGB", (DESIGN_W, DESIGN_H), PAPER)
    ld = ImageDraw.Draw(layer)
    SCENES[key](ld, 0, 0, DESIGN_W, DESIGN_H)
    layer = layer.resize((w, h), Image.LANCZOS)
    img.paste(layer, (x, y))


# ---------------------------------------------------------------- map
CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 74),
     (-75, 72), (-65, 60), (-60, 47), (-70, 44), (-76, 36), (-81, 26),
     (-90, 21), (-97, 16), (-105, 20), (-115, 28), (-125, 40), (-124, 48),
     (-140, 60), (-158, 58), (-168, 66)],
    # Greenland
    [(-58, 64), (-44, 60), (-32, 68), (-22, 70), (-30, 76), (-55, 76), (-58, 64)],
    # South America
    [(-78, 8), (-72, 12), (-62, 10), (-52, 5), (-44, -3), (-35, -8),
     (-40, -20), (-48, -28), (-58, -35), (-65, -41), (-70, -50), (-73, -54),
     (-70, -30), (-75, -18), (-80, -6), (-78, 8)],
    # Africa
    [(-6, 35), (10, 37), (20, 32), (32, 31), (35, 28), (43, 12), (51, 11),
     (48, 0), (40, -10), (36, -18), (32, -26), (26, -33), (18, -35),
     (12, -18), (8, 4), (-8, 5), (-16, 12), (-6, 35)],
    # Eurasia
    [(-10, 36), (-9, 43), (0, 46), (-2, 49), (4, 52), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (40, 68), (55, 68),
     (68, 73), (75, 73), (90, 75), (105, 77), (120, 73), (140, 72), (158, 70),
     (170, 66), (178, 65), (170, 60), (162, 58), (158, 52), (142, 50),
     (140, 45), (135, 43), (130, 42), (127, 40), (122, 38), (120, 32),
     (110, 20), (108, 12), (105, 9), (100, 8), (98, 14), (92, 16), (88, 22),
     (80, 15), (77, 8), (72, 20), (66, 25), (60, 25), (56, 26), (52, 28),
     (48, 30), (43, 28), (40, 32), (36, 36), (30, 36), (26, 38), (22, 37),
     (19, 40), (12, 44), (8, 44), (3, 43), (0, 40), (-2, 37), (-9, 37),
     (-10, 36)],
    # Australia
    [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32), (136, -35),
     (140, -38), (146, -39), (150, -37), (153, -32), (153, -27), (146, -19),
     (142, -11), (136, -12), (132, -11), (126, -14), (122, -17), (118, -20),
     (113, -22)],
    # United Kingdom
    [(-5, 50), (-3, 53), (-5, 56), (-2, 58), (0, 53), (-1, 51), (-5, 50)],
    # Japan
    [(130, 31), (132, 33), (135, 34), (138, 35), (140, 38), (141, 41),
     (142, 44), (140, 42), (137, 37), (133, 35), (130, 33), (130, 31)],
    # New Zealand
    [(167, -45), (170, -42), (174, -41), (177, -38), (175, -37), (172, -40),
     (168, -44), (167, -45)],
]

# Display offsets for pins that would collide (true point -> drawn disc).
PIN_OFFSETS = {1: (16, -10), 2: (-10, 8), 6: (10, -8), 13: (-14, -12)}


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SEA)
    for poly in CONTINENTS:
        pts = [(x + (lon + 180) / 360 * w, y + (90 - lat) / 180 * h)
               for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=(180, 168, 134))
    for n, lat, lon in PINS:
        px = x + (lon + 180) / 360 * w
        py = y + (90 - lat) / 180 * h
        dx, dy = PIN_OFFSETS.get(n, (0, 0))
        cx, cy = px + dx, py + dy
        if (dx, dy) != (0, 0):
            d.line([px, py, cx, cy], fill=RED, width=1)
            d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=RED)
        badge(d, cx, cy, n, r=7)


# ---------------------------------------------------------------- layout
def fit_lines(draw, s, path, size, max_w, max_lines):
    """Wrap to at most max_lines; shrink font one step at a time if needed."""
    cur_size = size
    while True:
        cur = font(path, cur_size)
        lines = wrap(draw, s, cur, max_w)
        if len(lines) <= max_lines or cur_size <= 10:
            return lines, cur
        cur_size -= 1


def draw_featured(img, d, x, y, w, story):
    sc_h = 100
    paste_scene(img, story["scene"], x, y, w, sc_h)
    badge(d, x + 13, y + 13, story["n"], r=10)
    yy = y + sc_h + 4
    f_kick = font(SANS_B, 12)
    d.text((x, yy), story["city"], font=f_kick, fill=RED)
    yy += 15
    lines, f_head = fit_lines(d, story["head"], SERIF_B, 19, w, 2)
    for ln in lines:
        d.text((x, yy), ln, font=f_head, fill=INK)
        yy += f_head.size + 2
    yy += 1
    lines = wrap(d, story["deck"], font(SANS, 12), w)
    for ln in lines[:2]:
        d.text((x, yy), ln, font=font(SANS, 12), fill=(60, 60, 60))
        yy += 14
    yy += 1
    f_src = font(SANS_B, 11)
    d.text((x, yy), "SOURCE: %s [%s]" % (story["src"], story["status"]),
           font=f_src, fill=(70, 70, 70))
    yy += 15
    lines = wrap(d, "WHY IT MATTERS: " + story["why"], font(SERIF_I, 11), w)
    for ln in lines[:2]:
        d.text((x, yy), ln, font=font(SERIF_I, 11), fill=DARKRED)
        yy += 13
    return yy


def draw_small(img, d, x, y, w, story):
    sc_h = 44
    paste_scene(img, story["scene"], x, y, w, sc_h)
    badge(d, x + 11, y + 11, story["n"], r=9)
    yy = y + sc_h + 3
    f_kick = font(SANS_B, 10)
    d.text((x, yy), story["city"], font=f_kick, fill=RED)
    yy += 11
    lines, f_head = fit_lines(d, story["head"], SERIF_B, 13, w, 2)
    for ln in lines:
        d.text((x, yy), ln, font=f_head, fill=INK)
        yy += f_head.size + 1
    yy += 1
    f_deck = font(SANS, 11)
    for ln in wrap(d, story["deck"], f_deck, w)[:1]:
        d.text((x, yy), ln, font=f_deck, fill=(60, 60, 60))
        yy += 11
    f_src = font(SANS_B, 10)
    d.text((x, yy), "%s [%s]" % (story["src"], story["status"]),
           font=f_src, fill=(70, 70, 70))
    yy += 11
    return yy
    return yy


def draw_list_item(d, x, y, max_w, item):
    n, city, head, src, status = item
    f = font(SANS, 10)
    prefix = "%d %s — " % (n, city)
    suffix = " · %s · %s" % (src, status)
    words = head.split()
    while words:
        line = prefix + " ".join(words) + suffix
        if text_w(d, line, f) <= max_w:
            break
        words = words[:-1]
    line = prefix + " ".join(words) + ("…" if len(words) < len(head.split()) else "") + suffix
    d.text((x, y), line, font=f, fill=INK)
    return y + 14


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    y = 6
    # masthead
    f_mast = font(SERIF_B, 60)
    draw_center(d, y, "THE WORLD IN ONE DAY", f_mast, RED)
    y += 66
    # date band
    d.rectangle([MARGIN, y, W - MARGIN, y + 32], fill=BLACK)
    f_band = font(SANS_B, 21)
    draw_center(d, y + 5, "FRIDAY 27 NOVEMBER 2026  •  36 STORIES  •  9 REGIONS",
                f_band, WHITE)
    y += 36
    # deck
    deck = ("Ukrainian drones torch a missile-fuel plant, a Hong Kong ferry "
            "crashes, and Black Friday crowds hit the shops.")
    f_deck = font(SERIF_I, 17)
    for ln in wrap(d, deck, f_deck, CONTENT_W):
        draw_center(d, y, ln, f_deck, INK)
        y += 21
    y += 4
    # stat strip
    f_stat = font(SANS_B, 19)
    draw_center(d, y, "36 STORIES  •  9 REGIONS  •  25+ SOURCES  •  16 FIELDS",
                f_stat, DARKRED)
    y += 26
    # region bar
    total = sum(c for _, _, c in REGIONS)
    bar_w = CONTENT_W - 18
    widths = []
    acc = 0
    for name, col, c in REGIONS[:-1]:
        wdt = round(c / total * bar_w)
        widths.append(wdt)
        acc += wdt
    widths.append(bar_w - acc)
    bx = MARGIN
    for (name, col, c), wdt in zip(REGIONS[:-1], widths):
        d.rectangle([bx, y, bx + wdt, y + 14], fill=col)
        if wdt >= 24:
            f_cnt = font(SANS_B, 11)
            t = str(c)
            d.text((bx + (wdt - text_w(d, t, f_cnt)) / 2, y + 1), t,
                   font=f_cnt, fill=WHITE)
        bx += wdt
    d.rectangle([bx, y, bx + 18, y + 14], fill=REGIONS[-1][1])
    f_cnt = font(SANS_B, 11)
    d.text((bx + 5, y + 1), "0", font=f_cnt, fill=WHITE)
    y += 18
    f_leg = font(SANS, 10)
    leg = "  ·  ".join("%s %d" % (n, c) for n, _, c in REGIONS)
    draw_center(d, y, leg, f_leg, (90, 86, 74))
    y += 15
    # featured row
    col_w = (CONTENT_W - 2 * 12) // 3
    for i, story in enumerate(FEATURED):
        draw_featured(img, d, MARGIN + i * (col_w + 12), y, col_w, story)
    y += 232
    # small cards: 2 rows x 5
    sc_w = (CONTENT_W - 4 * 11) // 5
    for row in range(2):
        for col in range(5):
            story = SMALL[row * 5 + col]
            draw_small(img, d, MARGIN + col * (sc_w + 11), y, sc_w, story)
        y += 110
    y += 4
    # timeline
    f_tl = font(SANS_B, 14)
    d.text((MARGIN, y), "THE DAY IN UTC", font=f_tl, fill=RED)
    d.line([MARGIN + 132, y + 8, W - MARGIN, y + 8], fill=LINE, width=1)
    y += 20
    tw = CONTENT_W // 8
    for i, (t, txt) in enumerate(TIMELINE):
        ex = MARGIN + i * tw
        d.text((ex, y), t, font=font(SANS_B, 12), fill=INK)
        f_tt = font(SANS, 11)
        yy = y + 14
        for ln in wrap(d, txt, f_tt, tw - 8)[:2]:
            d.text((ex, yy), ln, font=f_tt, fill=(60, 60, 60))
            yy += 12
    y += 40
    # map + list headers
    f_sec = font(SANS_B, 12)
    d.text((MARGIN, y), "WORLD MAP — 13 STORIES PINNED", font=f_sec, fill=RED)
    list_x = MARGIN + 272
    d.text((list_x, y), "THE REST OF THE DAY — STORIES 14–36", font=f_sec, fill=RED)
    y += 17
    map_h = 150
    draw_map(d, MARGIN, y, 260, map_h)
    f_mapleg = font(SANS, 10)
    d.text((MARGIN, y + map_h + 3),
           "Pins 1–13 match the illustrated stories above.",
           font=f_mapleg, fill=(90, 86, 74))
    col_w2 = (W - MARGIN - list_x - 10) // 2
    yy = y
    for i, item in enumerate(LIST):
        cx = list_x + (i // 12) * (col_w2 + 10)
        cy = y + (i % 12) * 14
        draw_list_item(d, cx, cy, col_w2, item)
    y += map_h + 20
    # DATE CHECK
    d.rectangle([MARGIN, y, W - MARGIN, y + 62], outline=RED, width=2)
    d.text((MARGIN + 8, y + 4), "DATE CHECK — LEFT OUT, NOT 27 NOVEMBER",
           font=font(SANS_B, 13), fill=RED)
    f_dc = font(SANS, 11)
    items = "  ·  ".join("%s (%s)" % (t, dt) for t, dt in DATE_CHECK)
    yy = y + 21
    for ln in wrap(d, items, f_dc, CONTENT_W - 16)[:2]:
        d.text((MARGIN + 8, yy), ln, font=f_dc, fill=INK)
        yy += 13
    f_ny = font(SANS_B, 11)
    d.text((MARGIN + 8, yy + 1),
           "NOT YET: " + "  ·  ".join(NOT_YET), font=f_ny, fill=DARKRED)
    y += 64
    # footer
    d.line([MARGIN, y, W - MARGIN, y], fill=LINE, width=1)
    y += 5
    f_foot = font(SERIF_I, 13)
    draw_center(d, y, "Every story here happened or was first reported on "
                "Friday 27 November 2026.", f_foot, INK)
    y += 17
    f_leg2 = font(SANS, 10)
    leg2 = ("LABELS — OFFICIAL: authority numbers/actions  ·  CONFIRMED: 2+ outlets  ·  "
            "REPORTED: 1 outlet  ·  CLAIM: unverified claim  ·  "
            "ONGOING: still unfolding  ·  SCHEDULED TODAY: set for today.")
    for ln in wrap(d, leg2, f_leg2, CONTENT_W):
        draw_center(d, y, ln, f_leg2, (90, 86, 74))
        y += 12
    y += 2
    draw_center(d, y, "Scenes are drawn illustrations, not photographs. Original "
                "vector art & map.  36 stories  ·  9 regions  ·  25+ sources  ·  16 fields.",
                font(SANS, 10), (90, 86, 74))
    y += 14
    draw_center(d, y, "THE WORLD IN ONE DAY — FRIDAY 27 NOVEMBER 2026",
                font(SANS_B, 12), RED)
    return img


def main():
    img = build()
    img.save("entry.png", format="PNG")
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
