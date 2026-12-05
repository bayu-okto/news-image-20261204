#!/usr/bin/env python3
"""Draw the 4 December 2026 front page: THE WORLD TODAY, 1024x1024.

All artwork is drawn in code (flat vector-style shapes + text). No photos,
no copied assets. Run: python3 render.py  ->  writes entry.png next to it.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (247, 241, 227)   # warm newsprint cream
INK = (17, 17, 17)
RED = (176, 32, 32)
GREY = (110, 105, 95)
DARK_BLUE = (28, 52, 96)
ORANGE = (232, 116, 28)
YELLOW = (245, 196, 66)
SMOKE = (150, 146, 138)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap_text(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_w, lh, fill=INK):
    lines = wrap_text(draw, text, fnt, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def tracked(draw, cx, y, text, fnt, fill, spacing=4):
    """Draw text centred on cx with extra letter spacing."""
    widths = [draw.textlength(ch, font=fnt) for ch in text]
    total = sum(widths) + spacing * (len(text) - 1)
    x = cx - total / 2
    for ch, w in zip(text, widths):
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += w + spacing


def hrule(draw, x0, x1, y, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def vrule(draw, x, y0, y1, width=1, fill=INK):
    draw.line([(x, y0), (x, y1)], fill=fill, width=width)


def kicker(draw, x, y, text, size=19):
    f = font(SANS_B, size)
    draw.text((x, y), text, font=f, fill=RED)
    return y + size + 8


def headline(draw, x, y, text, size, max_w, lh=None):
    f = font(SERIF_B, size)
    lh = lh or int(size * 1.22)
    return draw_wrapped(draw, x, y, text, f, max_w, lh)


def deck(draw, x, y, text, size, max_w, lh=None):
    f = font(SANS, size)
    lh = lh or int(size * 1.35)
    return draw_wrapped(draw, x, y, text, f, max_w, lh)


def flame(d, x, y_base, w, h, colour=ORANGE):
    """A simple flame: triangle with a curved tongue."""
    pts = [(x, y_base), (x + w * 0.28, y_base - h * 0.75),
           (x + w * 0.5, y_base - h), (x + w * 0.72, y_base - h * 0.7),
           (x + w, y_base)]
    d.polygon(pts, fill=colour)
    pts2 = [(x + w * 0.3, y_base), (x + w * 0.45, y_base - h * 0.5),
            (x + w * 0.55, y_base - h * 0.62), (x + w * 0.7, y_base - h * 0.4),
            (x + w * 0.72, y_base)]
    d.polygon(pts2, fill=YELLOW)


def burning_town(d, x, y, w, h):
    """Night skyline with flames and smoke, drawn flat."""
    ground = y + h - 18
    for (sx, sy, sr) in [(x + 60, y + 8, 16), (x + 150, y + 2, 20),
                         (x + 240, y + 10, 15), (x + 290, y + 22, 11)]:
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=SMOKE)
    heights = [62, 96, 74, 108, 58, 88]
    bw = w // len(heights)
    for i, bh in enumerate(heights):
        bx = x + i * bw + 3
        d.rectangle([bx, ground - bh, bx + bw - 6, ground], fill=(26, 26, 26))
        for wy in range(ground - bh + 10, ground - 8, 18):
            for wx in (bx + 8, bx + bw - 18):
                if (wx + wy) % 3 == 0:
                    d.rectangle([wx, wy, wx + 6, wy + 8], fill=YELLOW)
    flame(d, x + 40, ground - heights[1] + 4, 34, 52)
    flame(d, x + 200, ground - heights[3] + 4, 40, 60)
    d.line([(x, ground), (x + w, ground)], fill=INK, width=3)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    L, R = 48, 976  # content margins

    # ----- top meta line -----
    small = font(SANS, 16)
    d.text((L, 20), "VOL. 1 — NO. 338", font=small, fill=INK)
    tracked(d, W // 2, 20, "FRIDAY", small, INK, spacing=6)
    tw = d.textlength("ONE PICTURE A DAY", font=small)
    d.text((R - tw, 20), "ONE PICTURE A DAY", font=small, fill=INK)
    hrule(d, L, R, 46, 2)
    hrule(d, L, R, 51, 5)

    # ----- masthead -----
    mast = font(SERIF_B, 80)
    d.text((W // 2 - d.textlength("THE WORLD TODAY", font=mast) / 2, 58),
           "THE WORLD TODAY", font=mast, fill=INK)
    tracked(d, W // 2, 148, "FRIDAY, 4 DECEMBER 2026", font(SANS, 21), INK,
            spacing=5)
    hrule(d, L, R, 180, 4)
    hrule(d, L, R, 186, 2)

    # ----- LEAD: Papua unrest -----
    ly = 200
    kicker(d, L, ly, "UNREST · INDONESIA")
    hy = headline(d, L, ly + 30, "62 KILLED IN PAPUA UNREST", 54, 560, 62)
    deck(d, L, hy + 8,
         "Police say 62 people have died in days of unrest across Papua — "
         "39 of them in Wamena. Another 69 are hurt and 11,111 displaced.",
         20, 560, 27)

    # lead art, right column
    ax, ay, aw = 648, ly + 4, R - 648
    burning_town(d, ax, ay, aw, 148)
    stat = font(SERIF_B, 46)
    d.text((ax, ay + 158), "62 DEAD", font=stat, fill=RED)
    cap = font(SANS_B, 14)
    d.text((ax, ay + 212), "POLICE TOLL IN PAPUA", font=cap, fill=INK)
    d.text((ax, ay + 232), "39 OF THEM IN WAMENA", font=cap, fill=GREY)

    hrule(d, L, R, 454, 2)

    # ----- ROW 2: Sarov | Gaza -----
    ry = 468
    col_w = 448
    # Sarov (left)
    x = L
    kicker(d, x, ry, "RUSSIA · SAROV")
    hy = headline(d, x, ry + 30, "BLAST KILLS FIVE AT NUCLEAR ARMS CENTRE",
                  30, col_w, 37)
    deck(d, x, hy + 6,
         "Fire erupts at the Sarov research site, heart of Moscow's nuclear "
         "weapons programme; officials say no radiation leaked.",
         18, col_w, 24)
    # Gaza (right)
    x = 528
    kicker(d, x, ry, "MIDDLE EAST · GAZA")
    hy = headline(d, x, ry + 30, "GAZA FORCE COULD ENTER IN 30 TO 60 DAYS",
                  30, col_w, 37)
    deck(d, x, hy + 6,
         "Board of Peace chief Nickolay Mladenov tells AP the stabilisation "
         "force should deploy soon; up to 500 troops within 60 days, "
         "starting in Rafah.",
         18, col_w, 24)
    vrule(d, 512, ry, 672, 1)

    hrule(d, L, R, 672, 2)

    # ----- ROW 3: González | fake call | EU aid -----
    ry = 686
    cw = 293
    cols = [
        (L, "AMERICAS · CARACAS", "VENEZUELA'S GONZÁLEZ COMES HOME",
         "Opposition leader lands at Caracas airport from Spain, greeted "
         "by crowds."),
        (L + cw + 24, "EUROPE · MOSCOW", "MOSCOW PRESSES FAKE MACRON–BURNHAM CALL",
         "Russia summons UK and French envoys over the bogus transcript."),
        (L + 2 * (cw + 24), "EUROPE · BRUSSELS",
         "EU SENDS €1.79BN TO SHIELD UKRAINE'S SKIES",
         "Ninth payment under the €90bn loan buys drones and SAMP/T air "
         "defences."),
    ]
    for (x, kick, head, body) in cols:
        kicker(d, x, ry, kick, size=16)
        hy = headline(d, x, ry + 28, head, 22, cw, 27)
        deck(d, x, hy + 6, body, 15, cw, 20)
    vrule(d, L + cw + 12, ry, 864, 1)
    vrule(d, L + 2 * (cw + 24) - 12, ry, 864, 1)

    hrule(d, L, R, 864, 2)

    # ----- THE DAY IN BRIEF -----
    by = 878
    kicker(d, L, by, "THE DAY IN BRIEF", size=16)
    brief = [
        "UN urges human control of all nuclear weapons.",
        "Philippine VP testifies in her impeachment trial.",
        "Kim Jong Un returns home from a state visit to China.",
        "Hezbollah supporters block roads in Beirut.",
        "Shipping carbon-price talks end with no deal.",
        "Canadian pilot drops leaflets over Havana.",
    ]
    bf = font(SANS, 15)
    col2_x = 512
    for i, item in enumerate(brief):
        bx = L if i < 3 else col2_x
        yy = by + 28 + (i % 3) * 22
        d.text((bx, yy), "•", font=bf, fill=RED)
        d.text((bx + 14, yy), item, font=bf, fill=INK)

    # ----- footer -----
    foot = font(SANS, 12)
    tracked(d, W // 2, 984,
            "THE WORLD TODAY — 4 DECEMBER 2026 · EVERY PICTURE DRAWN IN CODE",
            foot, GREY, spacing=2)

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
