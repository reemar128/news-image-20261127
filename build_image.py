"""Build the news-image-20261127 v2 entry image.

Fresh code, written 28 Nov 2026 for Friday 27 November 2026.
Program date: 27 November 2026. Deterministic: same input -> same PNG.
"""
import hashlib
import os
from PIL import Image, ImageDraw, ImageFont

DATE_STR = "FRIDAY 27 NOVEMBER 2026"
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(OUT_DIR, "entry.png")

W, H = 2480, 4220
M = 70                      # side margin
CW = W - 2 * M              # content width

PAPER = (251, 246, 236)
INK = (26, 26, 26)
MUTED = (90, 84, 74)
RED = (176, 30, 36)
DARKRED = (122, 20, 26)
NAVY = (31, 58, 95)
TEAL = (20, 120, 110)
GOLD = (176, 141, 12)
RULE = (26, 26, 26)
CARD = (255, 255, 255)
CARD_LINE = (205, 196, 180)
LIGHT = (242, 236, 224)

SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        pass
    serif = "Serif" in path
    bold = "Bold" in path
    italic = "Italic" in path
    name = "DejaVuSerif" if serif else "DejaVuSans"
    if bold:
        name += "-Bold"
    elif italic:
        name += "-Italic" if serif else "-Oblique"
    try:
        return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/%s.ttf" % name, size)
    except OSError:
        pass
    try:
        return ImageFont.load_default(size)
    except TypeError:
        return ImageFont.load_default()


