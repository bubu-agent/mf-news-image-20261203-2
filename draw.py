#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news broadsheet, 1024x1024.

Fresh build for make.fun news-image-20261203. Deterministic: fixed
palette, fixed geometry, no randomness, no network, no timestamps.
Run:  python3 draw.py   -> writes entry.png next to this file.
"""

import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36

# ---- palette ---------------------------------------------------------
INK = (18, 18, 22)
PAPER = (250, 246, 236)
NAVY = (16, 34, 64)
NAVY_SOFT = (28, 52, 92)
RED = (178, 34, 34)
RED_SOFT = (205, 60, 60)
GOLD = (198, 158, 62)
SKY = (176, 208, 232)
SKY_DEEP = (120, 165, 205)
SUN = (214, 48, 36)
WALL = (196, 66, 48)
WALL_DARK = (148, 40, 30)
ROOF = (240, 178, 44)
GREY = (88, 88, 92)
RULE = (160, 150, 132)
CARD = (255, 252, 246)
STRIP = (238, 232, 216)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF = FONT_DIR + "DejaVuSerif.ttf"
SERIF_B = FONT_DIR + "DejaVuSerif-Bold.ttf"
SANS = FONT_DIR + "DejaVuSans.ttf"
SANS_B = FONT_DIR + "DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning a list of lines that fit `width` px."""
    lines = []
    for para in text.split("\n"):
        if not para:
            lines.append("")
            continue
        words = para.split()
        cur = ""
        for w in words:
            trial = (cur + " " + w).strip()
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, width, fill=INK, leading=1.28):
    lines = wrap(draw, text, fnt, width)
    lh = int(fnt.size * leading)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def flag_china(draw, x, y, w, h):
    """Five-star red flag, simplified: red field, one large gold star."""
    draw.rectangle([x, y, x + w, y + h], fill=(222, 41, 16))
    cx, cy = x + w * 0.26, y + h * 0.30
    r = w * 0.16
    pts = []
    import math
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=(255, 222, 0))
    for sx, sy in ((0.62, 0.18), (0.78, 0.34), (0.74, 0.60), (0.58, 0.62)):
        draw.ellipse([x + w * sx - 3, y + h * sy - 3,
                      x + w * sx + 3, y + h * sy + 3], fill=(255, 222, 0))


def flag_nkorea(draw, x, y, w, h):
    """North Korean flag, simplified: blue/white/red bands + red disc."""
    bw = h * 0.16
    draw.rectangle([x, y, x + w, y + h], fill=(2, 80, 160))
    draw.rectangle([x, y + bw, x + w, y + h - bw], fill=(255, 255, 255))
    draw.rectangle([x, y + bw * 1.7, x + w, y + h - bw * 1.7], fill=(222, 41, 16))
    cx, cy = x + w * 0.30, y + h / 2
    r = h * 0.30
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(222, 41, 16))
    draw.ellipse([cx - r * 0.82, cy - r * 0.82,
                  cx + r * 0.82, cy + r * 0.82], fill=(255, 255, 255))
    r2 = r * 0.60
    import math
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r2 if i % 2 == 0 else r2 * 0.42
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=(222, 41, 16))


