#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news summary image (1024x1024 PNG).

Written from scratch for the make.fun news-image-20261129 bounty.
Runs offline with the Python standard library + Pillow only. Deterministic:
same input, same bytes out (no timestamps, no randomness).
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.environ.get("ENTRY_OUT", "entry.png")

PAPER = (248, 245, 238)
INK = (25, 25, 25)
CARD = (255, 255, 255)
BORDER = (216, 210, 196)
RULE = (25, 25, 25)
RED = (185, 28, 28)
GOLD = (250, 191, 0)
GRAY = (96, 90, 78)
BLUE_DARK = (30, 58, 95)
BLUE_UA = (0, 87, 183)
YELLOW_UA = (255, 213, 0)
TEAL = (13, 110, 110)
SLATE = (51, 65, 85)
GREEN_AI = (16, 163, 127)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill, leading):
    """Draw lines top-left aligned; returns y after the last line."""
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rrect(draw, box, radius, fill=None, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def chip(draw, x, y, label, bg, fg=(255, 255, 255)):
    """Small rounded label; returns width used."""
    fnt = font(SANS_B, 15)
    tw = draw.textlength(label, font=fnt)
    pad_x, pad_y = 10, 5
    w = int(tw) + pad_x * 2
    h = 26
    rrect(draw, [x, y, x + w, y + h], radius=13, fill=bg)
    draw.text((x + pad_x, y + pad_y), label, font=fnt, fill=fg)
    return w


# ---------------------------------------------------------------- pictograms
def pic_ballot(draw, cx, cy, s):
    """Ballot box with a ballot paper and a green check. s = half-size."""
    bx0, by0, bx1, by1 = cx - s, cy - s * 0.55, cx + s, cy + s * 0.75
    rrect(draw, [bx0, by0, bx1, by1], radius=int(s * 0.12), fill=RED)
    # ballot slot
    draw.rectangle([cx - s * 0.45, by0 + 4, cx + s * 0.45, by0 + 12], fill=(120, 10, 10))
    # ballot paper rising out of the slot, tilted
    paper = [(cx - s * 0.34, by0 - s * 0.62), (cx + s * 0.30, by0 - s * 0.78),
             (cx + s * 0.42, by0 - s * 0.10), (cx - s * 0.22, by0 + s * 0.06)]
    draw.polygon(paper, fill=(255, 255, 255), outline=INK)
    # green check on the paper
    draw.line([(cx - s * 0.22, by0 - s * 0.34), (cx - s * 0.06, by0 - s * 0.16),
               (cx + s * 0.26, by0 - s * 0.58)], fill=(22, 140, 60), width=max(4, s // 12))
    # Spanish flag stripes on the box front
    draw.rectangle([bx0, by1 - s * 0.42, bx1, by1 - s * 0.28], fill=RED)
    draw.rectangle([bx0, by1 - s * 0.28, bx1, by1 - s * 0.14], fill=GOLD)
    draw.rectangle([bx0, by1 - s * 0.14, bx1, by1], fill=RED)


def pic_shield(draw, cx, cy, s):
    """Dark shield with a yellow lightning crack: a cyberattack on a state body."""
    top = cy - s
    pts = [(cx - s, top + s * 0.25), (cx + s, top + s * 0.25),
           (cx + s, cy + s * 0.15), (cx, cy + s), (cx - s, cy + s * 0.15)]
    draw.polygon(pts, fill=BLUE_DARK, outline=INK)
    # inner shield line
    inner = [(cx - s * 0.78, top + s * 0.38), (cx + s * 0.78, top + s * 0.38),
             (cx + s * 0.78, cy + s * 0.08), (cx, cy + s * 0.72), (cx - s * 0.78, cy + s * 0.08)]
    draw.line(inner + [inner[0]], fill=(255, 255, 255), width=3)
    # lightning crack
    bolt = [(cx + s * 0.18, top + s * 0.18), (cx - s * 0.16, cy - s * 0.05),
            (cx + s * 0.06, cy - s * 0.05), (cx - s * 0.22, cy + s * 0.55)]
    draw.line(bolt, fill=GOLD, width=max(5, s // 10), joint="curve")
    # small padlock dot at the crack's foot
    draw.ellipse([cx - s * 0.30, cy + s * 0.42, cx - s * 0.14, cy + s * 0.58], fill=GOLD)


def pic_derrick(draw, cx, cy, s):
    """Oil derrick silhouette with a flame: strikes on oil facilities."""
    base_y = cy + s * 0.8
    # derrick frame (black lattice tower)
    draw.line([(cx - s * 0.55, base_y), (cx - s * 0.10, cy - s * 0.75)], fill=INK, width=6)
    draw.line([(cx + s * 0.55, base_y), (cx + s * 0.10, cy - s * 0.75)], fill=INK, width=6)
    draw.line([(cx - s * 0.42, base_y - s * 0.35), (cx + s * 0.42, base_y - s * 0.35)], fill=INK, width=5)
    draw.line([(cx - s * 0.30, base_y - s * 0.70), (cx + s * 0.30, base_y - s * 0.70)], fill=INK, width=5)
    draw.line([(cx - s * 0.55, base_y), (cx + s * 0.30, base_y - s * 0.70)], fill=INK, width=3)
    draw.line([(cx + s * 0.55, base_y), (cx - s * 0.30, base_y - s * 0.70)], fill=INK, width=3)
    # ground + blue/yellow bar
    draw.rectangle([cx - s * 0.75, base_y, cx + s * 0.75, base_y + 8], fill=BLUE_UA)
    draw.rectangle([cx - s * 0.75, base_y + 8, cx + s * 0.75, base_y + 16], fill=YELLOW_UA)
    # flame above the tower
    fx, fy = cx + s * 0.45, cy - s * 0.55
    flame = [(fx, fy - s * 0.55), (fx + s * 0.28, fy - s * 0.05), (fx + s * 0.16, fy + s * 0.22),
             (fx - s * 0.16, fy + s * 0.22), (fx - s * 0.28, fy - s * 0.05)]
    draw.polygon(flame, fill=(245, 130, 20))
    inner = [(fx, fy - s * 0.28), (fx + s * 0.14, fy), (fx - s * 0.14, fy)]
    draw.polygon(inner, fill=(255, 210, 60))


def pic_ship(draw, cx, cy, s):
    """Cargo ship on waves with a missile arcing overhead."""
    hull_y = cy + s * 0.35
    hull = [(cx - s * 0.85, hull_y), (cx + s * 0.85, hull_y),
            (cx + s * 0.62, hull_y + s * 0.30), (cx - s * 0.62, hull_y + s * 0.30)]
    draw.polygon(hull, fill=SLATE)
    # containers
    draw.rectangle([cx - s * 0.62, hull_y - s * 0.30, cx - s * 0.18, hull_y], fill=RED)
    draw.rectangle([cx - s * 0.12, hull_y - s * 0.30, cx + s * 0.32, hull_y], fill=TEAL)
    draw.rectangle([cx + s * 0.38, hull_y - s * 0.18, cx + s * 0.72, hull_y], fill=GOLD)
    # bridge mast
    draw.line([(cx + s * 0.55, hull_y - s * 0.18), (cx + s * 0.55, hull_y - s * 0.55)], fill=INK, width=4)
    # waves
    for i, wy in enumerate((hull_y + s * 0.48, hull_y + s * 0.66)):
        draw.arc([cx - s * 0.95, wy - s * 0.18, cx + s * 0.95, wy + s * 0.18],
                 200, 340, fill=BLUE_DARK, width=4)
    # missile arcing above, nose up-right, with a smoke trail
    mx, my = cx + s * 0.10, cy - s * 0.55
    draw.line([(cx - s * 0.80, cy - s * 0.10), (mx - s * 0.28, my + s * 0.22)],
              fill=(180, 180, 180), width=5)
    draw.ellipse([mx - s * 0.30, my - s * 0.10, mx + s * 0.30, my + s * 0.10],
                 fill=(230, 230, 230), outline=INK)
    draw.polygon([(mx + s * 0.30, my - s * 0.08), (mx + s * 0.52, my), (mx + s * 0.30, my + s * 0.08)],
                 fill=RED)
    draw.polygon([(mx - s * 0.30, my), (mx - s * 0.42, my - s * 0.14), (mx - s * 0.42, my + s * 0.14)],
                 fill=(245, 130, 20))


def pic_scales(draw, cx, cy, s):
    """Scales of justice with a green circuit spark: a tech trade-secrets fight."""
    # center pole and beam
    draw.line([(cx, cy - s * 0.75), (cx, cy + s * 0.75)], fill=INK, width=6)
    draw.line([(cx - s * 0.72, cy - s * 0.55), (cx + s * 0.72, cy - s * 0.55)], fill=INK, width=5)
    draw.ellipse([cx - s * 0.10, cy - s * 0.88, cx + s * 0.10, cy - s * 0.68], fill=GREEN_AI)
    # left pan
    draw.line([(cx - s * 0.72, cy - s * 0.55), (cx - s * 0.72, cy - s * 0.10)], fill=INK, width=3)
    draw.line([(cx - s * 0.72, cy - s * 0.10), (cx - s * 0.98, cy + s * 0.18)], fill=INK, width=3)
    draw.line([(cx - s * 0.72, cy - s * 0.10), (cx - s * 0.46, cy + s * 0.18)], fill=INK, width=3)
    draw.arc([cx - s * 0.98, cy + s * 0.02, cx - s * 0.46, cy + s * 0.34], 0, 180, fill=INK, width=4)
    # right pan
    draw.line([(cx + s * 0.72, cy - s * 0.55), (cx + s * 0.72, cy - s * 0.10)], fill=INK, width=3)
    draw.line([(cx + s * 0.72, cy - s * 0.10), (cx + s * 0.46, cy + s * 0.18)], fill=INK, width=3)
    draw.line([(cx + s * 0.72, cy - s * 0.10), (cx + s * 0.98, cy + s * 0.18)], fill=INK, width=3)
    draw.arc([cx + s * 0.46, cy + s * 0.02, cx + s * 0.98, cy + s * 0.34], 0, 180, fill=INK, width=4)
    # base
    draw.line([(cx - s * 0.35, cy + s * 0.75), (cx + s * 0.35, cy + s * 0.75)], fill=INK, width=6)
    # green spark between the pans
    draw.line([(cx - s * 0.08, cy + s * 0.30), (cx + s * 0.06, cy + s * 0.05),
               (cx - s * 0.04, cy + s * 0.05), (cx + s * 0.10, cy - s * 0.22)],
              fill=GREEN_AI, width=4)


# ------------------------------------------------------------------- content
# Five stories, every figure verified against live reporting on 29 Nov 2026.
STORIES = [
    {
        "kicker": "UNITED KINGDOM  ·  CYBERATTACK",
        "accent": BLUE_DARK,
        "headline": "DWP cyberattack knocks benefits portals offline",
        "deck": "Pension, Universal Credit and PIP portals taken down; no data compromised, payments continue.",
        "chip": "48+ HOURS OFFLINE",
        "pic": "shield",
    },
    {
        "kicker": "UKRAINE  ·  WAR",
        "accent": BLUE_UA,
        "headline": "Ukraine hits 3 Russian oil sites; Nizhyn toll hits 7",
        "deck": "Kyiv confirms strikes on oil sites in Samara and Bashkortostan; Nizhyn strike kills seven.",
        "chip": "7 KILLED  ·  7 INJURED",
        "pic": "derrick",
    },
    {
        "kicker": "RED SEA  ·  YEMEN",
        "accent": TEAL,
        "headline": "Saudi downs 2 Houthi missiles; ship seized off Yemen",
        "deck": "Coalition downs two missiles aimed at Riyadh; armed men board a cargo ship off Balhaf.",
        "chip": "2 MISSILES DOWN",
        "pic": "ship",
    },
    {
        "kicker": "TECH  ·  COURTS",
        "accent": SLATE,
        "headline": "OpenAI countersues Apple in trade-secrets fight",
        "deck": "Apple is accused of stealing secrets and pressuring suppliers; trial set for July 2027.",
        "chip": "12 COUNTERCLAIMS",
        "pic": "scales",
    },
]

PIC_FUNCS = {"shield": pic_shield, "derrick": pic_derrick,
             "ship": pic_ship, "scales": pic_scales}


def draw_panel(draw, x, y, w, h, story):
    """One grid story card."""
    rrect(draw, [x, y, x + w, y + h], radius=10, fill=CARD, outline=BORDER, width=2)
    draw.rectangle([x + 10, y, x + 18, y + h], fill=story["accent"])
    tx = x + 32
    # kicker (left) and pictogram (top-right)
    draw.text((tx, y + 14), story["kicker"], font=font(SANS_B, 15), fill=story["accent"])
    PIC_FUNCS[story["pic"]](draw, x + w - 46, y + 34, 32)
    # headline, three lines max, narrowed to clear the icon
    hl = wrap(draw, story["headline"], font(SERIF_B, 26), w - 126)
    text_block(draw, tx, y + 40, hl[:3], font(SERIF_B, 26), INK, 31)
    # deck, two lines max
    dk = wrap(draw, story["deck"], font(SANS, 17), w - 48)
    text_block(draw, tx, y + 136, dk[:2], font(SANS, 17), (60, 56, 48), 21)
    # chip bottom-left
    chip(draw, tx, y + h - 34, story["chip"], story["accent"])


# ------------------------------------------------------------------- layout
def draw_masthead(draw):
    draw.rectangle([36, 26, 988, 30], fill=RED)
    title = "WORLD NEWS"
    fnt = font(SERIF_B, 66)
    tw = draw.textlength(title, font=fnt)
    draw.text(((W - tw) / 2, 40), title, font=fnt, fill=INK)
    date = "SUNDAY,  29 NOVEMBER 2026"
    fnt2 = font(SANS_B, 27)
    tw2 = draw.textlength(date, font=fnt2)
    draw.text(((W - tw2) / 2, 118), date, font=fnt2, fill=RED)
    draw.rectangle([36, 156, 988, 158], fill=RULE)


def draw_hero(draw):
    x, y, w, h = 36, 172, 952, 296
    rrect(draw, [x, y, x + w, y + h], radius=10, fill=CARD, outline=BORDER, width=2)
    draw.rectangle([x + 10, y, x + 18, y + h], fill=RED)
    tx = x + 34
    draw.text((tx, y + 16), "SPAIN  ·  ELECTION", font=font(SANS_B, 17), fill=RED)
    hl = wrap(draw, "Spain votes — far-right Vox set to be kingmaker",
              font(SERIF_B, 40), 560)
    text_block(draw, tx, y + 44, hl, font(SERIF_B, 40), INK, 48)
    deck = ("PP leads at about 32% but needs Vox — a coalition would put the "
            "far right in national government for the first time since Franco.")
    dk = wrap(draw, deck, font(SANS, 20), 560)
    text_block(draw, tx, y + 148, dk, font(SANS, 20), (60, 56, 48), 26)
    # final-poll bars
    polls = [("PP", 32, (0, 90, 160)), ("PSOE", 31, RED), ("VOX", 17, (34, 120, 34))]
    by = y + 236
    for label, pct, color in polls:
        draw.text((tx, by), label, font=font(SANS_B, 16), fill=INK)
        bx = tx + 62
        draw.rectangle([bx, by + 2, bx + 300, by + 16], fill=(232, 228, 218))
        draw.rectangle([bx, by + 2, bx + int(300 * pct / 35), by + 16], fill=color)
        draw.text((bx + 308, by), f"{pct}%", font=font(SANS_B, 16), fill=INK)
        by += 22
    # ballot-box pictogram, right side
    pic_ballot(draw, 830, y + 150, 105)


def draw_footer(draw):
    draw.rectangle([36, 952, 988, 954], fill=BORDER)
    note = ("Sources: Reuters  ·  France 24  ·  CNN  ·  TechCrunch  ·  UKMTO"
            "     —     Compiled Sunday 29 November 2026")
    fnt = font(SANS, 15)
    tw = draw.textlength(note, font=fnt)
    draw.text(((W - tw) / 2, 966), note, font=fnt, fill=GRAY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    draw_masthead(draw)
    draw_hero(draw)
    # 2x2 grid of the four remaining stories
    positions = [(36, 488), (522, 488), (36, 724), (522, 724)]
    for (px, py), story in zip(positions, STORIES):
        draw_panel(draw, px, py, 466, 216, story)
    draw_footer(draw)
    img.save(OUT, format="PNG", optimize=True)


if __name__ == "__main__":
    main()