def wrap(d, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(d, x, y, text, fnt, fill, max_w, lh, max_lines=None):
    lines = wrap(d, text, fnt, max_w)
    if max_lines:
        lines = lines[:max_lines]
    for line in lines:
        d.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def status_color(status):
    return {
        "OFFICIAL": (31, 58, 95),
        "CONFIRMED": (30, 110, 60),
        "REPORTED": (150, 100, 10),
        "CLAIM": (122, 40, 120),
        "ONGOING": (90, 84, 74),
    }.get(status, MUTED)


REGION_COLORS = {
    "Ukraine/Russia": (122, 31, 31),
    "East Asia": (176, 58, 46),
    "North America": (31, 97, 141),
    "Europe": (46, 110, 160),
    "Oceania": (20, 143, 119),
    "Africa": (176, 141, 12),
    "Middle East": (125, 60, 152),
    "Latin America": (202, 111, 30),
    "South Asia": (17, 122, 101),
}

# ---------------------------------------------------------------- stories
# n, city, region, field, headline, deck, source, status, why (featured only)
STORIES = [
    dict(n=1, city="TULA, RUSSIA", region="Ukraine/Russia", field="war",
         head="Drones set Russian missile-fuel plant ablaze",
         deck="Fire at the Efremov plant, which makes solid-rocket-fuel binder for Iskander missiles; the town power plant was hit too.",
         src="Kyiv Independent / ASTRA", status="CONFIRMED",
         why="Ukraine is now striking the factories behind Russia's missile campaign, not just the launchers."),
    dict(n=2, city="HONG KONG", region="East Asia", field="disaster",
         head="Ferry slams into floating dock — 24 hurt",
         deck="High-speed ferry to Shenzhen struck a dry dock off Tsing Yi at 09:21; its bow was dented across 10 metres and four people were seriously hurt.",
         src="SCMP / HK Police", status="OFFICIAL",
         why="One of Hong Kong's worst ferry crashes in years — a helm fault is suspected."),
    dict(n=3, city="UNITED STATES", region="North America", field="retail",
         head="Shoppers flood stores for Black Friday",
         deck="Half of holiday shoppers plan to use AI tools; Adobe sees $12.9bn online today and $275bn for the season.",
         src="AP / Adobe / NRF", status="CONFIRMED",
         why="The year's biggest shopping day tests whether US consumers still spend as prices bite."),
    dict(n=4, city="KYIV", region="Ukraine/Russia", field="war",
         head="Russia fires 155 drones at Ukraine",
         deck="110 shot down; 1 killed in Kryvyi Rih, 6 hurt in Izium.",
         src="Ukrainian Air Force", status="CONFIRMED"),
    dict(n=5, city="BRUSSELS", region="Europe", field="politics",
         head="EU budget summit collapses",
         deck="Leaders quit after 12 hours; no deal on the €1.78tn plan.",
         src="AP / Reuters", status="CONFIRMED"),
    dict(n=6, city="WELLINGTON", region="Oceania", field="politics",
         head="NZ final count: hung parliament",
         deck="Coalition 65 of 130 — one seat short; Opportunity Party holds the balance.",
         src="NZ Electoral Commission", status="OFFICIAL"),
    dict(n=7, city="SHANGHAI", region="East Asia", field="markets",
         head="China stocks soar most in two years",
         deck="Shanghai +3.7%, Shenzhen +7.2% as the 'national team' steps in.",
         src="Reuters / Xinhua", status="OFFICIAL"),
    dict(n=8, city="NEW YORK", region="North America", field="markets",
         head="Wall Street roars back: Dow +592",
         deck="Nasdaq +2.3%; best week since 2022 as chips rebound.",
         src="Barron's / CNBC", status="CONFIRMED"),
    dict(n=9, city="PITTSBURGH", region="North America", field="sport",
         head="Steelers crush Broncos 27–5",
         deck="Two defensive TDs in the first game since Rodgers' release.",
         src="Reuters / AP", status="CONFIRMED"),
    dict(n=10, city="LUSAIL", region="Middle East", field="sport",
         head="Antonelli tops both Qatar practices",
         deck="New world champion fastest in FP1 and FP2 for Mercedes.",
         src="Formula1.com", status="CONFIRMED"),
    dict(n=11, city="GAZA", region="Middle East", field="war",
         head="Five killed in Gaza on Friday",
         deck="Strikes in Gaza City, Muwasi and Jabaliya; factions press the Board of Peace.",
         src="AP", status="REPORTED"),
    dict(n=12, city="UKRAINE BORDER", region="Ukraine/Russia", field="humanitarian",
         head="Nine children come home from Russia",
         deck="Return via Belarus with Melania Trump's mediation; 40 now back.",
         src="Kyiv Independent", status="CONFIRMED"),
    dict(n=13, city="ISLAMABAD", region="Middle East", field="diplomacy",
         head="Mecca pact allies vow to defend Saudi Arabia",
         deck="Pakistan, Turkey and Saudi Arabia meet; Erdoğan ratifies the pact.",
         src="AP / Anadolu", status="CONFIRMED"),
    dict(n=14, city="NEW YORK", region="North America", field="markets",
         head="Wall Street reopens for a half session; futures point higher",
         deck="Shortened Black Friday session closes 13:00 ET; S&P futures +0.8%.",
         src="Reuters / Barron's", status="CONFIRMED"),
    dict(n=15, city="GLOBAL", region="North America", field="economy",
         head="Dollar heads for third monthly gain; Dec Fed hike near-certain",
         deck="Futures imply a 99% chance of a 25bp December rate rise.",
         src="Reuters", status="CONFIRMED"),
    dict(n=16, city="SYDNEY", region="Oceania", field="security",
         head="Australia sanctions two men over IRGC-linked arson",
         deck="Named for the first time over the 2024 Sydney and Melbourne attacks.",
         src="Reuters", status="OFFICIAL"),
    dict(n=17, city="SEOUL", region="East Asia", field="politics",
         head="South Korea repatriates six North Koreans by sea",
         deck="Crew of a drifting boat sent home; a seventh chose to stay.",
         src="Reuters", status="OFFICIAL"),
    dict(n=18, city="SEOUL", region="East Asia", field="education",
         head="Exam cheating jumps ~70%; smart-device cases up 3.6×",
         deck="474 misconduct cases in this year's college entrance exam.",
         src="Yonhap", status="OFFICIAL"),
    dict(n=19, city="BEIJING", region="East Asia", field="economy",
         head="China industrial profits +20.1% in October",
         deck="Fastest in five months; electronics profits roughly doubled.",
         src="NBS / Reuters", status="OFFICIAL"),
    dict(n=20, city="TOKYO", region="East Asia", field="politics",
         head="Upper house rejects censure of education minister, 124–120",
         deck="Seki stays in office; the margin exposes Takaichi's minority coalition.",
         src="Kyodo", status="OFFICIAL"),
    dict(n=21, city="TOKYO", region="East Asia", field="defence",
         head="Japan eyes ¥56.3tn five-year defence plan",
         deck="About $353bn from fiscal 2027, below what defence officials sought.",
         src="Reuters / Asahi", status="REPORTED"),
    dict(n=22, city="JOHANNESBURG", region="Africa", field="infrastructure",
         head="Power outage hits O.R. Tambo domestic terminal",
         deck="Passengers queued for hours as technicians worked on site.",
         src="ACSA", status="OFFICIAL"),
    dict(n=23, city="HONIARA", region="Oceania", field="science",
         head="M5.1 quake off Solomon Islands; no tsunami threat",
         deck="Depth ~74 km in the Solomon Sea; no damage reported.",
         src="USGS", status="OFFICIAL"),
    dict(n=24, city="CHRISTCHURCH", region="Oceania", field="sport",
         head="NZ 246/5 at stumps, Day 1 of 2nd Test vs India",
         deck="Blundell 53* rescues the hosts after a collapse to 110/4.",
         src="Reuters", status="CONFIRMED"),
    dict(n=25, city="PARIS", region="Europe", field="economy",
         head="France inflation cools to 2.9% in November",
         deck="Down from 3.4% in October and below the 3.2% forecast.",
         src="INSEE / Reuters", status="OFFICIAL"),
    dict(n=26, city="BERLIN", region="Europe", field="economy",
         head="German jobless +9,000; rate steady at 6.4%",
         deck="3.025 million unemployed; the recovery has not revived hiring.",
         src="Federal Employment Agency", status="OFFICIAL"),
    dict(n=27, city="NAIROBI", region="Africa", field="law",
         head="Ex-governor Obado jailed 25 years for Sharon Otieno murder",
         deck="Eight-year trial ends; two co-accused jailed 25 and 18 years.",
         src="Capital FM", status="OFFICIAL"),
    dict(n=28, city="WASHINGTON", region="North America", field="trade",
         head="US goods deficit widens to $149.5bn in October",
         deck="Widest since March 2025, above the $133bn consensus.",
         src="US Census / Reuters", status="OFFICIAL"),
    dict(n=29, city="BRISBANE", region="Oceania", field="sport",
         head="England beat Australia in 3rd T20I; Overton 5–12",
         deck="Australia all out for 108, their lowest home T20I total.",
         src="ESPNcricinfo", status="CONFIRMED"),
    dict(n=30, city="DURBAN", region="Africa", field="politics",
         head="Phakathi elected eThekwini mayor, 139–75",
         deck="MK Party chair wins after an ANC deal; vows to fix the water crisis.",
         src="ANA / IOL", status="OFFICIAL"),
    dict(n=31, city="BRUSSELS", region="Europe", field="economy",
         head="Eurozone sentiment falls to 95.8, lowest since June",
         deck="Third straight monthly fall; industry and construction drag.",
         src="European Commission", status="OFFICIAL"),
    dict(n=32, city="BOLOGNA", region="Europe", field="sport",
         head="Italy beat Czechia 2–1, reach fourth straight Davis Cup final",
         deck="Musetti wins the deciding doubles; 16th straight tie win.",
         src="Reuters", status="CONFIRMED"),
    dict(n=33, city="NOTTINGHAM", region="Europe", field="sport",
         head="Forest beat Chelsea 3–2; Gibbs-White double",
         deck="Chelsea's third straight defeat piles pressure on Alonso.",
         src="Reuters / AP", status="CONFIRMED"),
    dict(n=34, city="EUROPE", region="Europe", field="sport",
         head="Werder rescue 3–3 draw; Brest go third",
         deck="Füllkrug's 90+3' equaliser caps a comeback from 3–1 down.",
         src="AP / Bundesliga.com", status="CONFIRMED"),
    dict(n=35, city="RIO DE JANEIRO", region="Latin America", field="sport",
         head="Cruzeiro beat Fluminense 1–0, seal Libertadores spot",
         deck="Kaio Jorge scores in the 3rd minute at the Maracanã.",
         src="ESPN Brasil", status="CONFIRMED"),
    dict(n=36, city="KYIV", region="Ukraine/Russia", field="politics",
         head="Zelenskyy: Trump calling Putin 'my friend' is 'strange'",
         deck="'He can't be a friend' — an aggressor and a killer, he tells the BBC.",
         src="AP / BBC", status="CONFIRMED"),
    dict(n=37, city="BEIRUT", region="Middle East", field="diplomacy",
         head="Lebanon proposes UN peacekeepers stay on past mandate",
         deck="France prepares a resolution to extend UNIFIL functions.",
         src="AP", status="REPORTED"),
    dict(n=38, city="PERTH", region="Oceania", field="sport",
         head="Scorchers beat Hurricanes by 17 runs in WBBL",
         deck="Kemp's 58 rescues Perth from 4–38; top-two berth locked in.",
         src="AAP", status="CONFIRMED"),
    dict(n=39, city="DOHA", region="Middle East", field="sport",
         head="Japan hit Honduras 7–0 as U-17 group stage ends",
         deck="Kitahara hat-trick; Brazil and Serbia top their groups.",
         src="FIFA.com", status="CONFIRMED"),
    dict(n=40, city="DOHA", region="South Asia", field="sport",
         head="Pakistan Shaheens reach Rising Stars Asia Cup final",
         deck="Beat Bangladesh A by 5 wickets; face Sri Lanka A on Sunday.",
         src="ESPNcricinfo", status="CONFIRMED"),
]

TIMELINE = [
    ("00:07", "M5.1 quake, Solomon Sea"),
    ("01:00", "NZ final count: hung parliament"),
    ("01:21", "Ferry crash off Tsing Yi"),
    ("02:30", "China profits +20.1%"),
    ("10:00", "Eurozone sentiment 95.8"),
    ("13:30", "US goods deficit $149.5bn"),
    ("18:00", "Wall Street closes: Dow +592"),
    ("23:00", "Cruzeiro 1–0 Fluminense"),
]

DATE_CHECK = [
    ("Kuwait drone strike kills 2 Italians", "Thu 26 Nov"),
    ("Kyiv ballistic-missile barrage", "Thu 26 Nov"),
    ("Taylor Swift 'The Encore' reissue", "released 25 Sep 2026"),
    ("Bills 13–10 Chiefs, Thanksgiving game", "Thu 26 Nov (US)"),
    ("Bears 39–35 Lions; Eagles 39–38 Cowboys", "Thu 26 Nov"),
    ("Chess Game 3, Gukesh–Sindarov draw", "Thu 26 Nov"),
    ("Wall Street close, Dow 50,182.95", "Wed 25 Nov"),
    ("Trump tariff plans on 14 partners", "Wed 25 Nov"),
    ("Hat Yai flooding deaths (33)", "weekend 28–29 Nov"),
]
NOT_YET = ("Lakers–Spurs NBA Cup final (tips off 02:30 UTC Sat) · Duterte ICC trial starts Mon 30 Nov",)


# ---------------------------------------------------------------- scenes
def _flame(d, cx, base, w, hgt, cols):
    pts = [(cx - w, base), (cx - w * 0.55, base - hgt * 0.55),
           (cx - w * 0.15, base - hgt), (cx + w * 0.25, base - hgt * 0.6),
           (cx + w, base)]
    d.polygon(pts, fill=cols[0])
    pts2 = [(cx - w * 0.55, base), (cx - w * 0.2, base - hgt * 0.5),
            (cx, base - hgt * 0.72), (cx + w * 0.3, base - hgt * 0.35),
            (cx + w * 0.55, base)]
    d.polygon(pts2, fill=cols[1])


def scene_fire(w, h):
    img = Image.new("RGB", (w, h), (16, 20, 38))
    d = ImageDraw.Draw(img)
    for i in range(5):
        d.ellipse([w * 0.12 + i * 30, 18 + i * 7, w * 0.2 + i * 30, 60 + i * 7],
                  fill=(240, 230, 200))
    # apartment blocks
    for x, bw, bh in [(0, w * 0.16, h * 0.42), (w * 0.17, w * 0.13, h * 0.52),
                      (w * 0.82, w * 0.18, h * 0.46)]:
        d.rectangle([x, h - bh, x + bw, h], fill=(38, 42, 60))
        for wy in range(int(h - bh + 12), h - 8, 26):
            for wx in range(int(x + 10), int(x + bw - 12), 26):
                d.rectangle([wx, wy, wx + 12, wy + 14], fill=(250, 200, 90))
    # factory
    d.rectangle([w * 0.32, h * 0.55, w * 0.68, h], fill=(52, 48, 52))
    d.rectangle([w * 0.36, h * 0.34, w * 0.42, h * 0.55], fill=(52, 48, 52))
    d.rectangle([w * 0.60, h * 0.40, w * 0.65, h * 0.55], fill=(52, 48, 52))
    d.rectangle([w * 0.34, h * 0.52, w * 0.66, h * 0.58], fill=(30, 28, 32))
    # flames + smoke
    _flame(d, w * 0.42, h * 0.56, w * 0.09, h * 0.30, [(255, 110, 20), (255, 200, 60)])
    _flame(d, w * 0.58, h * 0.58, w * 0.07, h * 0.24, [(255, 110, 20), (255, 200, 60)])
    _flame(d, w * 0.50, h * 0.52, w * 0.05, h * 0.18, [(255, 140, 40), (255, 220, 90)])
    for cx, cy, r in [(w * 0.40, h * 0.16, 34), (w * 0.48, h * 0.10, 42),
                      (w * 0.57, h * 0.14, 36), (w * 0.52, h * 0.05, 28)]:
        d.ellipse([cx - r, cy - r * 0.7, cx + r, cy + r * 0.7], fill=(70, 70, 80))
    d.rectangle([0, h - 6, w, h], fill=(255, 140, 40))
    return img


def scene_ferry(w, h):
    img = Image.new("RGB", (w, h), (178, 216, 235))
    d = ImageDraw.Draw(img)
    d.ellipse([w * 0.78, h * 0.06, w * 0.92, h * 0.20], fill=(255, 244, 190))
    # floating dry dock
    d.rectangle([w * 0.62, h * 0.52, w, h * 0.72], fill=(120, 84, 50))
    d.rectangle([w * 0.66, h * 0.38, w * 0.70, h * 0.52], fill=(90, 62, 36))
    d.rectangle([w * 0.66, h * 0.34, w * 0.92, h * 0.40], fill=(150, 110, 60))
    d.line([w * 0.70, h * 0.40, w * 0.88, h * 0.40], fill=(60, 40, 20), width=4)
    # sea
    d.rectangle([0, h * 0.72, w, h], fill=(38, 110, 160))
    for i in range(6):
        x0 = (i * w // 6 + 20) % w
        d.arc([x0, h * 0.76, x0 + 90, h * 0.92], 200, 340, fill=(255, 255, 255), width=5)
    # ferry hull with dented bow
    hull = [(w * 0.02, h * 0.60), (w * 0.42, h * 0.60), (w * 0.50, h * 0.66),
            (w * 0.47, h * 0.70), (w * 0.44, h * 0.74), (w * 0.40, h * 0.72),
            (w * 0.10, h * 0.74), (w * 0.02, h * 0.70)]
    d.polygon(hull, fill=(240, 240, 240))
    d.polygon([(w * 0.42, h * 0.60), (w * 0.50, h * 0.66), (w * 0.47, h * 0.70),
               (w * 0.44, h * 0.74), (w * 0.40, h * 0.72), (w * 0.40, h * 0.60)],
              fill=(60, 60, 66))
    d.rectangle([w * 0.04, h * 0.44, w * 0.40, h * 0.60], fill=(255, 255, 255))
    d.rectangle([w * 0.04, h * 0.56, w * 0.40, h * 0.60], fill=(200, 30, 40))
    for i in range(6):
        d.rectangle([w * 0.06 + i * w * 0.055, h * 0.47, w * 0.09 + i * w * 0.055, h * 0.53],
                    fill=(40, 90, 140))
    d.rectangle([w * 0.08, h * 0.36, w * 0.16, h * 0.44], fill=(220, 220, 220))
    d.rectangle([w * 0.30, h * 0.36, w * 0.36, h * 0.44], fill=(220, 220, 220))
    # lifeboat + waves splash
    d.ellipse([w * 0.52, h * 0.78, w * 0.62, h * 0.86], fill=(255, 120, 30))
    d.ellipse([w * 0.55, h * 0.80, w * 0.59, h * 0.84], fill=(255, 255, 255))
    return img


def scene_blackfriday(w, h):
    img = Image.new("RGB", (w, h), (245, 235, 220))
    d = ImageDraw.Draw(img)
    # storefront
    d.rectangle([0, 0, w, h * 0.42], fill=(176, 30, 36))
    for i in range(9):
        x0 = i * w // 9
        d.polygon([(x0, 0), (x0 + w // 18, 0), (x0 + w // 18, h * 0.12),
                   (x0, h * 0.12)], fill=(255, 255, 255))
    d.rectangle([w * 0.30, h * 0.16, w * 0.70, h * 0.34], fill=(255, 255, 255))
    d.text((w * 0.50, h * 0.25), "SALE  -50%", font=font(SANS_B, int(h * 0.11)),
           fill=(176, 30, 36), anchor="mm")
    d.rectangle([w * 0.06, h * 0.46, w * 0.30, h * 0.78], fill=(70, 130, 180))
    d.rectangle([w * 0.70, h * 0.46, w * 0.94, h * 0.78], fill=(70, 130, 180))
    d.rectangle([w * 0.36, h * 0.46, w * 0.64, h * 0.78], fill=(40, 60, 90))
    # crowd
    cols = [(220, 60, 60), (40, 90, 160), (30, 140, 80), (200, 150, 30),
            (130, 60, 160), (220, 120, 40)]
    for i in range(8):
        x = w * (0.05 + i * 0.115)
        c = cols[i % len(cols)]
        d.ellipse([x, h * 0.74, x + w * 0.075, h * 0.74 + w * 0.075], fill=(232, 190, 150))
        d.polygon([(x - w * 0.01, h), (x - w * 0.01, h * 0.84),
                   (x + w * 0.085, h * 0.84), (x + w * 0.085, h)], fill=c)
        d.rectangle([x + w * 0.075, h * 0.86, x + w * 0.11, h * 0.95], fill=(176, 30, 36))
    # shopping cart
    d.rectangle([w * 0.42, h * 0.86, w * 0.56, h * 0.94], fill=(120, 120, 120))
    d.ellipse([w * 0.44, h * 0.94, w * 0.47, h * 0.97], fill=(40, 40, 40))
    d.ellipse([w * 0.52, h * 0.94, w * 0.55, h * 0.97], fill=(40, 40, 40))
    return img


def scene_drones(w, h):
    img = Image.new("RGB", (w, h), (14, 18, 40))
    d = ImageDraw.Draw(img)
    for sx, sy in [(0.08, 0.12), (0.25, 0.06), (0.5, 0.15), (0.7, 0.08),
                   (0.9, 0.14), (0.35, 0.22), (0.6, 0.25)]:
        d.ellipse([w * sx, h * sy, w * sx + 5, h * sy + 5], fill=(255, 255, 255))
    # city silhouette
    for x, bw, bh in [(0, w * 0.2, h * 0.3), (w * 0.22, w * 0.16, h * 0.42),
                      (w * 0.62, w * 0.18, h * 0.36), (w * 0.82, w * 0.18, h * 0.28)]:
        d.rectangle([x, h - bh, x + bw, h], fill=(30, 34, 52))
        for wy in range(int(h - bh + 10), h - 6, 22):
            for wx in range(int(x + 8), int(x + bw - 10), 22):
                d.rectangle([wx, wy, wx + 9, wy + 11], fill=(250, 200, 90))
    # explosions
    for cx, cy, r in [(w * 0.45, h * 0.55, 46), (w * 0.72, h * 0.42, 34)]:
        for rr, col in [(r, (255, 140, 30)), (r * 0.65, (255, 200, 60)),
                        (r * 0.35, (255, 240, 160))]:
            d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=col)
    # drones
    for cx, cy, s in [(w * 0.2, h * 0.25, 16), (w * 0.55, h * 0.18, 13),
                      (w * 0.85, h * 0.3, 15)]:
        d.line([cx - s, cy, cx + s, cy], fill=(200, 200, 200), width=4)
        d.line([cx, cy - s * 0.5, cx, cy + s * 0.5], fill=(200, 200, 200), width=4)
        d.ellipse([cx - s * 0.9, cy - 3, cx - s * 0.4, cy + 3], fill=(220, 220, 220))
        d.ellipse([cx + s * 0.4, cy - 3, cx + s * 0.9, cy + 3], fill=(220, 220, 220))
        d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(255, 80, 60))
    # searchlight beams
    d.polygon([(w * 0.30, h), (w * 0.34, h), (w * 0.55, h * 0.15), (w * 0.48, h * 0.15)],
              fill=(255, 250, 200))
    return img


def scene_eu(w, h):
    img = Image.new("RGB", (w, h), (0, 51, 153))
    d = ImageDraw.Draw(img)
    # circle of stars
    import math
    cx, cy, r = w * 0.5, h * 0.42, h * 0.30
    for i in range(12):
        a = 2 * math.pi * i / 12 - math.pi / 2
        sx, sy = cx + r * math.cos(a), cy + r * math.sin(a)
        d.ellipse([sx - 8, sy - 8, sx + 8, sy + 8], fill=(255, 204, 0))
    # broken document / euro
    d.rectangle([w * 0.36, h * 0.62, w * 0.64, h * 0.92], fill=(255, 255, 255))
    d.polygon([(w * 0.36, h * 0.62), (w * 0.50, h * 0.62), (w * 0.44, h * 0.77),
               (w * 0.50, h * 0.92), (w * 0.36, h * 0.92)], fill=(230, 230, 230))
    d.text((w * 0.50, h * 0.77), "€", font=font(SERIF_B, int(h * 0.22)),
           fill=(176, 30, 36), anchor="mm")
    d.line([w * 0.50, h * 0.62, w * 0.44, h * 0.77, w * 0.50, h * 0.92],
           fill=(176, 30, 36), width=5)
    return img


def scene_nz(w, h):
    img = Image.new("RGB", (w, h), (190, 225, 245))
    d = ImageDraw.Draw(img)
    d.ellipse([w * 0.80, h * 0.06, w * 0.92, h * 0.18], fill=(255, 240, 170))
    # hills
    d.polygon([(0, h * 0.62), (w * 0.35, h * 0.42), (w * 0.7, h * 0.62), (w, h * 0.55),
               (w, h), (0, h)], fill=(80, 160, 90))
    # Beehive tower
    d.rectangle([w * 0.14, h * 0.30, w * 0.34, h * 0.72], fill=(200, 190, 170))
    for i in range(4):
        yy = h * (0.34 + i * 0.09)
        d.rectangle([w * 0.14, yy, w * 0.34, yy + 5], fill=(120, 110, 95))
    d.ellipse([w * 0.16, h * 0.20, w * 0.32, h * 0.32], fill=(200, 190, 170))
    # parliament house
    d.rectangle([w * 0.40, h * 0.48, w * 0.62, h * 0.72], fill=(230, 225, 210))
    d.polygon([(w * 0.38, h * 0.48), (w * 0.51, h * 0.36), (w * 0.64, h * 0.48)],
              fill=(160, 40, 40))
    # ballot box + tick
    d.rectangle([w * 0.70, h * 0.58, w * 0.92, h * 0.78], fill=(255, 255, 255))
    d.rectangle([w * 0.70, h * 0.58, w * 0.92, h * 0.64], fill=(176, 30, 36))
    d.line([w * 0.74, h * 0.70, w * 0.79, h * 0.76, w * 0.89, h * 0.63],
           fill=(30, 140, 70), width=7)
    # seat bars 65 vs 65
    d.rectangle([w * 0.66, h * 0.84, w * 0.80, h * 0.90], fill=(40, 90, 160))
    d.rectangle([w * 0.66, h * 0.92, w * 0.80, h * 0.98], fill=(200, 60, 60))
    d.text((w * 0.82, h * 0.87), "65–65", font=font(SANS_B, int(h * 0.07)),
           fill=(26, 26, 26), anchor="lm")
    return img


def scene_stocks(w, h):
    img = Image.new("RGB", (w, h), (255, 255, 255))
    d = ImageDraw.Draw(img)
    # skyline
    for x, bw, bh in [(0, w * 0.14, h * 0.30), (w * 0.16, w * 0.12, h * 0.45),
                      (w * 0.30, w * 0.14, h * 0.36), (w * 0.86, w * 0.14, h * 0.40)]:
        d.rectangle([x, h - bh, x + bw, h], fill=(220, 225, 230))
    # bars
    vals = [0.25, 0.32, 0.28, 0.45, 0.40, 0.58, 0.52, 0.72, 0.85]
    bw = w * 0.075
    for i, v in enumerate(vals):
        x0 = w * 0.06 + i * (bw + w * 0.015)
        col = (30, 160, 80) if i % 3 else (200, 50, 50)
        d.rectangle([x0, h * 0.78 - h * v * 0.55, x0 + bw, h * 0.78], fill=col)
    # rising arrow
    pts = [(w * 0.06, h * 0.62), (w * 0.24, h * 0.52), (w * 0.42, h * 0.55),
           (w * 0.60, h * 0.38), (w * 0.78, h * 0.42), (w * 0.94, h * 0.18)]
    d.line(pts, fill=(20, 120, 60), width=8, joint="curve")
    d.polygon([(w * 0.94, h * 0.18), (w * 0.86, h * 0.20), (w * 0.92, h * 0.28)],
              fill=(20, 120, 60))
    d.text((w * 0.50, h * 0.10), "+3.7%", font=font(SANS_B, int(h * 0.16)),
           fill=(20, 120, 60), anchor="mm")
    return img


def scene_wallstreet(w, h):
    img = Image.new("RGB", (w, h), (240, 235, 220))
    d = ImageDraw.Draw(img)
    # NYSE facade
    d.rectangle([w * 0.06, h * 0.30, w * 0.94, h * 0.78], fill=(225, 218, 200))
    d.polygon([(w * 0.04, h * 0.30), (w * 0.50, h * 0.08), (w * 0.96, h * 0.30)],
              fill=(200, 192, 172))
    d.ellipse([w * 0.46, h * 0.14, w * 0.54, h * 0.24], fill=(176, 30, 36))
    for i in range(6):
        x0 = w * (0.10 + i * 0.145)
        d.rectangle([x0, h * 0.34, x0 + w * 0.07, h * 0.74], fill=(250, 246, 236))
        d.rectangle([x0, h * 0.34, x0 + w * 0.07, h * 0.38], fill=(180, 172, 152))
    # ticker arrow
    pts = [(w * 0.08, h * 0.92), (w * 0.30, h * 0.82), (w * 0.52, h * 0.86),
           (w * 0.74, h * 0.66), (w * 0.92, h * 0.60)]
    d.line(pts, fill=(20, 120, 60), width=8, joint="curve")
    d.polygon([(w * 0.92, h * 0.60), (w * 0.84, h * 0.60), (w * 0.90, h * 0.70)],
              fill=(20, 120, 60))
    d.text((w * 0.50, h * 0.52), "DOW +592", font=font(SANS_B, int(h * 0.11)),
           fill=(20, 120, 60), anchor="mm")
    return img


def scene_steelers(w, h):
    img = Image.new("RGB", (w, h), (120, 170, 220))
    d = ImageDraw.Draw(img)
    for i in range(12):
        d.line([(i * 40, 0), (i * 40 - 30, h)], fill=(140, 185, 230), width=3)
    # field
    d.rectangle([0, h * 0.42, w, h], fill=(40, 140, 70))
    for i in range(1, 6):
        x = i * w / 6
        d.line([x, h * 0.42, x, h], fill=(255, 255, 255), width=4)
    d.ellipse([w * 0.42, h * 0.60, w * 0.58, h * 0.78], fill=(255, 255, 255))
    # goalposts
    d.line([w * 0.06, h * 0.42, w * 0.06, h * 0.10], fill=(255, 220, 0), width=8)
    d.line([w * 0.06, h * 0.10, w * 0.20, h * 0.10], fill=(255, 220, 0), width=8)
    d.line([w * 0.20, h * 0.42, w * 0.20, h * 0.10], fill=(255, 220, 0), width=8)
    # helmet
    d.ellipse([w * 0.66, h * 0.52, w * 0.92, h * 0.80], fill=(20, 20, 20))
    d.rectangle([w * 0.66, h * 0.62, w * 0.94, h * 0.72], fill=(20, 20, 20))
    d.ellipse([w * 0.76, h * 0.60, w * 0.84, h * 0.70], fill=(255, 220, 0))
    d.line([w * 0.88, h * 0.66, w * 0.97, h * 0.66], fill=(180, 180, 180), width=5)
    # football
    d.ellipse([w * 0.30, h * 0.30, w * 0.48, h * 0.40], fill=(140, 80, 40))
    d.line([w * 0.35, h * 0.35, w * 0.43, h * 0.35], fill=(255, 255, 255), width=4)
    d.text((w * 0.50, h * 0.90), "27–5", font=font(SANS_B, int(h * 0.14)),
           fill=(255, 255, 255), anchor="mm")
    return img


def scene_f1(w, h):
    img = Image.new("RGB", (w, h), (18, 22, 48))
    d = ImageDraw.Draw(img)
    # floodlights
    for fx in [0.15, 0.5, 0.85]:
        d.line([w * fx, 0, w * fx, h * 0.22], fill=(120, 120, 130), width=6)
        d.ellipse([w * fx - 18, h * 0.20, w * fx + 18, h * 0.26], fill=(255, 250, 200))
        d.polygon([(w * fx - 14, h * 0.26), (w * fx + 14, h * 0.26),
                   (w * fx + 60, h * 0.70), (w * fx - 60, h * 0.70)],
                  fill=(255, 250, 200))
    # track
    d.rectangle([0, h * 0.68, w, h], fill=(50, 50, 56))
    d.line([0, h * 0.72, w, h * 0.72], fill=(255, 255, 255), width=4)
    for i in range(8):
        x0 = i * w // 8
        d.rectangle([x0, h * 0.80, x0 + w // 16, h * 0.86],
                    fill=(255, 255, 255) if i % 2 == 0 else (20, 20, 20))
    # race car
    cx, cy = w * 0.5, h * 0.52
    d.polygon([(cx - w * 0.30, cy + 8), (cx - w * 0.18, cy - 14), (cx + w * 0.05, cy - 16),
               (cx + w * 0.22, cy - 6), (cx + w * 0.30, cy + 8), (cx + w * 0.18, cy + 14),
               (cx - w * 0.20, cy + 14)], fill=(220, 30, 40))
    d.polygon([(cx - w * 0.05, cy - 16), (cx + w * 0.08, cy - 16), (cx + w * 0.05, cy - 2),
               (cx - w * 0.08, cy - 2)], fill=(40, 40, 50))
    for wx in [cx - w * 0.20, cx + w * 0.16]:
        d.ellipse([wx - 16, cy + 2, wx + 16, cy + 16], fill=(15, 15, 15))
        d.ellipse([wx - 7, cy + 6, wx + 7, cy + 12], fill=(200, 200, 200))
    # speed lines
    for i, yy in enumerate([0.30, 0.38, 0.46]):
        d.line([w * 0.04, h * yy, w * (0.14 + i * 0.03), h * yy], fill=(255, 255, 255), width=5)
    # checkered flag
    for r in range(2):
        for c in range(4):
            col = (255, 255, 255) if (r + c) % 2 == 0 else (0, 0, 0)
            d.rectangle([w * 0.84 + c * 14, h * 0.10 + r * 14,
                         w * 0.84 + (c + 1) * 14, h * 0.10 + (r + 1) * 14], fill=col)
    d.line([w * 0.84, h * 0.10, w * 0.84, h * 0.34], fill=(180, 180, 180), width=4)
    return img


def scene_gaza(w, h):
    img = Image.new("RGB", (w, h), (235, 225, 205))
    d = ImageDraw.Draw(img)
    d.ellipse([w * 0.78, h * 0.08, w * 0.90, h * 0.20], fill=(255, 240, 180))
    # skyline
    for x, bw, bh in [(0, w * 0.18, h * 0.34), (w * 0.20, w * 0.14, h * 0.46),
                      (w * 0.36, w * 0.16, h * 0.38), (w * 0.78, w * 0.22, h * 0.42)]:
        d.rectangle([x, h * 0.62 - bh + h * 0.10, x + bw, h * 0.72], fill=(150, 140, 125))
    # smoke plume
    for cx, cy, r in [(w * 0.55, h * 0.22, 30), (w * 0.60, h * 0.14, 36),
                      (w * 0.66, h * 0.08, 26)]:
        d.ellipse([cx - r, cy - r * 0.7, cx + r, cy + r * 0.7], fill=(110, 105, 100))
    # aid tent with red cross
    d.polygon([(w * 0.30, h * 0.72), (w * 0.50, h * 0.52), (w * 0.70, h * 0.72)],
              fill=(250, 250, 250))
    d.rectangle([w * 0.30, h * 0.72, w * 0.70, h * 0.92], fill=(250, 250, 250))
    d.rectangle([w * 0.47, h * 0.76, w * 0.53, h * 0.88], fill=(200, 30, 40))
    d.rectangle([w * 0.43, h * 0.80, w * 0.57, h * 0.84], fill=(200, 30, 40))
    # olive branch
    d.line([w * 0.06, h * 0.88, w * 0.24, h * 0.78], fill=(60, 120, 60), width=5)
    for lx, ly in [(0.10, 0.86), (0.15, 0.83), (0.20, 0.80)]:
        d.ellipse([w * lx, h * ly - 8, w * lx + 26, h * ly + 8], fill=(60, 140, 70))
    return img


def scene_children(w, h):
    img = Image.new("RGB", (w, h), (200, 228, 245))
    d = ImageDraw.Draw(img)
    d.ellipse([w * 0.82, h * 0.06, w * 0.94, h * 0.18], fill=(255, 235, 150))
    # bus
    d.rectangle([w * 0.06, h * 0.30, w * 0.60, h * 0.62], fill=(250, 200, 40))
    for i in range(4):
        d.rectangle([w * (0.10 + i * 0.12), h * 0.35, w * (0.19 + i * 0.12), h * 0.46],
                    fill=(180, 220, 245))
    d.ellipse([w * 0.14, h * 0.56, w * 0.20, h * 0.64], fill=(30, 30, 30))
    d.ellipse([w * 0.46, h * 0.56, w * 0.52, h * 0.64], fill=(30, 30, 30))
    # fence / border posts
    for i in range(5):
        x = w * (0.68 + i * 0.06)
        d.rectangle([x, h * 0.30, x + 6, h * 0.66], fill=(90, 90, 90))
    d.line([w * 0.68, h * 0.36, w * 0.96, h * 0.36], fill=(90, 90, 90), width=4)
    d.line([w * 0.68, h * 0.50, w * 0.96, h * 0.50], fill=(90, 90, 90), width=4)
    # children holding hands
    cols = [(220, 60, 60), (40, 90, 160), (30, 140, 80)]
    for i in range(3):
        x = w * (0.16 + i * 0.20)
        d.ellipse([x, h * 0.70, x + w * 0.08, h * 0.70 + w * 0.08], fill=(235, 195, 155))
        d.polygon([(x - w * 0.005, h), (x - w * 0.005, h * 0.80),
                   (x + w * 0.085, h * 0.80), (x + w * 0.085, h)], fill=cols[i])
    # heart
    hx, hy, s = w * 0.72, h * 0.80, 16
    d.ellipse([hx - s, hy - s * 0.6, hx, hy + s * 0.4], fill=(220, 40, 60))
    d.ellipse([hx, hy - s * 0.6, hx + s, hy + s * 0.4], fill=(220, 40, 60))
    d.polygon([(hx - s, hy), (hx + s, hy), (hx, hy + s)], fill=(220, 40, 60))
    return img


def scene_mecca(w, h):
    img = Image.new("RGB", (w, h), (250, 240, 215))
    d = ImageDraw.Draw(img)
    # mosque domes + minarets
    d.rectangle([w * 0.30, h * 0.55, w * 0.70, h * 0.90], fill=(230, 215, 170))
    d.ellipse([w * 0.38, h * 0.34, w * 0.62, h * 0.58], fill=(200, 170, 60))
    d.polygon([(w * 0.50, h * 0.24), (w * 0.46, h * 0.34), (w * 0.54, h * 0.34)],
              fill=(200, 170, 60))
    for mx in [0.10, 0.86]:
        d.rectangle([w * mx, h * 0.30, w * mx + w * 0.05, h * 0.90], fill=(220, 205, 160))
        d.polygon([(w * mx - w * 0.01, h * 0.30), (w * mx + w * 0.03, h * 0.18),
                   (w * mx + w * 0.06, h * 0.30)], fill=(200, 170, 60))
    d.rectangle([w * 0.44, h * 0.66, w * 0.56, h * 0.90], fill=(120, 90, 50))
    # three flags
    flags = [((0, 120, 60), None), ((200, 30, 40), "crescent"), ((0, 120, 60), "sword")]
    for i, (col, mark) in enumerate(flags):
        x0 = w * (0.14 + i * 0.30)
        d.line([x0, h * 0.06, x0, h * 0.28], fill=(80, 70, 60), width=5)
        d.rectangle([x0, h * 0.06, x0 + w * 0.22, h * 0.20], fill=col)
        if mark == "crescent":
            d.ellipse([x0 + w * 0.07, h * 0.08, x0 + w * 0.15, h * 0.18], fill=(255, 255, 255))
            d.ellipse([x0 + w * 0.09, h * 0.08, x0 + w * 0.16, h * 0.18], fill=col)
        if mark == "sword":
            d.line([x0 + w * 0.03, h * 0.15, x0 + w * 0.19, h * 0.15],
                   fill=(255, 255, 255), width=4)
    return img


SCENES = [scene_fire, scene_ferry, scene_blackfriday, scene_drones, scene_eu,
          scene_nz, scene_stocks, scene_wallstreet, scene_steelers, scene_f1,
          scene_gaza, scene_children, scene_mecca]

# ---------------------------------------------------------------- world map
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 71), (-95, 80), (-75, 73), (-60, 60), (-55, 47),
     (-70, 42), (-75, 35), (-80, 25), (-90, 21), (-97, 16), (-105, 20), (-115, 30),
     (-125, 40), (-125, 49), (-140, 60), (-165, 60)],
    [(-80, 10), (-60, 5), (-50, 0), (-35, -8), (-40, -20), (-48, -28), (-58, -35),
     (-65, -45), (-70, -55), (-73, -40), (-72, -20), (-80, -5)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (10, 59), (18, 56),
     (21, 55), (24, 58), (30, 60), (30, 70), (20, 70), (12, 65), (5, 60), (-5, 58),
     (-10, 52)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28), (43, 12),
     (51, 11), (48, 0), (40, -10), (35, -18), (28, -33), (20, -35), (15, -27),
     (12, -18), (9, -1), (-8, 4)],
    [(30, 70), (40, 68), (60, 69), (70, 72), (90, 75), (110, 76), (130, 72),
     (160, 70), (178, 66), (170, 60), (162, 56), (158, 52), (142, 50), (140, 40),
     (130, 33), (127, 35), (122, 38), (120, 30), (110, 20), (105, 10), (100, 8),
     (95, 15), (90, 22), (80, 8), (77, 20), (72, 20), (66, 25), (60, 25),
     (57, 27), (52, 28), (48, 30), (44, 29), (40, 36), (36, 36), (30, 36)],
    [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32), (137, -35),
     (140, -38), (147, -39), (150, -37), (153, -27), (146, -19), (142, -11),
     (136, -12), (132, -11), (126, -14), (122, -17), (117, -20)],
]