def draw_beijing(draw, x0, y0, x1, y1):
    """Lead illustration: red sun, skyline, gate, two flags."""
    draw.rectangle([x0, y0, x1, y1], fill=SKY)
    # sun
    sun_cx, sun_cy, sun_r = x0 + (x1 - x0) * 0.50, y0 + 34, 30
    draw.ellipse([sun_cx - sun_r, sun_cy - sun_r,
                  sun_cx + sun_r, sun_cy + sun_r], fill=SUN)
    # distant skyline silhouettes
    base = y1 - 118
    towers = [(0.02, 66, 46), (0.14, 88, 60), (0.30, 58, 40),
              (0.46, 96, 66), (0.60, 70, 48), (0.82, 80, 54)]
    span = x1 - x0
    for fx, tw, th in towers:
        tx = x0 + span * fx
        draw.rectangle([tx, base - th, tx + tw, base], fill=SKY_DEEP)
    # ground
    draw.rectangle([x0, base, x1, y1], fill=(222, 214, 196))
    # gate: wall, roof, arch, doors
    gw = span * 0.62
    gx = x0 + (span - gw) / 2
    gy_top = base - 118
    draw.rectangle([gx, gy_top + 26, gx + gw, base], fill=WALL)
    draw.rectangle([gx - 10, gy_top + 26, gx + gw + 10, gy_top + 38],
                   fill=WALL_DARK)
    # tiered roof
    draw.polygon([(gx - 26, gy_top + 30), (gx + gw / 2, gy_top - 26),
                  (gx + gw + 26, gy_top + 30)], fill=ROOF)
    draw.polygon([(gx - 14, gy_top + 12), (gx + gw / 2, gy_top - 12),
                  (gx + gw + 14, gy_top + 12)], fill=(214, 150, 30))
    # central arch doorway
    aw = gw * 0.24
    ax = gx + (gw - aw) / 2
    draw.rectangle([ax, base - 62, ax + aw, base], fill=(60, 22, 18))
    draw.pieslice([ax, base - 62 - aw / 2, ax + aw, base - 62 + aw / 2],
                  180, 360, fill=(60, 22, 18))
    # small windows
    for wx in (gx + 14, gx + gw - 26):
        draw.rectangle([wx, gy_top + 52, wx + 12, gy_top + 78],
                       fill=(250, 230, 170))
    # flag poles + flags
    pole_y = gy_top - 58
    for fx, fn in ((gx + 6, "cn"), (gx + gw - 6, "nk")):
        draw.line([(fx, pole_y), (fx, gy_top + 26)], fill=(40, 40, 40), width=3)
        if fn == "cn":
            flag_china(draw, fx + 2, pole_y, 44, 29)
        else:
            flag_nkorea(draw, fx - 46, pole_y, 44, 29)
    draw.rectangle([x0, y0, x1, y1], outline=INK, width=2)


