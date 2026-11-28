#!/usr/bin/env python3
"""Build the Friday 27 November 2026 world-news broadsheet, 1024x1024.

Draws one square newspaper page with PIL: masthead, stat strip, region bar,
13 illustrated stories (3 featured + 10 small cards), a UTC timeline, a pin
map, a numbered list for the rest, a named DATE CHECK box and a footer.
Every story on the page happened or was first reported on Friday 27 Nov 2026.
"""
import hashlib
import os
from PIL import Image, ImageDraw, ImageFont

W = 1024
H = 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (250, 244, 230)
INK = (22, 20, 18)
RED = (178, 34, 28)
BLUE = (28, 62, 110)
GOLD = (176, 132, 30)
GREY = (96, 90, 82)
LIGHT = (238, 231, 216)
DARKRED = (122, 20, 16)

SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF_REG = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SERIF_IT = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SANS_IT = "/usr/share/fonts/truetype/noto/NotoSans-Italic.ttf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text(draw, xy, s, fnt, fill=INK):
    draw.text(xy, s, font=fnt, fill=fill)


def para(draw, x, y, s, fnt, width, fill=INK, leading=None):
    if leading is None:
        leading = fnt.size + 3
    for line in wrap(draw, s, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def draw_scene(img, d, box, fn):
    """Render a scene into a fixed 400x110 canvas, then scale it to the box."""
    tmp = Image.new("RGB", (400, 110), PAPER)
    td = ImageDraw.Draw(tmp)
    fn(td, (0, 0, 400, 110))
    im = tmp.resize((box[2] - box[0], box[3] - box[1]))
    img.paste(im, (box[0], box[1]))
    d.rectangle(box, outline=INK, width=1)


def scene_box(draw, box, sky, ground=None):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=sky, outline=INK, width=1)
    if ground is not None:
        draw.rectangle([x0, y1 - (y1 - y0) // 4, x1, y1], fill=ground)


def sun(draw, box, cx, cy, r, colour=(240, 190, 60)):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=colour, outline=(200, 140, 20))


def flames(draw, x, y, w, h):
    for i, (fx, fw, fh, col) in enumerate([
            (0.05, 0.30, 0.95, (230, 90, 20)), (0.30, 0.34, 1.0, (250, 160, 30)),
            (0.60, 0.28, 0.85, (230, 90, 20)), (0.15, 0.22, 0.7, (255, 210, 60))]):
        bx = x + int(w * fx)
        bw = int(w * fw)
        bh = int(h * fh)
        draw.polygon([(bx, y + h), (bx + bw // 2, y + h - bh),
                      (bx + bw, y + h)], fill=col)


def smoke(draw, x, y, r, col=(70, 70, 78)):
    for i, (dx, dy, rr) in enumerate([(0, 0, r), (r, -r // 2, int(r * 0.8)),
                                      (2 * r, -r, int(r * 0.7)), (3 * r, -int(r * 1.4), int(r * 0.6))]):
        draw.ellipse([x + dx - rr, y + dy - rr, x + dx + rr, y + dy + rr], fill=col)


# ---------------------------------------------------------------- scenes
def sc_tula(draw, box):
    x0, y0, x1, y1 = box
    scene_box(draw, box, (18, 20, 38), (40, 36, 34))
    sun(draw, box, x1 - 30, y0 + 22, 12, (240, 200, 90))
    # apartment blocks
    for bx, bw, bh in [(x0 + 8, 34, 52), (x0 + 48, 44, 66), (x0 + 98, 36, 58)]:
        draw.rectangle([bx, y1 - 26 - bh, bx + bw, y1 - 26], fill=(52, 52, 66))
        for wy in range(y1 - 26 - bh + 6, y1 - 30, 12):
            for wx in range(bx + 5, bx + bw - 5, 11):
                draw.rectangle([wx, wy, wx + 5, wy + 6], fill=(250, 200, 80))
    # plant towers + fire
    draw.rectangle([x1 - 78, y1 - 90, x1 - 58, y1 - 26], fill=(90, 88, 80))
    draw.rectangle([x1 - 52, y1 - 78, x1 - 34, y1 - 26], fill=(110, 106, 96))
    flames(draw, x1 - 84, y1 - 118, 58, 34)
    smoke(draw, x1 - 70, y0 + 26, 9)
    draw.rectangle([x0, y1 - 26, x1, y1 - 22], fill=(30, 28, 26))


def sc_ferry(draw, box):
    x0, y0, x1, y1 = box
    scene_box(draw, box, (150, 196, 222), (28, 88, 128))
    # sea
    draw.rectangle([x0, y1 - 34, x1, y1], fill=(28, 88, 128))
    for wx in range(x0 + 6, x1 - 6, 26):
        draw.arc([wx, y1 - 30, wx + 18, y1 - 18], 0, 180, fill=(210, 230, 245), width=2)
    # floating dock
    draw.rectangle([x1 - 92, y1 - 62, x1 - 6, y1 - 34], fill=(120, 90, 50))
    draw.rectangle([x1 - 92, y1 - 62, x1 - 6, y1 - 54], fill=(150, 116, 66))
    # ferry with dented bow
    draw.rectangle([x0 + 10, y1 - 66, x1 - 96, y1 - 40], fill=(235, 235, 228))
    draw.rectangle([x0 + 10, y1 - 66, x0 + 70, y1 - 52], fill=(178, 34, 28))
    draw.polygon([(x1 - 96, y1 - 66), (x1 - 78, y1 - 58), (x1 - 96, y1 - 40)],
                 fill=(200, 200, 192))
    for wx in range(x0 + 18, x1 - 108, 16):
        draw.rectangle([wx, y1 - 48, wx + 9, y1 - 42], fill=(40, 90, 130))
    # lifeboat + stretcher crew
    draw.ellipse([x0 + 96, y1 - 30, x0 + 150, y1 - 16], fill=(240, 120, 30))
    draw.rectangle([x0 + 60, y1 - 26, x0 + 88, y1 - 20], fill=(255, 255, 255))


def sc_blackfriday(draw, box):
    x0, y0, x1, y1 = box
    scene_box(draw, box, (250, 244, 230), (120, 60, 90))
    # store front
    draw.rectangle([x0 + 8, y0 + 8, x1 - 8, y1 - 40], fill=(28, 62, 110))
    draw.rectangle([x0 + 8, y0 + 8, x1 - 8, y0 + 30], fill=(178, 34, 28))
    text(draw, (x0 + 14, y0 + 11), "SALE  -50%", font(SANS_B, 15), (255, 255, 255))
    for wx in range(x0 + 18, x1 - 18, 34):
        draw.rectangle([wx, y0 + 38, wx + 24, y1 - 40], fill=(190, 220, 240))
    # crowd of shoppers
    for i, cx in enumerate(range(x0 + 16, x1 - 10, 30)):
        col = [(230, 90, 20), (40, 120, 90), (220, 180, 40), (150, 60, 120)][i % 4]
        draw.ellipse([cx, y1 - 38, cx + 12, y1 - 26], fill=(240, 200, 160))
        draw.rectangle([cx - 2, y1 - 26, cx + 14, y1 - 6], fill=col)
    # shopping carts
    for cx in (x0 + 40, x0 + 150, x0 + 250):
        draw.rectangle([cx, y1 - 22, cx + 34, y1 - 8], outline=(60, 60, 60), width=2)
        draw.ellipse([cx + 4, y1 - 8, cx + 10, y1 - 2], fill=(60, 60, 60))
        draw.ellipse([cx + 24, y1 - 8, cx + 30, y1 - 2], fill=(60, 60, 60))


def sc_parliament(draw, box):
    x0, y0, x1, y1 = box
    scene_box(draw, box, (200, 220, 235), (90, 110, 130))
    # beehive-ish parliament building
    draw.rectangle([x0 + 30, y1 - 70, x1 - 30, y1 - 24], fill=(210, 205, 190))
    draw.polygon([(x0 + 30, y1 - 70), ((x0 + x1) // 2, y1 - 96), (x1 - 30, y1 - 70)],
                 fill=(178, 34, 28))
    for wx in range(x0 + 40, x1 - 40, 22):
        draw.rectangle([wx, y1 - 60, wx + 12, y1 - 40], fill=(60, 80, 110))
    # ballot box + tick
    draw.rectangle([x0 + 12, y1 - 46, x0 + 44, y1 - 24], fill=(255, 255, 255), outline=INK)
    draw.line([x0 + 16, y1 - 34, x0 + 24, y1 - 28, x0 + 40, y1 - 42], fill=RED, width=3)
    # seat bars 65 vs 65
    draw.rectangle([x1 - 62, y1 - 52, x1 - 14, y1 - 44], fill=(28, 62, 110))
    draw.rectangle([x1 - 62, y1 - 40, x1 - 32, y1 - 32], fill=(178, 34, 28))
    text(draw, (x1 - 62, y1 - 66), "65-65", font(SANS_B, 11), INK)


def sc_stocks(draw, box):
    x0, y0, x1, y1 = box
    scene_box(draw, box, (16, 40, 70), (20, 30, 50))
    draw.rectangle([x0 + 8, y0 + 8, x1 - 8, y1 - 8], fill=(20, 48, 80))
    pts = [(x0 + 14, y1 - 30), (x0 + 44, y1 - 52), (x0 + 74, y1 - 44),
           (x0 + 104, y1 - 66), (x0 + 134, y1 - 58), (x0 + 164, y1 - 86)]
    draw.line(pts, fill=(80, 220, 120), width=4, joint="curve")
    for px, py in pts:
        draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(255, 220, 80))
    text(draw, (x0 + 12, y0 + 10), "+3.7%", font(SANS_B, 16), (80, 220, 120))
    for i, h in enumerate([18, 30, 24, 40, 34]):
        draw.rectangle([x1 - 60 + i * 11, y1 - 14 - h, x1 - 52 + i * 11, y1 - 14],
                       fill=(200, 60, 50) if i % 2 else (80, 200, 120))


def sc_wallst(draw, box):
    x0, y0, x1, y1 = box
    scene_box(draw, box, (210, 220, 235), (70, 80, 100))
    # columns of exchange
    for cx in range(x0 + 14, x1 - 14, 34):
        draw.rectangle([cx, y0 + 26, cx + 18, y1 - 24], fill=(235, 232, 222))
        draw.rectangle([cx - 3, y0 + 20, cx + 21, y0 + 28], fill=(200, 195, 180))
    draw.polygon([(x0 + 10, y0 + 20), ((x0 + x1) // 2, y0 + 2), (x1 - 10, y0 + 20)],
                 fill=(178, 34, 28))
    draw.rectangle([x0 + 10, y1 - 24, x1 - 10, y1 - 14], fill=(60, 70, 88))
    text(draw, (x0 + 12, y1 - 12), "DOW +592", font(SANS_B, 12), (255, 255, 255))


def sc_steelers(draw, box):
    x0, y0, x1, y1 = box
    scene_box(draw, box, (30, 90, 50), (40, 110, 50))
    # yard lines
    for lx in range(x0 + 10, x1 - 10, 28):
        draw.line([lx, y1 - 26, lx, y1 - 8], fill=(255, 255, 255), width=2)
    # players: black/gold vs orange
    for i, cx in enumerate(range(x0 + 18, x1 - 20, 34)):
        col = (20, 20, 20) if i % 2 == 0 else (240, 120, 20)
        draw.ellipse([cx, y0 + 34, cx + 14, y0 + 48], fill=col)
        draw.rectangle([cx - 1, y0 + 48, cx + 15, y0 + 66], fill=col)
    # football
    draw.ellipse([x0 + 70, y0 + 12, x0 + 96, y0 + 26], fill=(150, 90, 40))
    text(draw, (x0 + 10, y0 + 6), "27-5", font(SANS_B, 16), (255, 255, 255))


def sc_f1(draw, box):
    x0, y0, x1, y1 = box
    scene_box(draw, box, (16, 18, 40), (60, 60, 70))
    # floodlights
    for lx in (x0 + 20, x0 + 90, x0 + 160):
        draw.line([lx, y0 + 8, lx, y0 + 30], fill=(200, 200, 200), width=3)
        draw.ellipse([lx - 8, y0 + 2, lx + 8, y0 + 14], fill=(255, 240, 160))
    # track + car
    draw.rectangle([x0, y1 - 34, x1, y1 - 14], fill=(50, 50, 56))
    draw.line([x0, y1 - 34, x1, y1 - 34], fill=(255, 255, 255), width=2)
    draw.rectangle([x0 + 60, y1 - 52, x0 + 140, y1 - 36], fill=(0, 180, 180))
    draw.ellipse([x0 + 70, y1 - 36, x0 + 86, y1 - 20], fill=(20, 20, 20))
    draw.ellipse([x0 + 116, y1 - 36, x0 + 132, y1 - 20], fill=(20, 20, 20))
    draw.rectangle([x0 + 96, y1 - 58, x0 + 112, y1 - 50], fill=(0, 180, 180))
    text(draw, (x0 + 10, y0 + 34), "FP1  FP2", font(SANS_B, 12), (255, 255, 255))


def sc_davis(draw, box):
    x0, y0, x1, y1 = box
    scene_box(draw, box, (60, 120, 190), (40, 90, 140))
    # court
    draw.rectangle([x0 + 10, y0 + 20, x1 - 10, y1 - 10], fill=(70, 140, 90))
    draw.rectangle([x0 + 30, y0 + 30, x1 - 30, y1 - 20], outline=(255, 255, 255), width=2)
    draw.line([x0 + 30, (y0 + y1) // 2, x1 - 30, (y0 + y1) // 2], fill=(255, 255, 255), width=2)
    # net
    draw.line([x0 + 10, (y0 + y1) // 2, x1 - 10, (y0 + y1) // 2], fill=(40, 40, 40), width=4)
    # players + ball
    for cx, col in [(x0 + 46, (200, 40, 40)), (x1 - 60, (30, 60, 160))]:
        draw.ellipse([cx, y0 + 44, cx + 12, y0 + 56], fill=(240, 200, 160))
        draw.rectangle([cx - 1, y0 + 56, cx + 13, y0 + 74], fill=col)
    draw.ellipse([(x0 + x1) // 2 - 5, y0 + 24, (x0 + x1) // 2 + 5, y0 + 34],
                 fill=(220, 230, 60))
    text(draw, (x0 + 10, y0 + 4), "ITALY 2-1", font(SANS_B, 12), (255, 255, 255))


def sc_cricket(draw, box):
    x0, y0, x1, y1 = box
    scene_box(draw, box, (150, 200, 235), (90, 150, 80))
    # pitch
    draw.rectangle([x0 + 40, y0 + 10, x1 - 40, y1 - 10], fill=(220, 200, 150))
    draw.rectangle([x0 + 40, y0 + 10, x1 - 40, y1 - 10], outline=(255, 255, 255), width=2)
    # stumps both ends
    for sx in (x0 + 52, x1 - 62):
        for dx in range(3):
            draw.line([sx + dx * 6, y0 + 16, sx + dx * 6, y0 + 30], fill=(240, 200, 60), width=3)
    # batsman + bowler
    draw.ellipse([x0 + 60, y0 + 44, x0 + 72, y0 + 56], fill=(240, 200, 160))
    draw.rectangle([x0 + 59, y0 + 56, x0 + 73, y0 + 76], fill=(20, 20, 20))
    draw.ellipse([x1 - 74, y0 + 44, x1 - 62, y0 + 56], fill=(240, 200, 160))
    draw.rectangle([x1 - 75, y0 + 56, x1 - 61, y0 + 76], fill=(255, 255, 255))
    text(draw, (x0 + 10, y0 + 4), "246/5", font(SANS_B, 13), INK)


def sc_t20(draw, box):
    x0, y0, x1, y1 = box
    scene_box(draw, box, (30, 60, 110), (60, 110, 70))
    draw.rectangle([x0 + 30, y0 + 12, x1 - 30, y1 - 12], fill=(210, 190, 140))
    # rain streaks
    for rx in range(x0 + 8, x1 - 8, 18):
        draw.line([rx, y0 + 4, rx - 6, y0 + 22], fill=(180, 200, 230), width=2)
    # ball flying + bat
    draw.ellipse([x0 + 120, y0 + 30, x0 + 134, y0 + 44], fill=(255, 255, 255))
    draw.rectangle([x0 + 60, y0 + 52, x0 + 100, y0 + 58], fill=(200, 160, 90))
    text(draw, (x0 + 10, y0 + 62), "ENG 93/3  DLS", font(SANS_B, 11), (255, 255, 255))


def sc_football(draw, box):
    x0, y0, x1, y1 = box
    scene_box(draw, box, (20, 70, 40), (50, 130, 60))
    # goal
    draw.rectangle([x0 + 50, y0 + 14, x1 - 50, y0 + 56], outline=(255, 255, 255), width=3)
    for gx in range(x0 + 54, x1 - 54, 12):
        draw.line([gx, y0 + 16, gx, y0 + 54], fill=(255, 255, 255), width=1)
    # ball in net + scorer
    draw.ellipse([x1 - 66, y0 + 26, x1 - 52, y0 + 40], fill=(255, 255, 255))
    draw.ellipse([x0 + 30, y0 + 44, x0 + 42, y0 + 56], fill=(240, 200, 160))
    draw.rectangle([x0 + 29, y0 + 56, x0 + 43, y0 + 76], fill=(220, 200, 40))
    text(draw, (x0 + 10, y0 + 2), "KAIO JORGE 3'", font(SANS_B, 11), (255, 255, 255))


def sc_children(draw, box):
    x0, y0, x1, y1 = box
    scene_box(draw, box, (235, 225, 200), (140, 170, 120))
    # border post + flag
    draw.rectangle([x0 + 80, y0 + 14, x0 + 88, y1 - 20], fill=(120, 100, 70))
    draw.rectangle([x0 + 88, y0 + 14, x0 + 128, y0 + 34], fill=(40, 100, 200))
    draw.rectangle([x0 + 88, y0 + 24, x0 + 128, y0 + 34], fill=(250, 210, 40))
    # reunited family figures
    for i, cx in enumerate([x0 + 24, x0 + 52, x0 + 150, x0 + 172]):
        col = [(200, 60, 50), (40, 90, 160), (60, 140, 80), (220, 150, 40)][i]
        draw.ellipse([cx, y0 + 44, cx + 13, y0 + 57], fill=(240, 200, 160))
        draw.rectangle([cx - 2, y0 + 57, cx + 15, y0 + 80], fill=col)
    text(draw, (x0 + 8, y0 + 2), "9 CHILDREN HOME", font(SANS_B, 11), INK)

# ---------------------------------------------------------------- data
# (n, headline, deck, source, status, region, field, scene, lon, lat)
ILLUSTRATED = [
    (1, "Tula missile-fuel plant in flames after Ukrainian drone strike",
     "Fire at the Efremov synthetic-rubber plant and power station; 20+ blasts heard, heating cut. Governor admits a drone attack.",
     "Kyiv Independent", "CONFIRMED", "Ukraine / Russia", "war", sc_tula, 37.6, 54.2),
    (2, "Hong Kong ferry slams into floating dock — 24 hurt",
     "Xin Xun Long Er Hao, Sheung Wan to Shekou, struck a dry dock off Tsing Yi at 09:21. Four seriously hurt; bow dented over 10 m.",
     "SCMP", "OFFICIAL", "East Asia", "disaster", sc_ferry, 114.1, 22.3),
    (3, "Black Friday crowds return as shoppers mix basics with AI picks",
     "Adobe sees $12.9bn online today; NRF counts ~126m shoppers. 49% of holiday buyers plan to use AI tools.",
     "AP", "CONFIRMED", "North America", "retail", sc_blackfriday, -74.0, 40.7),
    (4, "New Zealand hung parliament — Luxon one seat short",
     "Final count: coalition 65 of 130. Opportunity Party, 7 seats, holds the balance; its leader will talk to National first.",
     "Reuters", "OFFICIAL", "Oceania", "politics", sc_parliament, 174.8, -41.3),
    (5, "China stocks surge most in two years as 'national team' steps in",
     "Shanghai +3.7% to 3,606; Shenzhen +7.2%; STAR 50 +15.1% after Li Qiang's State Council meeting on market support.",
     "Reuters", "OFFICIAL", "East Asia", "markets", sc_stocks, 121.5, 31.2),
    (6, "Wall Street roars back — Dow +592 on Black Friday",
     "Dow 50,774.94 +1.2%; Nasdaq +2.3% in the half session. Best week since 2022 as AI chips rebound.",
     "Barron's", "CONFIRMED", "North America", "markets", sc_wallst, -74.0, 40.7),
    (7, "Steelers crush Broncos 27-5 in first game since Rodgers exit",
     "T.J. Watt's fumble return and a Jalen Ramsey pick-six power Pittsburgh on a rainy Black Friday night.",
     "Reuters", "CONFIRMED", "North America", "sport", sc_steelers, -80.0, 40.4),
    (8, "Antonelli tops both Qatar GP practices for Mercedes",
     "New world champion, 20, fastest in FP1 (1:23.217) and FP2 (1:23.077) at Lusail, ahead of Russell both times.",
     "Formula1.com", "CONFIRMED", "Middle East", "motorsport", sc_f1, 51.5, 25.3),
    (9, "Italy beat Czechia 2-1 to reach a fourth straight Davis Cup final",
     "Musetti wins twice, including the deciding doubles 3-6, 6-1, 7-6(4). Italy's 16th straight tie win.",
     "Reuters", "CONFIRMED", "Europe", "tennis", sc_davis, 11.3, 44.5),
    (10, "New Zealand 246/5 at stumps on Day 1 of 2nd Test vs India",
     "Latham 59, Blundell 53* rescue NZ from 110/4 at Hagley Oval. Bumrah wicketless in 19 overs.",
     "ESPNcricinfo", "CONFIRMED", "Oceania", "cricket", sc_cricket, 172.6, -43.5),
    (11, "England beat Australia by 7 wickets (DLS) in 3rd T20I",
     "Australia all out for 108, their lowest home T20I total. Overton 5-12; England chase 93 and lead the series 2-1.",
     "ESPNcricinfo", "CONFIRMED", "Oceania", "cricket", sc_t20, 153.0, -27.5),
    (12, "Cruzeiro beat Fluminense 1-0 at the Maracana",
     "Kaio Jorge scores in the 3rd minute. Third place and a direct Libertadores group spot are sealed.",
     "ESPN Brasil", "CONFIRMED", "Latin America", "football", sc_football, -43.2, -22.9),
    (13, "Nine Ukrainian children return home on Friday",
     "Brought back via Belarus under Bring Kids Back UA, with mediation by US First Lady Melania Trump. 40 now returned with her help.",
     "Kyiv Independent", "CONFIRMED", "Ukraine / Russia", "humanitarian", sc_children, 31.0, 52.0),
]

# (n, headline, source, status, region, field)
LISTED = [
    (14, "Russia fires 155 drones at Ukraine overnight", "Ukrainian Air Force", "CONFIRMED", "Ukraine / Russia", "war"),
    (15, "EU budget summit collapses; Friday talks cancelled", "AP", "CONFIRMED", "Europe", "politics"),
    (16, "US goods deficit widens to $149.5bn in October", "US Census Bureau", "OFFICIAL", "North America", "trade"),
    (17, "Dollar set for third monthly gain; Dec hike likely", "Reuters", "CONFIRMED", "Global", "markets"),
    (18, "Australia sanctions two men over IRGC-linked arson", "Reuters", "OFFICIAL", "Oceania", "security"),
    (19, "S. Korea repatriates six rescued North Koreans", "Reuters", "OFFICIAL", "East Asia", "politics"),
    (20, "S. Korea exam cheating jumps ~70% in a year", "Yonhap", "OFFICIAL", "East Asia", "education"),
    (21, "China industrial profits up 20.1% in October", "NBS China", "OFFICIAL", "East Asia", "economy"),
    (22, "Japan rejects censure of education minister 124-120", "Kyodo", "OFFICIAL", "East Asia", "politics"),
    (23, "Japan eyes ¥56.3tn five-year defence plan", "Reuters", "REPORTED", "East Asia", "defence"),
    (24, "Outage hits domestic terminal at O.R. Tambo", "ACSA", "OFFICIAL", "Africa", "infrastructure"),
    (25, "M5.1 quake off Solomon Islands; no tsunami threat", "USGS", "OFFICIAL", "Oceania", "disaster"),
    (26, "France inflation cools to 2.9% in November", "INSEE", "OFFICIAL", "Europe", "economy"),
    (27, "German jobless rises more than expected; rate 6.4%", "Federal Employment Agency", "OFFICIAL", "Europe", "economy"),
    (28, "Ex-governor Obado jailed 25 years for murder", "Capital FM", "OFFICIAL", "Africa", "law"),
    (29, "MK's Phakathi elected eThekwini mayor, 139-75", "African News Agency", "OFFICIAL", "Africa", "politics"),
    (30, "Eurozone sentiment falls to 95.8, lowest since June", "European Commission", "OFFICIAL", "Europe", "economy"),
    (31, "Forest beat Chelsea 3-2; Gibbs-White double", "Reuters", "CONFIRMED", "Europe", "football"),
    (32, "Israeli strikes kill five in Gaza on Friday", "AP", "REPORTED", "Middle East", "war"),
    (33, "Pakistan Shaheens reach Rising Stars Asia Cup final", "ESPNcricinfo", "CONFIRMED", "Middle East", "cricket"),
    (34, "Werder rescue 3-3 draw; Brest go third; Racing win", "AP", "CONFIRMED", "Europe", "football"),
    (35, "Zelenskyy: Trump calling Putin 'my friend' 'strange'", "AP", "CONFIRMED", "Ukraine / Russia", "diplomacy"),
    (36, "Mecca pact trio vow joint defence of Saudi Arabia", "AP", "CONFIRMED", "Middle East", "diplomacy"),
    (37, "Lebanon PM: plan for UN peacekeepers to stay on", "AP", "REPORTED", "Middle East", "diplomacy"),
    (38, "WBBL: Scorchers beat Hurricanes by 17 runs", "AAP", "CONFIRMED", "Oceania", "cricket"),
    (39, "U-17 World Cup: Japan hit Honduras 7-0", "FIFA.com", "CONFIRMED", "Middle East", "football"),
    (40, "Wall Street reopens for shortened Black Friday session", "Reuters", "CONFIRMED", "North America", "markets"),
]

TIMELINE = [
    ("00:07", "M5.1 quake off Solomon Islands"),
    ("01:00", "NZ final count: hung parliament"),
    ("01:21", "Hong Kong ferry crash"),
    ("01:30", "EU budget summit ends, no deal"),
    ("04:44", "S. Korea repatriates 6 N. Koreans"),
    ("07:00", "China stocks close: Shanghai +3.7%"),
    ("10:00", "Eurozone sentiment 95.8 released"),
    ("13:30", "US goods deficit $149.5bn out"),
    ("18:00", "Wall Street closes: Dow +592"),
    ("20:00", "Steelers-Broncos kick off"),
]

DATE_CHECK = [
    "Kuwait drone strike kills 2 Italians — Thu 26 Nov",
    "Taylor Swift 'Encore' reissue — released 25 Sep 2026",
    "Bills beat Chiefs 13-10, walk-off FG — Thu 26 Nov",
    "Bears 39-35 Lions; Eagles 39-38 Cowboys — Thu 26 Nov",
    "Chess Game 3, Gukesh-Sindarov draw — Thu 26 Nov",
    "Bank of Korea rate decision — Thu 26 Nov",
    "West Java gold mine rescue — Thu 26 Nov",
    "Trump tariff plans on 14 partners — Wed 25 Nov",
    "Wall Street close: Dow 50,182.95 — Wed 25 Nov",
    "Cairo fuel tanker crash, 31 killed — Wed 25 Nov",
]
NOT_YET = ("NOT YET: Lakers-Spurs NBA Cup final (Sat 29 Nov, 02:30 UTC) · "
           "Duterte ICC trial opens Mon 30 Nov · Davis Cup final Sun 30 Nov")

WHY = {
    1: "WHY IT MATTERS: Kyiv hits the fuel behind Russia's Iskander missiles.",
    2: "WHY IT MATTERS: A routine cross-border ferry run turned into a mass-casualty rescue.",
    3: "WHY IT MATTERS: The year's biggest shopping day tests a stretched US consumer.",
}

REGIONS_ORDER = ["North America", "Europe", "East Asia", "Oceania",
                 "Middle East", "Africa", "Ukraine / Russia", "Latin America", "Global"]
REGION_COLOURS = {"North America": (28, 62, 110), "Europe": (120, 60, 140),
                  "East Asia": (178, 34, 28), "Oceania": (20, 120, 110),
                  "Middle East": (176, 132, 30), "Africa": (200, 100, 20),
                  "Ukraine / Russia": (90, 90, 100), "Latin America": (40, 140, 60),
                  "Global": (96, 90, 82)}


def region_counts():
    counts = {}
    for item in ILLUSTRATED:
        counts[item[5]] = counts.get(item[5], 0) + 1
    for item in LISTED:
        counts[item[4]] = counts.get(item[4], 0) + 1
    return counts


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 14
    # ---- masthead
    text(d, (mx, 6), "THE WORLD IN ONE DAY", font(SERIF, 46), INK)
    text(d, (W - mx - 250, 18), "FRIDAY", font(SERIF, 26), RED)
    d.line([mx, 58, W - mx, 58], fill=INK, width=2)
    text(d, (mx, 62), "Friday 27 November 2026  ·  40 stories from every corner of the globe",
         font(SERIF_REG, 15), INK)
    para(d, mx, 82, "A missile-fuel plant burns in Tula, a Hong Kong ferry crashes, and Black Friday crowds flood the shops.",
         font(SERIF_IT, 14), W - 2 * mx, fill=(60, 55, 48), leading=17)
    # ---- stat strip + region bar
    counts = region_counts()
    n_regions = len([r for r in counts if counts[r] > 0])
    sources = set()
    fields = set()
    for item in ILLUSTRATED:
        sources.add(item[3]); fields.add(item[6])
    for item in LISTED:
        sources.add(item[2]); fields.add(item[5])
    stats = ("40 STORIES  ·  %d REGIONS  ·  %d SOURCES  ·  %d FIELDS  ·  13 DRAWN SCENES"
             % (n_regions, len(sources), len(fields)))
    d.rectangle([mx, 112, W - mx, 132], fill=INK)
    text(d, (mx + 8, 116), stats, font(SANS_B, 13), (255, 255, 255))
    y = 138
    x = mx
    for region in REGIONS_ORDER:
        c = counts.get(region, 0)
        if not c:
            continue
        label = "%s %d" % (region, c)
        w = d.textlength(label, font=font(SANS_B, 11)) + 12
        d.rectangle([x, y, x + w, y + 16], fill=REGION_COLOURS[region])
        text(d, (x + 6, y + 2), label, font(SANS_B, 11), (255, 255, 255))
        x += w + 4
    # ---- featured 3
    y0 = 162
    cw = (W - 2 * mx - 16) // 3
    for i, item in enumerate(ILLUSTRATED[:3]):
        n, head, deck, src, status, region, field, scene, lon, lat = item
        fx = mx + i * (cw + 8)
        d.rectangle([fx, y0, fx + cw, y0 + 192], outline=INK, width=1)
        d.rectangle([fx, y0, fx + cw, y0 + 18], fill=RED)
        text(d, (fx + 6, y0 + 2), "%d  %s" % (n, region.upper()), font(SANS_B, 11), (255, 255, 255))
        draw_scene(img, d, (fx + 1, y0 + 19, fx + cw - 1, y0 + 104), scene)
        yy = para(d, fx + 6, y0 + 108, head, font(SANS_B, 12), cw - 12, leading=14)
        yy = para(d, fx + 6, yy + 1, deck, font(SANS, 10), cw - 12, leading=12)
        text(d, (fx + 6, yy + 2), "%s · %s" % (src, status), font(SANS_B, 9), RED)
        para(d, fx + 6, yy + 14, WHY[n], font(SANS_IT, 8), cw - 12, fill=GREY, leading=10)
    # ---- small cards 4-13 (5 x 2)
    y1 = 360
    sw = (W - 2 * mx - 4 * 8) // 5
    sh = 92
    for row in range(2):
        for col in range(5):
            item = ILLUSTRATED[3 + row * 5 + col]
            n, head, deck, src, status, region, field, scene, lon, lat = item
            sx = mx + col * (sw + 8)
            sy = y1 + row * (sh + 8)
            d.rectangle([sx, sy, sx + sw, sy + sh], outline=INK, width=1)
            draw_scene(img, d, (sx + 1, sy + 1, sx + sw - 1, sy + 44), scene)
            # pin number on scene
            d.ellipse([sx + 4, sy + 4, sx + 20, sy + 20], fill=RED, outline=(255, 255, 255))
            text(d, (sx + 9, sy + 6), str(n), font(SANS_B, 10), (255, 255, 255))
            yy = para(d, sx + 4, sy + 47, head, font(SANS_B, 10), sw - 8, leading=11)
            text(d, (sx + 4, sy + sh - 12), "%s · %s" % (src, status), font(SANS_B, 8), RED)
    # ---- timeline + map band
    y2 = 560
    d.line([mx, y2 - 4, W - mx, y2 - 4], fill=INK, width=2)
    text(d, (mx, y2), "THE DAY IN UTC", font(SERIF, 15), INK)
    text(d, (560, y2), "WHERE IT HAPPENED — PINS 1-13", font(SERIF, 15), INK)
    ty = y2 + 20
    for t, ev in TIMELINE:
        text(d, (mx, ty), t, font(SANS_B, 9), RED)
        text(d, (mx + 46, ty), ev, font(SANS, 9), INK)
        ty += 12
    # map
    mapbox = (560, y2 + 20, W - mx, y2 + 128)
    d.rectangle(mapbox, fill=(214, 228, 238), outline=INK, width=1)
    # rough continents, relative to the map box
    mbx0, mby0, mbx1, mby1 = mapbox
    mw0, mh0 = mbx1 - mbx0, mby1 - mby0
    continents = [
        [(0.01, 0.05, 0.20, 0.45), (0.01, 0.45, 0.14, 0.85)],  # N America
        [(0.20, 0.55, 0.32, 0.90)],  # S America
        [(0.44, 0.05, 0.55, 0.45), (0.44, 0.45, 0.55, 0.85)],  # Europe/Africa
        [(0.56, 0.05, 0.82, 0.45), (0.56, 0.45, 0.78, 0.85)],  # Asia
        [(0.82, 0.55, 0.98, 0.85)],  # Oceania
    ]
    for group in continents:
        for (rx0, ry0, rx1, ry1) in group:
            d.rectangle([mbx0 + rx0 * mw0, mby0 + ry0 * mh0,
                         mbx0 + rx1 * mw0, mby0 + ry1 * mh0],
                        fill=(200, 190, 160), outline=(150, 140, 120))
    mw, mh = mapbox[2] - mapbox[0], mapbox[3] - mapbox[1]
    for item in ILLUSTRATED:
        n, head, deck, src, status, region, field, scene, lon, lat = item
        px = mapbox[0] + int((lon + 180) / 360 * mw)
        py = mapbox[1] + int((90 - lat) / 180 * mh)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=(255, 255, 255))
        text(d, (px - 3, py - 6), str(n), font(SANS_B, 8), (255, 255, 255))
    text(d, (560, y2 + 132), "Pins match the 13 illustrated stories above. Southeast Asia: no verified Friday story.",
         font(SANS_IT, 9), GREY)
    # ---- numbered list 14-40
    y3 = 706
    d.line([mx, y3 - 4, W - mx, y3 - 4], fill=INK, width=2)
    text(d, (mx, y3), "THE REST OF THE DAY — STORIES 14-40", font(SERIF, 15), INK)
    colw = (W - 2 * mx - 16) // 3
    for idx, item in enumerate(LISTED):
        n, head, src, status, region, field = item
        col = idx // 9
        row = idx % 9
        lx = mx + col * (colw + 8)
        ly = y3 + 22 + row * 17
        text(d, (lx, ly), "%d." % n, font(SANS_B, 10), RED)
        suffix = " — %s · %s" % (src, status)
        fnt = font(SANS, 9)
        h = head
        while d.textlength(h + suffix, font=fnt) > colw - 22 and len(h) > 12:
            h = h[:len(h) - 4].rstrip() + "…"
        d.text((lx + 22, ly), h + suffix, font=fnt, fill=INK)
    # ---- DATE CHECK
    y4 = 886
    d.rectangle([mx, y4, W - mx, y4 + 82], fill=(255, 235, 232), outline=RED, width=2)
    text(d, (mx + 8, y4 + 4), "DATE CHECK — LEFT OUT, NOT 27 NOVEMBER", font(SANS_B, 12), RED)
    yy = y4 + 20
    for i in range(0, len(DATE_CHECK), 2):
        pair = "  ·  ".join(DATE_CHECK[i:i + 2])
        text(d, (mx + 8, yy), pair, font(SANS, 9), INK)
        yy += 10
    text(d, (mx + 8, yy), NOT_YET, font(SANS_B, 9), DARKRED)
    # ---- footer
    y5 = 972
    d.line([mx, y5, W - mx, y5], fill=INK, width=2)
    text(d, (mx, y5 + 5), "Every story here happened or was first reported on Friday 27 November 2026.",
         font(SERIF_IT, 12), INK)
    text(d, (mx, y5 + 22), "OFFICIAL = authority figures/actions · CONFIRMED = 2+ outlets · REPORTED = 1 outlet · "
         "CLAIM = one party's unverified claim · ONGOING · SCHEDULED TODAY",
         font(SANS, 9), GREY)
    text(d, (mx, y5 + 35), "Scenes are drawn illustrations, not photographs. 40 stories · 9 regions · "
         "Southeast Asia: no verified Friday story. The World in One Day — 27 November 2026.",
         font(SANS, 9), GREY)
    img.save(OUT, optimize=True)
    data = open(OUT, "rb").read()
    print("saved", OUT, img.size, len(data), "bytes",
          hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    build()