PINS = [  # (story n, lon, lat) — nudged apart where stories share a city/region
    (1, 37, 54), (2, 114, 22), (3, -77, 39), (4, 32, 48), (5, 4, 51),
    (6, 175, -41), (7, 121, 31), (8, -71, 42), (9, -80, 40), (10, 51, 25),
    (11, 34, 31), (12, 22, 52), (13, 73, 34),
]


def draw_map(d, x0, y0, mw, mh):
    d.rectangle([x0, y0, x0 + mw, y0 + mh], fill=(214, 232, 240))
    for lon in range(-150, 181, 30):
        gx = x0 + (lon + 180) / 360 * mw
        d.line([gx, y0, gx, y0 + mh], fill=(190, 210, 222), width=1)
    for lat in (-60, -30, 0, 30, 60):
        gy = y0 + (90 - lat) / 180 * mh
        d.line([x0, gy, x0 + mw, gy], fill=(190, 210, 222), width=1)
    for poly in CONTINENTS:
        pts = [(x0 + (lon + 180) / 360 * mw, y0 + (90 - lat) / 180 * mh)
               for lon, lat in poly]
        d.polygon(pts, fill=(232, 220, 185), outline=(150, 140, 110))
    for n, lon, lat in PINS:
        px = x0 + (lon + 180) / 360 * mw
        py = y0 + (90 - lat) / 180 * mh
        d.ellipse([px - 17, py - 17, px + 17, py + 17], fill=RED,
                  outline=(255, 255, 255), width=3)
        label = str(n)
        f = font(SANS_B, 24 if len(label) == 1 else 20)
        tw = d.textlength(label, font=f)
        d.text((px - tw / 2, py - 13), label, font=f, fill=(255, 255, 255))


