#!/usr/bin/env python3
"""Render the 6 December 2026 world-news image (1024x576 BREAKING NEWS broadcast).

Run locally only: python3 draw.py  ->  entry.png
main.ts never runs this file; it only copies entry.png to /output.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 576
HERE = os.path.dirname(os.path.abspath(__file__))

BG = (127, 29, 29)        # dark red
GOLD = (251, 191, 36)     # date gold
NAVY = (15, 30, 56)       # hero panel
WHITE = (255, 255, 255)
CREAM = (254, 202, 202)   # secondary sub text
SUB = (253, 230, 138)     # headline sub text
LIGHTBLUE = (147, 197, 253)
BLACK = (17, 17, 17)
FLAG_RED = (178, 34, 52)
FLAG_BLUE = (60, 59, 110)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def bold(size):
    return ImageFont.truetype(os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf"), size)


def regular(size):
    return ImageFont.truetype(os.path.join(FONT_DIR, "DejaVuSans.ttf"), size)


def draw_flag(d, x, y, w, h):
    """Stylised US flag: 13 stripes + blue canton with star dots."""
    stripe_h = h / 13.0
    for i in range(13):
        color = FLAG_RED if i % 2 == 0 else WHITE
        d.rectangle([x, y + i * stripe_h, x + w, y + (i + 1) * stripe_h], fill=color)
    canton_w, canton_h = int(w * 0.4), int(stripe_h * 7)
    d.rectangle([x, y, x + canton_w, y + canton_h], fill=FLAG_BLUE)
    rows, cols = 5, 6
    for r in range(rows):
        for c in range(cols):
            cx = x + (c + 0.5) * canton_w / cols
            cy = y + (r + 0.5) * canton_h / rows
            d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=WHITE)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # ---- Header ----
    d.text((24, 14), "BREAKING NEWS", font=bold(68), fill=WHITE)
    d.text((26, 88), "SUNDAY 6 DECEMBER 2026", font=bold(30), fill=GOLD)
    # LIVE pill, top right
    d.rounded_rectangle([872, 22, 1000, 62], radius=18, fill=WHITE)
    d.ellipse([890, 33, 908, 51], fill=(220, 38, 38))
    d.text((916, 26), "LIVE", font=bold(28), fill=(220, 38, 38))
    d.line([(24, 118), (1000, 118)], fill=WHITE, width=2)

    # ---- Hero panel ----
    d.rectangle([24, 126, 1000, 288], fill=NAVY, outline=WHITE, width=2)
    draw_flag(d, 48, 148, 250, 130)
    d.text((330, 158), "FIRST U.S. MILITARY", font=bold(38), fill=WHITE)
    d.text((330, 202), "EXECUTION IN 65 YEARS", font=bold(38), fill=WHITE)
    d.text((330, 252), "Fort Hood, Texas  •  Saturday", font=regular(19), fill=LIGHTBLUE)

    # ---- Headline ----
    d.text((24, 304), "FORT HOOD SHOOTER EXECUTED", font=bold(50), fill=WHITE)
    d.text(
        (24, 362),
        "Nidal Hasan — who killed 13 in the 2009 attack — put to death by firing squad",
        font=regular(21),
        fill=SUB,
    )

    # ---- Secondary stories: 2 columns ----
    stories = [
        (24, "CHINA TESTS SATELLITE INTERCEPT",
         "Satellite fired projectile at missile — Reuters"),
        (24, "BITCOIN FALLS BELOW $42,000",
         "First time in three years"),
        (24, "NVIDIA DELAYS QUARTERLY FILING",
         "SEC 10-Q held over control weaknesses"),
        (528, "TRUMP WARNS 300% TARIFFS",
         "Firms not building in US face levies"),
        (528, "GAMBIA VOTES",
         "Marble ballots as Barrow seeks third term"),
    ]
    rows = [400, 446, 492]
    left_i = 0
    right_i = 0
    for x, title, sub in stories:
        if x == 24:
            y = rows[left_i]
            left_i += 1
        else:
            y = rows[right_i]
            right_i += 1
        d.rectangle([x, y + 5, x + 10, y + 15], fill=GOLD)
        d.text((x + 18, y), title, font=bold(19), fill=WHITE)
        d.text((x + 18, y + 23), sub, font=regular(15), fill=CREAM)

    # ---- Ticker strip ----
    d.rectangle([0, 540, 1024, 576], fill=BLACK)
    d.text(
        (12, 543),
        "US probing F-16 friendly fire  •  TSMC breaks ground on 5th Arizona fab  •  US lost 6,000 jobs in November",
        font=regular(14),
        fill=WHITE,
    )
    d.text(
        (12, 560),
        "Russian strikes hit Kyiv and Kaniv dam — 12 killed  •  UK: 600,000+ Russian troops killed  •  RBI raises rate to 6%",
        font=regular(14),
        fill=WHITE,
    )

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG")
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
