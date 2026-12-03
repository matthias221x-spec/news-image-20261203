#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news front page (1024x1024 PNG).

Everything is drawn with PIL primitives: no photos, no network, no
downloaded assets. Fonts are DejaVu/Liberation from the local system.
Run: python3 draw.py  ->  entry.png
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 231)
INK = (20, 20, 20)
NAVY = (15, 43, 70)
RED = (176, 30, 36)
GOLD = (200, 162, 74)
GREY = (90, 86, 78)
WHITE = (255, 255, 255)
CARD = (255, 255, 255)
LIGHT_BLUE = (38, 90, 140)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def fit_font(draw, text, path, size, max_w):
    """Largest size <= size at which text fits max_w."""
    while size > 18:
        f = font(path, size)
        if draw.textlength(text, font=f) <= max_w:
            return f
        size -= 1
    return font(path, 18)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_star(d, cx, cy, r_out, r_in, fill, rot=-90):
    pts = []
    for i in range(10):
        r = r_out if i % 2 == 0 else r_in
        a = math.radians(rot + i * 36)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=fill)


def flag_china(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(222, 41, 16))
    draw_star(d, x + w * 0.20, y + h * 0.28, h * 0.20, h * 0.08, (255, 222, 0))
    for sx, sy in [(0.42, 0.14), (0.52, 0.26), (0.52, 0.42), (0.42, 0.52)]:
        draw_star(d, x + w * sx, y + h * sy, h * 0.07, h * 0.028, (255, 222, 0))


def flag_nk(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h * 0.16], fill=(36, 68, 160))
    d.rectangle([x, y + h * 0.16, x + w, y + h * 0.24], fill=WHITE)
    d.rectangle([x, y + h * 0.24, x + w, y + h * 0.76], fill=(237, 28, 36))
    d.rectangle([x, y + h * 0.76, x + w, y + h * 0.84], fill=WHITE)
    d.rectangle([x, y + h * 0.84, x + w, y + h], fill=(36, 68, 160))
    d.ellipse([x + w * 0.18, y + h * 0.28, x + w * 0.42, y + h * 0.72], fill=WHITE)
    draw_star(d, x + w * 0.30, y + h * 0.50, h * 0.17, h * 0.068, (237, 28, 36))