# ---------------------------------------------------------------- layout
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    regions = sorted({s["region"] for s in STORIES},
                     key=lambda r: (-sum(1 for s in STORIES if s["region"] == r), r))
    fields = {s["field"] for s in STORIES}
    sources = set()
    for s in STORIES:
        for part in s["src"].split(" / "):
            sources.add(part.strip())
    n_stories = len(STORIES)
    n_regions = len(regions)
    n_sources = len(sources)
    n_fields = len(fields)

    y = 58
    # ---- masthead
    title = "THE FRIDAY LEDGER"
    f_title = font(SERIF_B, 148)
    tw = d.textlength(title, font=f_title)
    d.text(((W - tw) / 2, y), title, font=f_title, fill=INK)
    y += 168
    f_date = font(SANS_B, 58)
    tw = d.textlength(DATE_STR, font=f_date)
    d.text(((W - tw) / 2, y), DATE_STR, font=f_date, fill=RED)
    y += 72
    deck = ("Drones set a Russian missile-fuel plant ablaze, a ferry crashes off Hong Kong — "
            "and Black Friday crowds hit the shops.")
    f_deck = font(SERIF_I, 46)
    y = draw_lines(d, M + 60, y, deck, f_deck, INK, CW - 120, 52, max_lines=2)
    y += 14
    d.rectangle([M, y, W - M, y + 6], fill=RULE)
    y += 14
    d.rectangle([M, y, W - M, y + 2], fill=RULE)
    y += 18

    # ---- stat strip
    stat = (f"{n_stories} STORIES  ·  {n_regions} REGIONS  ·  {n_sources} SOURCES  ·  "
            f"{n_fields} FIELDS")
    f_stat = font(SANS_B, 50)
    tw = d.textlength(stat, font=f_stat)
    d.text(((W - tw) / 2, y), stat, font=f_stat, fill=INK)
    y += 70

    # ---- region bar
    counts = {r: sum(1 for s in STORIES if s["region"] == r) for r in regions}
    f_chip = font(SANS_B, 28)
    chips = []
    total_w = 0
    for r in regions:
        label = f"{r} {counts[r]}"
        wch = d.textlength(label, font=f_chip) + 36
        chips.append((label, wch, REGION_COLORS[r]))
        total_w += wch
    total_w += 18 * (len(chips) - 1)
    x = (W - total_w) / 2
    for label, wch, col in chips:
        d.rounded_rectangle([x, y, x + wch, y + 52], radius=26, fill=col)
        tw = d.textlength(label, font=f_chip)
        d.text((x + (wch - tw) / 2, y + 10), label, font=f_chip, fill=(255, 255, 255))
        x += wch + 18
    y += 70

    # ---- featured (stories 1-3)
    feat_w, feat_h, feat_gap = 760, 750, 30
    feat_y = y
    for i, s in enumerate(STORIES[:3]):
        fx = M + i * (feat_w + feat_gap)
        d.rectangle([fx, feat_y, fx + feat_w, feat_y + feat_h], fill=CARD,
                    outline=CARD_LINE, width=2)
        scene = SCENES[s["n"] - 1](feat_w, 300)
        img.paste(scene, (fx, feat_y))
        d.rectangle([fx, feat_y + 300, fx + feat_w, feat_y + 306], fill=RED)
        ix = fx + 24
        iy = feat_y + 322
        f_kick = font(SANS_B, 30)
        d.text((ix, iy), f"{s['n']} · {s['city']}", font=f_kick, fill=RED)
        iy += 42
        iy = draw_lines(d, ix, iy, s["head"], font(SERIF_B, 50), INK, feat_w - 48, 58,
                        max_lines=2)
        iy += 6
        iy = draw_lines(d, ix, iy, s["deck"], font(SANS, 31), INK, feat_w - 48, 39,
                        max_lines=3)
        iy += 8
        iy = draw_lines(d, ix, iy, "WHY IT MATTERS: " + s["why"], font(SERIF_I, 30),
                        MUTED, feat_w - 48, 37, max_lines=2)
        f_src = font(SANS_B, 29)
        d.text((ix, feat_y + feat_h - 44),
               f"{s['src']}  ·  {s['status']}", font=f_src,
               fill=status_color(s["status"]))
    y = feat_y + feat_h + 16

    # ---- small illustrated cards (stories 4-13)
    card_w, card_h, card_gap = 448, 415, 25
    for row in range(2):
        for col in range(5):
            s = STORIES[3 + row * 5 + col]
            cx = M + col * (card_w + card_gap)
            cy = y + row * (card_h + 16)
            d.rectangle([cx, cy, cx + card_w, cy + card_h], fill=CARD,
                        outline=CARD_LINE, width=2)
            scene = SCENES[s["n"] - 1](card_w, 170)
            img.paste(scene, (cx, cy))
            ix = cx + 16
            iy = cy + 182
            d.text((ix, iy), f"{s['n']} · {s['city']}", font=font(SANS_B, 26), fill=RED)
            iy += 32
            iy = draw_lines(d, ix, iy, s["head"], font(SERIF_B, 40), INK, card_w - 32,
                            44, max_lines=2)
            iy += 4
            iy = draw_lines(d, ix, iy, s["deck"], font(SANS, 29), INK, card_w - 32,
                            34, max_lines=2)
            d.text((ix, cy + card_h - 34),
                   f"{s['src']}  ·  {s['status']}", font=font(SANS_B, 25),
                   fill=status_color(s["status"]))
    y += 2 * card_h + 16 + 12

    # ---- UTC timeline
    f_tl_t = font(SANS_B, 40)
    tl_title = "THE DAY IN UTC"
    d.text((M, y), tl_title, font=f_tl_t, fill=INK)
    d.rectangle([M + d.textlength(tl_title, font=f_tl_t) + 24, y + 22, W - M, y + 24],
                fill=RULE)
    y += 58
    tl_cols = 4
    tl_w = CW / tl_cols
    for i, (t, txt) in enumerate(TIMELINE):
        tx = M + (i % tl_cols) * tl_w
        ty = y + (i // tl_cols) * 58
        d.text((tx, ty), t, font=font(SANS_B, 32), fill=RED)
        draw_lines(d, tx + 108, ty + 2, txt, font(SANS, 30), INK, tl_w - 120, 36,
                   max_lines=1)
    y += 2 * 58 + 10

    # ---- world map
    f_map_t = font(SANS_B, 40)
    map_title = "WHERE IT HAPPENED — PINS 1–13"
    d.text((M, y), map_title, font=f_map_t, fill=INK)
    d.rectangle([M + d.textlength(map_title, font=f_map_t) + 24, y + 22, W - M, y + 24],
                fill=RULE)
    y += 58
    map_h = 320
    d.rectangle([M - 2, y - 2, W - M + 2, y + map_h + 2], outline=CARD_LINE, width=2)
    draw_map(d, M, y, CW, map_h)
    y += map_h + 20

    # ---- numbered list (14-40)
    f_list_t = font(SANS_B, 40)
    list_title = "THE REST OF THE DAY — 14 TO 40"
    d.text((M, y), list_title, font=f_list_t, fill=INK)
    d.rectangle([M + d.textlength(list_title, font=f_list_t) + 24, y + 22, W - M, y + 24],
                fill=RULE)
    y += 56
    list_y = y
    col_w = 760
    for ci in range(3):
        col_items = STORIES[13 + ci * 9: 13 + (ci + 1) * 9]
        lx = M + ci * (col_w + 30)
        ly = list_y
        for s in col_items:
            f_num = font(SANS_B, 32)
            num_txt = f"{s['n']}"
            d.text((lx, ly), num_txt, font=f_num, fill=RED)
            nx = lx + (52 if s["n"] < 20 else 62)
            head_txt = f"{s['city']} — {s['head']}"
            ly2 = draw_lines(d, nx, ly + 1, head_txt, font(SANS_B, 29), INK,
                             col_w - (nx - lx) - 6, 35, max_lines=2)
            src_txt = f"{s['src']} · {s['status']}"
            d.text((nx, ly2 + 1), src_txt, font=font(SANS, 26),
                   fill=status_color(s["status"]))
            ly += 100
    y = list_y + 9 * 100 + 14

    # ---- DATE CHECK
    dc_h = 300
    d.rectangle([M, y, W - M, y + dc_h], fill=(255, 240, 240),
                outline=RED, width=4)
    iy = y + 16
    f_dc_t = font(SANS_B, 40)
    d.text((M + 24, iy), "DATE CHECK — LEFT OUT ON PURPOSE: NOT FRIDAY 27 NOVEMBER",
           font=f_dc_t, fill=RED)
    iy += 56
    f_dc = font(SANS, 30)
    half = (len(DATE_CHECK) + 1) // 2
    for ci in range(2):
        items = DATE_CHECK[ci * half:(ci + 1) * half]
        dx = M + 24 + ci * (CW // 2)
        dy = iy
        for name, when in items:
            d.text((dx, dy), f"• {name} — {when}", font=f_dc, fill=INK)
            dy += 36
    iy += half * 36 + 10
    d.text((M + 24, iy), "NOT YET: " + NOT_YET[0], font=font(SANS_B, 30), fill=RED)
    y += dc_h + 20

    # ---- footer
    f_foot = font(SERIF_I, 38)
    aff = ("Every story here happened or was first reported on "
           "Friday 27 November 2026.")
    tw = d.textlength(aff, font=f_foot)
    d.text(((W - tw) / 2, y), aff, font=f_foot, fill=INK)
    y += 44
    legend = ("OFFICIAL = authority figures/actions  ·  CONFIRMED = 2+ outlets  ·  "
              "REPORTED = 1 outlet  ·  CLAIM = one party's unverified claim")
    f_leg = font(SANS, 29)
    tw = d.textlength(legend, font=f_leg)
    d.text(((W - tw) / 2, y), legend, font=f_leg, fill=MUTED)
    y += 36
    note = "Scenes are drawn illustrations, not photographs.  ·  THE FRIDAY LEDGER"
    f_note = font(SANS_B, 29)
    tw = d.textlength(note, font=f_note)
    d.text(((W - tw) / 2, y), note, font=f_note, fill=MUTED)
    y += 36
    assert y <= H - 20, f"layout overflow: y={y} H={H}"

    img.save(OUT, "PNG", optimize=True)
    data = open(OUT, "rb").read()
    sha = hashlib.sha256(data).hexdigest()
    print(f"saved {OUT} {len(data)} bytes sha256={sha}")
    print(f"stories={n_stories} regions={n_regions} fields={n_fields} "
          f"sources={n_sources} final_y={y}")
    return sha


if __name__ == "__main__":
    build()
