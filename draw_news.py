#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news summary image (1024x1024 PNG).

Every fact on the image was verified on 30 Nov 2026 from Reuters, Anadolu
(AA), SCMP and OneTurn's day page for 29 Nov 2026 -- see SOURCES.md.
The program runs offline with only Pillow and the DejaVu fonts that ship
with the system; it writes entry.png next to this file.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
NAVY = (18, 35, 63)
NAVY2 = (24, 48, 84)
GOLD = (201, 162, 39)
RED = (178, 44, 36)
INK = (26, 26, 26)
MUTED = (84, 84, 84)
WHITE = (255, 255, 255)
PANEL = (255, 255, 255)
TINT_RED = (246, 226, 222)
TINT_BLUE = (224, 234, 245)
TINT_SAND = (240, 231, 205)
TINT_GREEN = (226, 238, 226)

F = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(F + name, size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)   # noqa: E731
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)     # noqa: E731
SANS = lambda s: font("DejaVuSans.ttf", s)            # noqa: E731


def wrap(draw, text, fnt, width):
    """Greedy word wrap measured in pixels."""
    lines, line = [], ""
    for word in text.split(" "):
        trial = (line + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            line = trial
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def text_block(draw, x, y, lines, fnt, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, label, color):
    draw.text((x, y), label, font=SANS_B(19), fill=color)
    return y + 26


def panel(draw, box, fill=PANEL, outline=(200, 196, 182)):
    draw.rounded_rectangle(box, radius=10, fill=fill, outline=outline, width=2)

# ---- pictograms (flat vector-style drawings, no photos) ----

def ballot_box(d, cx, cy, s):
    # ballot box with a paper going in and a tick
    d.rounded_rectangle([cx - 0.55 * s, cy - 0.1 * s, cx + 0.55 * s, cy + 0.55 * s],
                        radius=8, fill=RED, outline=NAVY, width=3)
    d.rectangle([cx - 0.35 * s, cy - 0.08 * s, cx + 0.35 * s, cy + 0.02 * s], fill=NAVY)
    d.polygon([(cx - 0.18 * s, cy - 0.62 * s), (cx + 0.28 * s, cy - 0.55 * s),
               (cx + 0.12 * s, cy - 0.05 * s), (cx - 0.30 * s, cy - 0.12 * s)],
              fill=WHITE, outline=NAVY)
    d.line([(cx - 0.38 * s, cy + 0.28 * s), (cx - 0.12 * s, cy + 0.42 * s),
            (cx + 0.38 * s, cy + 0.02 * s)], fill=WHITE, width=7, joint="curve")


def shield_missile(d, cx, cy, s):
    d.polygon([(cx, cy - 0.6 * s), (cx + 0.5 * s, cy - 0.4 * s), (cx + 0.5 * s, cy + 0.05 * s),
               (cx, cy + 0.6 * s), (cx - 0.5 * s, cy + 0.05 * s), (cx - 0.5 * s, cy - 0.4 * s)],
              fill=(43, 94, 150), outline=NAVY, width=3)
    d.polygon([(cx - 0.10 * s, cy - 0.35 * s), (cx + 0.10 * s, cy - 0.35 * s),
               (cx + 0.16 * s, cy + 0.15 * s), (cx - 0.16 * s, cy + 0.15 * s)],
              fill=WHITE)
    d.polygon([(cx, cy - 0.52 * s), (cx + 0.10 * s, cy - 0.32 * s), (cx - 0.10 * s, cy - 0.32 * s)],
              fill=GOLD)
    d.polygon([(cx - 0.16 * s, cy + 0.15 * s), (cx - 0.30 * s, cy + 0.35 * s),
               (cx - 0.10 * s, cy + 0.28 * s)], fill=GOLD)
    d.polygon([(cx + 0.16 * s, cy + 0.15 * s), (cx + 0.30 * s, cy + 0.35 * s),
               (cx + 0.10 * s, cy + 0.28 * s)], fill=GOLD)


def tanker_mine(d, cx, cy, s):
    # sea, tanker hull, containers, spiked mine, flame
    d.rectangle([cx - 0.65 * s, cy + 0.30 * s, cx + 0.65 * s, cy + 0.38 * s], fill=(43, 94, 150))
    d.polygon([(cx - 0.55 * s, cy + 0.05 * s), (cx + 0.55 * s, cy + 0.05 * s),
               (cx + 0.42 * s, cy + 0.32 * s), (cx - 0.42 * s, cy + 0.32 * s)],
              fill=(120, 72, 48), outline=NAVY, width=3)
    d.rectangle([cx - 0.42 * s, cy - 0.22 * s, cx - 0.12 * s, cy + 0.05 * s], fill=GOLD, outline=NAVY, width=2)
    d.rectangle([cx - 0.05 * s, cy - 0.22 * s, cx + 0.25 * s, cy + 0.05 * s], fill=RED, outline=NAVY, width=2)
    d.rectangle([cx + 0.32 * s, cy - 0.22 * s, cx + 0.50 * s, cy + 0.05 * s], fill=WHITE, outline=NAVY, width=2)
    # mine: spiked circle, top right
    mx, my, r = cx + 0.42 * s, cy - 0.48 * s, 0.13 * s
    for ang in range(0, 360, 45):
        import math
        x1 = mx + r * 0.9 * math.cos(math.radians(ang))
        y1 = my + r * 0.9 * math.sin(math.radians(ang))
        x2 = mx + r * 1.7 * math.cos(math.radians(ang))
        y2 = my + r * 1.7 * math.sin(math.radians(ang))
        d.line([(x1, y1), (x2, y2)], fill=NAVY, width=4)
    d.ellipse([mx - r, my - r, mx + r, my + r], fill=NAVY)
    # flame above a container
    fx = cx - 0.28 * s
    d.polygon([(fx, cy - 0.55 * s), (fx + 0.14 * s, cy - 0.28 * s),
               (fx + 0.05 * s, cy - 0.28 * s), (fx - 0.05 * s, cy - 0.28 * s),
               (fx - 0.14 * s, cy - 0.28 * s)], fill=(232, 126, 32))


def drone(d, cx, cy, s):
    import math
    for dx, dy in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
        px, py = cx + dx * 0.42 * s, cy + dy * 0.30 * s
        d.line([(cx, cy), (px, py)], fill=NAVY, width=6)
        d.ellipse([px - 0.22 * s, py - 0.09 * s, px + 0.22 * s, py + 0.09 * s],
                  outline=NAVY, width=4)
        d.ellipse([px - 0.05 * s, py - 0.05 * s, px + 0.05 * s, py + 0.05 * s], fill=RED)
    d.ellipse([cx - 0.20 * s, cy - 0.16 * s, cx + 0.20 * s, cy + 0.16 * s],
              fill=NAVY, outline=NAVY)
    d.ellipse([cx - 0.08 * s, cy - 0.06 * s, cx + 0.08 * s, cy + 0.06 * s], fill=GOLD)


def globe(d, cx, cy, s):
    import math
    d.ellipse([cx - 0.5 * s, cy - 0.5 * s, cx + 0.5 * s, cy + 0.5 * s],
              fill=(43, 94, 150), outline=NAVY, width=3)
    d.ellipse([cx - 0.5 * s, cy - 0.5 * s, cx + 0.5 * s, cy + 0.5 * s], outline=WHITE, width=2)
    d.arc([cx - 0.5 * s, cy - 0.5 * s, cx + 0.5 * s, cy + 0.5 * s], 0, 360, fill=WHITE, width=2)
    d.line([(cx - 0.5 * s, cy), (cx + 0.5 * s, cy)], fill=WHITE, width=2)
    d.ellipse([cx - 0.22 * s, cy - 0.5 * s, cx + 0.22 * s, cy + 0.5 * s], outline=WHITE, width=2)
    # small plane / arrow crossing
    d.polygon([(cx - 0.62 * s, cy - 0.28 * s), (cx - 0.30 * s, cy - 0.28 * s),
               (cx - 0.30 * s, cy - 0.18 * s), (cx - 0.62 * s, cy - 0.18 * s)],
              fill=GOLD)


def rocket(d, cx, cy, s):
    d.polygon([(cx, cy - 0.60 * s), (cx + 0.18 * s, cy - 0.25 * s), (cx + 0.18 * s, cy + 0.25 * s),
               (cx, cy + 0.45 * s), (cx - 0.18 * s, cy + 0.25 * s), (cx - 0.18 * s, cy - 0.25 * s)],
              fill=WHITE, outline=NAVY, width=3)
    d.ellipse([cx - 0.08 * s, cy - 0.18 * s, cx + 0.08 * s, cy - 0.02 * s],
              fill=(43, 94, 150), outline=NAVY, width=2)
    d.polygon([(cx - 0.18 * s, cy + 0.10 * s), (cx - 0.38 * s, cy + 0.42 * s),
               (cx - 0.18 * s, cy + 0.32 * s)], fill=RED)
    d.polygon([(cx + 0.18 * s, cy + 0.10 * s), (cx + 0.38 * s, cy + 0.42 * s),
               (cx + 0.18 * s, cy + 0.32 * s)], fill=RED)
    d.polygon([(cx - 0.10 * s, cy + 0.45 * s), (cx + 0.10 * s, cy + 0.45 * s),
               (cx, cy + 0.68 * s)], fill=(232, 126, 32))
    for sx, sy in [(-0.55, -0.45), (0.58, -0.30), (-0.62, 0.30), (0.60, 0.45)]:
        d.ellipse([cx + sx * s - 3, cy + sy * s - 3, cx + sx * s + 3, cy + sy * s + 3], fill=GOLD)



# ---- composition ----

def story_panel(d, box, icon_fn, tint, kicker_label, kicker_color,
                 headline, deck, icon_cx=None):
    """A panel with a small icon on the left and text on the right."""
    panel(d, box, fill=tint)
    x0, y0, x1, y1 = box
    cx = x0 + 66
    cy = (y0 + y1) // 2
    icon_fn(d, cx, cy, 52)
    tx = x0 + 128
    tw = x1 - tx - 18
    y = y0 + 12
    y = kicker(d, tx, y, kicker_label, kicker_color)
    y = text_block(d, tx, y + 2,
                   wrap(d, headline, SANS_B(23), tw), SANS_B(23), INK, 29)
    text_block(d, tx, y + 4,
               wrap(d, deck, SANS(18), tw), SANS(18), MUTED, 22)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead: the day, named in full
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.text((W // 2, 18), "THE WORLD IN ONE DAY", font=SERIF_B(50),
           fill=WHITE, anchor="ma")
    d.line([(120, 94), (W - 120, 94)], fill=GOLD, width=3)
    d.text((W // 2, 106), "SUNDAY  •  29 NOVEMBER 2026  •  WORLD NEWS IN ONE IMAGE",
           font=SANS_B(24), fill=(232, 201, 90), anchor="ma")

    # Lead story: Spain
    panel(d, [24, 164, 1000, 344], fill=TINT_RED)
    ballot_box(d, 148, 254, 96)
    x = 296
    y = kicker(d, x, 180, "SPAIN  —  ELECTION", RED)
    y = text_block(d, x, y, wrap(d, "Spain swings right: PP and Vox win a majority",
                                 SANS_B(31), 664), SANS_B(31), INK, 38)
    text_block(d, x, y + 6, wrap(d, "Sánchez concedes after eight years in office. "
                                 "PP 134 seats, Vox 53 — 187 of 350.",
                                 SANS(21), 664), SANS(21), MUTED, 27)

    # 2x2 grid: Gulf, Hormuz, Ukraine, UN
    story_panel(d, [24, 360, 496, 548], shield_missile, TINT_BLUE,
                "GULF  —  MISSILES & TROOPS", (43, 94, 150),
                "Saudi stops 3 Houthi missiles",
                "Pakistan sends troops to back Riyadh after the intercepts.")
    story_panel(d, [528, 360, 1000, 548], tanker_mine, TINT_SAND,
                "STRAIT OF HORMUZ  —  MINES", (120, 72, 48),
                "Two tankers hit mines in the Strait of Hormuz",
                "An oil tanker catches fire as the US blockade of Iran goes on.")
    story_panel(d, [24, 564, 496, 752], drone, PANEL,
                "UKRAINE  —  DRONES", RED,
                "Russia says 1,246 drones downed",
                "Strikes kill at least 10 in Zaporizhzhia, Odesa, Kharkiv.")
    story_panel(d, [528, 564, 1000, 752], globe, TINT_GREEN,
                "UNITED NATIONS  —  MEXICO", (34, 102, 62),
                "Albanese reaches Mexico after entry ban",
                "Costa Rica denied entry to the UN rapporteur on Palestine.")

    # Space, wide
    panel(d, [24, 768, 1000, 872], fill=TINT_BLUE)
    rocket(d, 108, 820, 60)
    x = 208
    y = kicker(d, x, 780, "SPACE  —  SHENZHOU-23", (43, 94, 150))
    text_block(d, x, y, wrap(d, "China's Shenzhou-23 undocks, with a Pakistani astronaut "
                             "aboard, and heads home.",
                             SANS_B(25), 762), SANS_B(25), INK, 31)

    # Peru strip
    panel(d, [24, 888, 1000, 952], fill=PANEL)
    pre = "PERU —  "
    d.text((44, 910), pre, font=SANS_B(20), fill=RED)
    d.text((44 + d.textlength(pre, font=SANS_B(20)), 910),
           "8 killed in an army helicopter crash in the VRAEM; pilot sole survivor.",
           font=SANS(20), fill=INK)

    # Footer: sport + sources
    d.line([(24, 966), (1000, 966)], fill=(200, 196, 182), width=2)
    d.text((24, 976), "SPORT: Real Madrid stunned 2–1 by Alavés  •  Russell on pole "
           "in Qatar  •  Márquez ends MotoGP career 2nd",
           font=SANS(17), fill=INK)
    d.text((24, 1000), "Sources: Reuters, Anadolu, SCMP — events of 29 November 2026.",
           font=SANS(16), fill=MUTED)

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