def rising_chart(d, x, y, w, h, color, points):
    """points: list of (0..1, 0..1) fractions; y=0 is top."""
    px = [x + fx * w for fx, _ in points]
    py = [y + (1 - fy) * h for _, fy in points]
    for i in range(len(px) - 1):
        d.line([px[i], py[i], px[i + 1], py[i + 1]], fill=color, width=5)
    for cx, cy in zip(px, py):
        d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=color)
    # arrowhead on last segment
    ax, ay = px[-1], py[-1]
    d.polygon([(ax, ay - 12), (ax - 12, ay + 6), (ax + 2, ay + 2)], fill=color)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.rectangle([0, 148, W, 154], fill=GOLD)
    title = "THE WORLD IN ONE DAY"
    tf = font(SERIF_B, 62)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 22), title, font=tf, fill=WHITE)
    sub = "T H U R S D A Y ,  3  D E C E M B E R  2 0 2 6"
    sf = font(SANS_B, 25)
    sw = d.textlength(sub, font=sf)
    d.text(((W - sw) / 2, 100), sub, font=sf, fill=(214, 178, 106))

    # ---- lead story ----
    lx, ly, lw, lh = 24, 172, 976, 252
    d.rectangle([lx, ly, lx + lw, ly + lh], fill=CARD, outline=(200, 192, 172), width=2)
    d.rectangle([lx, ly, lx + 10, ly + lh], fill=RED)
    d.text((lx + 28, ly + 16), "LEAD STORY  ·  DIPLOMACY IN BEIJING",
           font=font(SANS_B, 21), fill=RED)
    hf = font(SERIF_B, 66)
    d.text((lx + 26, ly + 48), "KIM IN BEIJING", font=hf, fill=INK)
    deck = ("Kim Jong Un makes his first state visit to China in 15 years. "
            "Xi and Kim agree to deepen ties between Beijing and Pyongyang.")
    df = font(SANS, 25)
    y = ly + 132
    for line in wrap(d, deck, df, 600):
        d.text((lx + 28, y), line, font=df, fill=(50, 50, 50))
        y += 34
    # visual: two flags on poles over a skyline
    vx, vy, vw, vh = lx + 668, ly + 18, 284, 216
    d.rectangle([vx, vy, vx + vw, vy + vh], fill=(232, 238, 244), outline=(200, 192, 172))
    for bx in range(vx + 8, vx + vw - 8, 34):
        bh = 18 + ((bx * 7) % 26)
        d.rectangle([bx, vy + 172 - bh, bx + 24, vy + 172], fill=(120, 130, 145))
    d.rectangle([vx, vy + 172, vx + vw, vy + vh], fill=(90, 100, 115))
    flag_china(d, vx + 22, vy + 26, 108, 72)
    flag_nk(d, vx + 154, vy + 26, 108, 72)
    d.line([vx + 22, vy + 26, vx + 22, vy + 150], fill=INK, width=3)
    d.line([vx + 154, vy + 26, vx + 154, vy + 150], fill=INK, width=3)
    lab = "CHINA  ·  NORTH KOREA"
    lf = font(SANS_B, 17)
    lw2 = d.textlength(lab, font=lf)
    d.text(((vx + vx + vw - lw2) / 2, vy + 186), lab, font=lf, fill=WHITE)

    # ---- story cards ----
    def card(x, y, w, h, kicker, headline, deck_text, accent, text_w=None):
        d.rectangle([x, y, x + w, y + h], fill=CARD, outline=(200, 192, 172), width=2)
        d.rectangle([x, y, x + w, y + 8], fill=accent)
        d.text((x + 20, y + 20), kicker, font=font(SANS_B, 19), fill=accent)
        d.text((x + 20, y + 50), headline,
               font=fit_font(d, headline, SERIF_B, 40, w - 40), fill=INK)
        df2 = font(SANS, 22)
        yy = y + 104
        for line in wrap(d, deck_text, df2, text_w or (w - 40)):
            d.text((x + 20, yy), line, font=df2, fill=(50, 50, 50))
            yy += 29
        return yy

    # oil card
    cx, cy, cw, chh = 24, 444, 482, 236
    bottom = card(cx, cy, cw, chh, "ENERGY  ·  STRAIT OF HORMUZ", "BRENT TOPS $96",
                  "Two more tankers hit mines in the strait; shipping fears lift crude.",
                  (150, 90, 20))
    rising_chart(d, cx + 24, cy + 178, 190, 44, (150, 90, 20),
                 [(0, 0.15), (0.25, 0.30), (0.5, 0.45), (0.75, 0.70), (1, 0.95)])
    d.text((cx + 232, cy + 176), "+$4.35 Tue\n$96.20 Wed", font=font(SANS_B, 21), fill=(150, 90, 20))
    # barrel
    bx, by = cx + 378, cy + 172
    d.rounded_rectangle([bx, by, bx + 84, by + 54], radius=8, fill=(60, 60, 60))
    d.rectangle([bx, by + 12, bx + 84, by + 18], fill=(120, 120, 120))
    d.rectangle([bx, by + 36, bx + 84, by + 42], fill=(120, 120, 120))
    d.text((bx + 24, by + 20), "OIL", font=font(SANS_B, 20), fill=WHITE)

    # markets card
    cx2 = 518
    card(cx2, cy, cw, chh, "MARKETS  ·  WASHINGTON", "YIELDS HOLD ABOVE 5%",
         "Traders price a quarter-point Fed hike on 9 December.",
         NAVY)
    rising_chart(d, cx2 + 24, cy + 178, 190, 44, NAVY,
                 [(0, 0.55), (0.25, 0.45), (0.5, 0.65), (0.75, 0.80), (1, 0.92)])
    d.text((cx2 + 232, cy + 176), "5.08%\nDec 8–9", font=font(SANS_B, 21), fill=NAVY)
    # bond bars
    bx2, by2 = cx2 + 372, cy + 172
    for i, bh in enumerate([18, 28, 40, 52]):
        d.rectangle([bx2 + i * 26, by2 + 52 - bh, bx2 + i * 26 + 18, by2 + 52],
                    fill=NAVY if i < 3 else GOLD)

    # tech card
    cy3 = 696
    card(24, cy3, cw, 196, "TECH  ·  CAPITOL HILL", "HUANG ON THE HILL",
         "Nvidia chief faces Congress over AI chips reaching China.",
         (90, 60, 140), text_w=290)
    # chip
    chx, chy = 24 + 352, cy3 + 122
    d.rectangle([chx, chy, chx + 104, chy + 58], fill=(40, 40, 55), outline=GOLD, width=3)
    d.rectangle([chx + 30, chy + 17, chx + 74, chy + 41], fill=GOLD)
    for i in range(3):
        d.line([chx + 18 + i * 34, chy, chx + 18 + i * 34, chy - 12], fill=(40, 40, 55), width=5)
        d.line([chx + 18 + i * 34, chy + 58, chx + 18 + i * 34, chy + 70], fill=(40, 40, 55), width=5)
    d.text((chx + 38, chy + 19), "AI", font=font(SANS_B, 21), fill=(40, 40, 55))

    # syria card
    card(cx2, cy3, cw, 196, "MIDDLE EAST  ·  DAMASCUS", "AID CLEARED FOR SYRIA",
         "Trump authorises US military aid as ties with Damascus thaw.",
         (20, 110, 70), text_w=290)
    sx, sy = cx2 + 352, cy3 + 122
    d.ellipse([sx, sy, sx + 104, sy + 58], outline=(20, 110, 70), width=4)
    d.line([sx + 52, sy, sx + 52, sy + 58], fill=(20, 110, 70), width=2)
    d.line([sx, sy + 29, sx + 104, sy + 29], fill=(20, 110, 70), width=2)
    draw_star(d, sx + 52, sy + 29, 15, 6, (20, 110, 70))

    # ---- ticker ----
    ty = 912
    d.rectangle([0, ty, W, ty + 64], fill=NAVY)
    tick = ("ALSO TODAY  ·  Senate sends Epstein-files bill to Trump  —  Germany plans "
            "€6.7bn space defence  —  India votes to expand parliament to 850 seats")
    tf2 = font(SANS_B, 20)
    lines = wrap(d, tick, tf2, W - 48)
    yy = ty + 8
    for line in lines[:2]:
        tw2 = d.textlength(line, font=tf2)
        d.text(((W - tw2) / 2, yy), line, font=tf2, fill=WHITE)
        yy += 26

    # ---- footer ----
    foot = "All stories first reported on 3 December 2026  ·  Compiled from wire reports (Reuters, AP, Bloomberg)"
    ff = font(SANS, 16)
    fw = d.textlength(foot, font=ff)
    d.text(((W - fw) / 2, 988), foot, font=ff, fill=GREY)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