def brief_card(draw, x, y, w, h, kicker, head, body):
    draw.rectangle([x, y, x + w, y + h], fill=CARD, outline=RULE, width=1)
    draw.rectangle([x, y, x + w, y + 5], fill=RED)
    f_kick = font(SANS_B, 15)
    f_head = font(SERIF_B, 21)
    f_body = font(SANS, 16)
    draw.text((x + 12, y + 12), kicker, font=f_kick, fill=RED)
    yy = draw_wrapped(draw, x + 12, y + 36, head, f_head, w - 24, leading=1.12)
    draw_wrapped(draw, x + 12, yy + 4, body, f_body, w - 24, leading=1.22)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----------------------------------------------------
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.rectangle([0, 118, W, 124], fill=RED)
    f_title = font(SERIF_B, 62)
    f_date = font(SANS_B, 24)
    f_tag = font(SANS, 12)
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=f_title)
    d.text(((W - tw) / 2, 8), title, font=f_title, fill=(250, 246, 236))
    date = "THURSDAY, 3 DECEMBER 2026"
    dw = d.textlength(date, font=f_date)
    d.text(((W - dw) / 2, 78), date, font=f_date, fill=GOLD)
    tag = "ONE DAY  ·  ONE PAGE"
    d.text((MARGIN, 30), tag, font=f_tag, fill=(190, 200, 220))
    d.text((W - MARGIN - d.textlength("PRICE: FREE", font=f_tag), 30),
           "PRICE: FREE", font=f_tag, fill=(190, 200, 220))

    # ---- lead story --------------------------------------------------
    lx, ly = MARGIN, 142
    lw = 560
    f_kick = font(SANS_B, 18)
    f_head = font(SERIF_B, 44)
    f_dek = font(SERIF, 22)
    f_body = font(SANS, 19)
    d.text((lx, ly), "LEAD  ·  ASIA", font=f_kick, fill=RED)
    yy = draw_wrapped(d, lx, ly + 28, "KIM JONG UN\nIN BEIJING",
                      f_head, lw, leading=1.02)
    yy = draw_wrapped(d, lx, yy + 10,
                      "Xi Jinping welcomes the North Korean leader on his "
                      "first state visit to China in 15 years.",
                      f_dek, lw, leading=1.18)
    yy = draw_wrapped(d, lx, yy + 12,
                      "The two leaders pledge closer economic and diplomatic "
                      "ties, in a summit that puts Pyongyang back at the "
                      "centre of Beijing's diplomacy.",
                      f_body, lw, leading=1.30)
    d.line([(lx, yy + 14), (lx + lw, yy + 14)], fill=RULE, width=1)
    d.text((lx, yy + 24), "BEIJING  —  A handshake 15 years in the making.",
           font=font(SANS_B, 16), fill=GREY)

    # ---- lead illustration (right) -----------------------------------
    ix0, iy0 = 640, 142
    ix1, iy1 = W - MARGIN, 470
    draw_beijing(d, ix0, iy0, ix1, iy1)
    cap = "Tiananmen Square, Beijing — the summit's stage."
    d.text((ix0, iy1 + 8), cap, font=font(SANS, 14), fill=GREY)

    # ---- briefs grid -------------------------------------------------
    d.line([(MARGIN, 512), (W - MARGIN, 512)], fill=INK, width=2)
    d.text((MARGIN, 524), "AROUND THE WORLD",
           font=font(SANS_B, 20), fill=NAVY)
    d.text((W - MARGIN - d.textlength("SIX MORE STORIES", font=font(SANS, 16)), 528),
           "SIX MORE STORIES", font=font(SANS, 16), fill=GREY)

    briefs = [
        ("INDIA", "Parliament to grow to 850 seats",
         "Lok Sabha passes the bills by 363 votes; a third for women."),
        ("MAURITANIA", "At least 50 migrants dead",
         "A boat capsizes off the coast; dozens more are missing."),
        ("SPACE", "Pentagon: China tested a space weapon",
         "Washington says Beijing recently tested a weapon in space."),
        ("CALIFORNIA", "Storm floods Southern California",
         "A powerful winter storm brings flash floods and mudslides."),
        ("WASHINGTON", "Senate opens way to sue for Epstein files",
         "Senate bill lets states and victims sue for the files."),
        ("ISRAEL", "Eisenkot close to a new government",
         "Ex-military chief Gadi Eisenkot nears forming a coalition."),
    ]
    gx, gy = MARGIN, 556
    cw = (W - 2 * MARGIN - 2 * 14) // 3
    ch = 132
    for i, (kick, head, body) in enumerate(briefs):
        cx = gx + (i % 3) * (cw + 14)
        cy = gy + (i // 3) * (ch + 12)
        brief_card(d, cx, cy, cw, ch, kick, head, body)

    # ---- in-brief strip ----------------------------------------------
    sy = 556 + 2 * ch + 12 + 14
    d.line([(MARGIN, sy), (W - MARGIN, sy)], fill=INK, width=2)
    d.text((MARGIN, sy + 10), "IN BRIEF",
           font=font(SANS_B, 19), fill=RED)
    items = [
        "Michael Caine dies at 93.",
        "Tributes pour in for Warren Buffett, 96.",
        "Oxford names \u201cslopaganda\u201d Word of the Year.",
        "India\u2013New Zealand Test ends in a draw.",
        "Brent crude climbs above $96 a barrel.",
    ]
    f_item = font(SANS, 16)
    iy = sy + 38
    col_w = (W - 2 * MARGIN) // 2
    for i, it in enumerate(items):
        cx = MARGIN + (i % 2) * col_w
        cy = iy + (i // 2) * 24
        d.text((cx, cy), "\u2022  " + it, font=f_item, fill=INK)

    # ---- footer ------------------------------------------------------
    fy = H - 34
    d.line([(MARGIN, fy - 8), (W - MARGIN, fy - 8)], fill=RULE, width=1)
    f_foot = font(SANS, 14)
    d.text((MARGIN, fy), "THE WORLD TODAY  ·  THURSDAY, 3 DECEMBER 2026  ·  "
           "All stories reported on 3 December 2026.",
           font=f_foot, fill=GREY)
    d.text((W - MARGIN - d.textlength("PAGE 1 OF 1", font=f_foot), fy),
           "PAGE 1 OF 1", font=f_foot, fill=GREY)

    img.save("entry.png", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
