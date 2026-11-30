#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news front page (1024x1024 PNG).

Every story below was first reported on Sunday 29 November 2026 (morning
briefs / Reuters schedule of that day) or happened that day:
- Spain snap general election: results — PP wins 133 seats, right bloc
  187/350 majority; Sánchez concedes, Feijóo to be PM (v2, 30 Nov).
- Taiwan local elections + nuclear referendum: results reported 29 Nov.
- Hormuz tankers / Strait of Hormuz statements: reported 29 Nov.
- Kunar school blast, LA quake, Netanyahu-Eisenkot talks, Davis Cup semi:
  reported in the 29 Nov morning briefs.
Drawn with Pillow only; no external assets, so the output is fully
deterministic (same bytes every run).
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
NAVY = (20, 33, 61)
RED = (192, 57, 43)
INK = (30, 30, 30)
GREY = (90, 88, 82)
CARD = (255, 255, 255)
LINE = (210, 205, 192)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by pixel width."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_icon(d, kind, x, y, s, color):
    """Small white-on-colour pictogram drawn from primitives."""
    if kind == "ballot":  # ballot box with a tick
        d.rounded_rectangle([x, y + s * 0.35, x + s, y + s * 0.95], radius=4, fill=color)
        d.rectangle([x + s * 0.1, y + s * 0.22, x + s * 0.9, y + s * 0.42], fill=color)
        d.line([x + s * 0.28, y + s * 0.62, x + s * 0.45, y + s * 0.8,
                x + s * 0.75, y + s * 0.45], fill=(255, 255, 255), width=6)
    elif kind == "flag":  # flag on a pole
        d.rectangle([x + s * 0.12, y + s * 0.05, x + s * 0.2, y + s * 0.95], fill=color)
        d.polygon([(x + s * 0.2, y + s * 0.08), (x + s * 0.95, y + s * 0.22),
                   (x + s * 0.2, y + s * 0.42)], fill=color)
        d.ellipse([x + s * 0.3, y + s * 0.62, x + s * 0.62, y + s * 0.94], fill=color)
    elif kind == "ship":  # tanker on waves
        d.polygon([(x + s * 0.05, y + s * 0.45), (x + s * 0.95, y + s * 0.45),
                   (x + s * 0.8, y + s * 0.75), (x + s * 0.2, y + s * 0.75)], fill=color)
        d.rectangle([x + s * 0.3, y + s * 0.2, x + s * 0.42, y + s * 0.45], fill=color)
        d.rectangle([x + s * 0.55, y + s * 0.28, x + s * 0.67, y + s * 0.45], fill=color)
        d.arc([x, y + s * 0.78, x + s * 0.45, y + s * 1.05], 0, 180, fill=color, width=4)
        d.arc([x + s * 0.55, y + s * 0.78, x + s, y + s * 1.05], 0, 180, fill=color, width=4)
    elif kind == "school":  # schoolhouse
        d.polygon([(x + s * 0.5, y + s * 0.05), (x + s * 0.95, y + s * 0.4),
                   (x + s * 0.05, y + s * 0.4)], fill=color)
        d.rectangle([x + s * 0.15, y + s * 0.4, x + s * 0.85, y + s * 0.92], fill=color)
        d.rectangle([x + s * 0.42, y + s * 0.62, x + s * 0.58, y + s * 0.92], fill=(255, 255, 255))
    elif kind == "quake":  # seismograph zigzag
        pts = [(x, y + s * 0.5), (x + s * 0.2, y + s * 0.5), (x + s * 0.3, y + s * 0.15),
               (x + s * 0.42, y + s * 0.85), (x + s * 0.55, y + s * 0.3),
               (x + s * 0.68, y + s * 0.65), (x + s * 0.78, y + s * 0.5), (x + s, y + s * 0.5)]
        d.line(pts, fill=color, width=6, joint="curve")
    elif kind == "columns":  # parliament / unity talks
        for i in range(3):
            cx = x + s * (0.18 + i * 0.32)
            d.rectangle([cx, y + s * 0.35, cx + s * 0.14, y + s * 0.85], fill=color)
        d.polygon([(x + s * 0.05, y + s * 0.32), (x + s * 0.95, y + s * 0.32),
                   (x + s * 0.5, y + s * 0.05)], fill=color)
        d.rectangle([x + s * 0.05, y + s * 0.85, x + s * 0.95, y + s * 0.95], fill=color)
    elif kind == "trophy":  # trophy cup
        d.polygon([(x + s * 0.1, y + s * 0.08), (x + s * 0.9, y + s * 0.08),
                   (x + s * 0.78, y + s * 0.55), (x + s * 0.22, y + s * 0.55)], fill=color)
        d.rectangle([x + s * 0.44, y + s * 0.55, x + s * 0.56, y + s * 0.78], fill=color)
        d.rectangle([x + s * 0.28, y + s * 0.78, x + s * 0.72, y + s * 0.9], fill=color)


def fit_font(draw, path, size, text, max_w):
    """Largest size at or below `size` whose text fits max_w."""
    while size > 10:
        fnt = font(path, size)
        if draw.textlength(text, font=fnt) <= max_w:
            return fnt
        size -= 2
    return font(path, size)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # margin

    # ---- masthead ----
    f_kicker = font(SANS_B, 26)
    f_sub = font(SANS, 22)
    d.text((W // 2, 34), "THE WORLD IN ONE PICTURE", font=f_kicker,
           fill=RED, anchor="ma")
    date_text = "SUNDAY, 29 NOVEMBER 2026"
    f_date = fit_font(d, SERIF_B, 60, date_text, W - 2 * M)
    date_top = 72
    d.text((W // 2, date_top), date_text, font=f_date, fill=NAVY, anchor="ma")
    date_h = d.textbbox((0, 0), date_text, font=f_date)[3]
    rule_y = date_top + date_h + 14
    d.line([(M, rule_y), (W - M, rule_y)], fill=RED, width=4)
    d.text((W // 2, rule_y + 12), "One day's world news, summed up in a single image",
           font=f_sub, fill=GREY, anchor="ma")

    # ---- lead story: Spain votes today ----
    ly0, ly1 = 206, 372
    d.rounded_rectangle([M, ly0, W - M, ly1], radius=10, fill=NAVY)
    f_chip = font(SANS_B, 20)
    f_lead_b = font(SANS, 23)
    d.rounded_rectangle([M + 20, ly0 + 16, M + 300, ly0 + 48], radius=6, fill=RED)
    d.text((M + 160, ly0 + 32), "SPAIN  ·  PP WINS", font=f_chip,
           fill=(255, 255, 255), anchor="mm")
    lead_head = "PP WINS SPAIN AS SÁNCHEZ CONCEDES"
    # Shrink to fit before the ballot icon (icon starts at W-M-112).
    f_lead_h = fit_font(d, SERIF_B, 38, lead_head, W - M - 112 - 12 - (M + 20))
    d.text((M + 20, ly0 + 58), lead_head,
           font=f_lead_h, fill=(255, 255, 255))
    body = ("PP wins 133 seats, PSOE 115, Vox 52. Right bloc 187 of 350 — "
            "above the 176 majority. Feijóo to be PM.")
    y = ly0 + 106
    for line in wrap(d, body, f_lead_b, W - 2 * M - 140):
        d.text((M + 20, y), line, font=f_lead_b, fill=(225, 228, 235))
        y += 30
    draw_icon(d, "ballot", W - M - 112, ly0 + 66, 84, (232, 185, 60))

    # ---- story grid: 2 columns x 3 rows ----
    stories = [
        ("TAIWAN", "KMT wins local elections; nuclear vote passes",
         "KMT takes 11 of 22 mayor and county posts; nuclear vote passes, 62% yes.",
         "flag", (0, 90, 160)),
        ("STRAIT OF HORMUZ", "Two more tankers hit mines and burn",
         "Two tankers hit mines near Khasab; Iran says the strait “remains closed”.",
         "ship", (178, 34, 34)),
        ("AFGHANISTAN", "Blast by a school kills 10, wounds 110",
         "Depot blast in Kunar kills 10, wounds 110 — most of them children.",
         "school", (120, 72, 20)),
        ("CALIFORNIA", "Magnitude 5.0 quake shakes Los Angeles",
         "Strongest since 2014; 40+ aftershocks; LAX flights briefly disrupted.",
         "quake", (46, 110, 160)),
        ("ISRAEL", "Netanyahu offers a unity deal to his rival",
         "PM says ex-general Eisenkot could serve first in a rotation; talks due today.",
         "columns", (90, 60, 120)),
        ("DAVIS CUP", "Alcaraz sends Spain into the final",
         "Spain beat Great Britain 2–0 in Bologna; Jodar and Alcaraz win "
         "in straight sets.",
         "trophy", (34, 120, 60)),
    ]
    gx0, gy0 = M, 388
    cw, ch, gap = (W - 2 * M - 16) // 2, 182, 16
    f_tag = font(SANS_B, 19)
    f_head = font(SANS_B, 27)
    f_body = font(SANS, 21)
    for i, (tag, head, body, icon, color) in enumerate(stories):
        x0 = gx0 + (i % 2) * (cw + gap)
        y0 = gy0 + (i // 2) * (ch + gap)
        d.rounded_rectangle([x0, y0, x0 + cw, y0 + ch], radius=10, fill=CARD)
        d.rounded_rectangle([x0, y0, x0 + cw, y0 + 8], radius=4, fill=color)
        d.line([(x0, y0 + ch - 1), (x0 + cw, y0 + ch - 1)], fill=LINE, width=1)
        d.text((x0 + 18, y0 + 20), tag, font=f_tag, fill=color)
        draw_icon(d, icon, x0 + cw - 52, y0 + 14, 34, color)
        y = y0 + 50
        for line in wrap(d, head, f_head, cw - 36)[:2]:
            d.text((x0 + 18, y), line, font=f_head, fill=INK)
            y += 33
        y += 2
        for line in wrap(d, body, f_body, cw - 36)[:2]:
            d.text((x0 + 18, y), line, font=f_body, fill=(60, 58, 52))
            y += 27

    # ---- footer ----
    f_foot = font(SANS, 18)
    d.line([(M, 978), (W - M, 978)], fill=LINE, width=2)
    d.text((W // 2, 992),
           "All stories as reported on Sunday 29 November 2026",
           font=f_foot, fill=GREY, anchor="ma")

    img.save("entry.png", "PNG", optimize=True)


if __name__ == "__main__":
    main()
