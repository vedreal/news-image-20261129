#!/usr/bin/env python3
"""News image: one page summing up the world news of Sunday 29 November 2026.

Draws a newspaper-style front page with PIL only. No network, fully
deterministic: fixed layout, fixed text, fixed colours, no timestamps and
no randomness, so repeated runs write byte-identical PNGs.

Usage: python3 main.py   (writes /output/entry.png, or $MAKEFUN_OUTPUT_DIR)
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
PATH = os.path.join(OUT, "entry.png")

PAPER = (247, 241, 227)      # cream newsprint
INK = (26, 26, 46)           # near-black navy ink
RED = (176, 30, 40)          # accent red
BLUE = (31, 68, 120)         # deep blue
GOLD = (184, 134, 11)        # muted gold
GREY = (90, 86, 78)
LIGHT = (232, 224, 205)
WHITE = (255, 255, 255)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap, returns list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, color=INK):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def headline(draw, x, y, text, fnt, max_w, leading, color=INK):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def rule(draw, x0, y, x1, width=2, color=INK, y1=None):
    if y1 is None:
        draw.line([(x0, y), (x1, y)], fill=color, width=width)
    else:
        draw.line([(x0, y), (x0, y1)], fill=color, width=width)


def kicker(draw, x, y, text, color=RED):
    f = font(SANS_B, 16)
    draw.text((x, y), text.upper(), font=f, fill=color)
    return y + 23


# ---------- small drawn illustrations (all shapes, no photos) ----------

def draw_ballot(draw, x, y, s=56):
    """Ballot box with a ticked paper slip."""
    draw.rectangle([x, y + s * 0.30, x + s, y + s * 0.92], fill=BLUE, outline=INK, width=3)
    draw.rectangle([x + s * 0.30, y + s * 0.30, x + s * 0.70, y + s * 0.42], fill=PAPER)
    draw.rectangle([x + s * 0.18, y - s * 0.05, x + s * 0.62, y + s * 0.34],
                   fill=WHITE, outline=INK, width=2)
    draw.line([(x + s * 0.26, y + s * 0.14), (x + s * 0.36, y + s * 0.26),
               (x + s * 0.56, y + s * 0.02)], fill=RED, width=4)


def draw_parliament(draw, x, y, w=150, h=52):
    """Two equal bars: a 65-65 tied parliament."""
    half = w // 2
    draw.rectangle([x, y, x + half - 3, y + h], fill=BLUE, outline=INK, width=2)
    draw.rectangle([x + half + 3, y, x + w, y + h], fill=RED, outline=INK, width=2)
    f = font(SANS_B, 20)
    draw.text((x + half // 2 - 12, y + h // 2 - 12), "65", font=f, fill=WHITE)
    draw.text((x + half + half // 2 - 12, y + h // 2 - 12), "65", font=f, fill=WHITE)


def draw_drone(draw, x, y, s=44):
    """Simple quadcopter drone silhouette."""
    cx, cy = x + s // 2, y + s // 2
    draw.line([(x + 6, y + 6), (cx, cy)], fill=INK, width=3)
    draw.line([(x + s - 6, y + 6), (cx, cy)], fill=INK, width=3)
    draw.line([(x + 6, y + s - 6), (cx, cy)], fill=INK, width=3)
    draw.line([(x + s - 6, y + s - 6), (cx, cy)], fill=INK, width=3)
    for px, py in [(x + 6, y + 6), (x + s - 6, y + 6), (x + 6, y + s - 6), (x + s - 6, y + s - 6)]:
        draw.ellipse([px - 7, py - 3, px + 7, py + 3], fill=GREY, outline=INK, width=2)
    draw.ellipse([cx - 10, cy - 7, cx + 10, cy + 7], fill=RED, outline=INK, width=2)


def draw_school(draw, x, y, s=44):
    """Schoolhouse with a flag."""
    draw.rectangle([x + 4, y + s * 0.42, x + s - 4, y + s * 0.92], fill=LIGHT,
                   outline=INK, width=3)
    draw.polygon([(x, y + s * 0.44), (x + s // 2, y + s * 0.10),
                  (x + s, y + s * 0.44)], fill=RED, outline=INK, width=2)
    draw.line([(x + s // 2, y + s * 0.10), (x + s // 2, y - 2)], fill=INK, width=3)
    draw.polygon([(x + s // 2, y - 2), (x + s // 2 + 12, y + 3),
                  (x + s // 2, y + 8)], fill=GOLD, outline=INK, width=2)
    draw.rectangle([x + s // 2 - 6, y + s * 0.62, x + s // 2 + 6, y + s * 0.92],
                   fill=BLUE, outline=INK, width=2)


def draw_cloud(draw, x, y, s=44):
    """Cloud with a warning bolt: a breached cloud platform."""
    draw.ellipse([x + 3, y + 12, x + 23, y + 30], fill=BLUE, outline=INK, width=2)
    draw.ellipse([x + 14, y + 5, x + 36, y + 27], fill=BLUE, outline=INK, width=2)
    draw.ellipse([x + 28, y + 12, x + s - 1, y + 30], fill=BLUE, outline=INK, width=2)
    draw.rectangle([x + 4, y + 24, x + s - 3, y + 31], fill=BLUE, outline=INK, width=2)
    draw.polygon([(x + 24, y + 30), (x + 18, y + 42), (x + 24, y + 42),
                  (x + 19, y + s - 1), (x + 31, y + 38), (x + 25, y + 38),
                  (x + 31, y + 30)], fill=GOLD, outline=INK, width=2)


def draw_handshake(draw, x, y, s=44):
    """Two clasped hands, abstracted: unity-government talks."""
    draw.ellipse([x + 2, y + 12, x + s // 2 + 4, y + s - 8], fill=BLUE, outline=INK, width=2)
    draw.ellipse([x + s // 2 - 4, y + 12, x + s - 2, y + s - 8], fill=RED, outline=INK, width=2)
    draw.line([(x + s // 2 - 8, y + 14), (x + s // 2 + 8, y + 14)], fill=WHITE, width=3)
    draw.line([(x + s // 2 - 8, y + 24), (x + s // 2 + 8, y + 24)], fill=WHITE, width=3)
    draw.line([(x + s // 2 - 8, y + 34), (x + s // 2 + 8, y + 34)], fill=WHITE, width=3)


def draw_tennis(draw, x, y, s=52):
    """Tennis ball."""
    draw.ellipse([x, y, x + s, y + s], fill=(196, 214, 74), outline=INK, width=3)
    draw.arc([x - 6, y + 6, x + s // 2 + 4, y + s - 6], 300, 60, fill=WHITE, width=4)
    draw.arc([x + s // 2 - 4, y + 6, x + s + 6, y + s - 6], 120, 240, fill=WHITE, width=4)


def draw_globe(draw, x, y, r=28):
    """Small globe: circle, meridians, latitude lines."""
    draw.ellipse([x - r, y - r, x + r, y + r], fill=(173, 216, 230), outline=INK, width=3)
    draw.ellipse([x - r // 2, y - r, x + r // 2, y + r], outline=INK, width=2)
    draw.line([(x - r, y), (x + r, y)], fill=INK, width=2)
    draw.arc([x - r, y - r // 2, x + r, y + r // 2], 0, 360, fill=INK, width=2)
    draw.ellipse([x - 11, y - 16, x + 2, y - 3], fill=(74, 160, 90), outline=INK, width=1)
    draw.ellipse([x - 2, y + 5, x + 14, y + 18], fill=(74, 160, 90), outline=INK, width=1)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 30                      # margin
    R = W - M                   # right edge

    # ---------------- masthead: y 20-128 ----------------
    draw_globe(d, M + 32, 58, 28)
    d.text((M + 72, 28), "THE WORLD IN ONE PAGE", font=font(SERIF, 50), fill=INK)
    d.text((M + 74, 88), "SUNDAY  29  NOVEMBER  2026", font=font(SANS_B, 21), fill=RED)
    d.text((R - 200, 90), "ONE DAY  •  ONE IMAGE", font=font(SANS_B, 15), fill=GREY)
    rule(d, M, 122, R, 4)
    rule(d, M, 128, R, 1)

    # ---------------- top band: y 146-556 ----------------
    # Lead story (left, width 600)
    lx, lw = M, 600
    y = 146
    y = kicker(d, lx, y, "Taiwan  •  Elections & referendum")
    y = headline(d, lx, y, "TAIWAN VOTES FOR NUCLEAR POWER",
                 font(SERIF, 38), lw, 44)
    y += 6
    y = headline(d, lx, y, "Opposition KMT keeps the lead in local polls as voters back a return to nuclear energy",
                 font(SERIF_R, 21), lw, 27)
    y += 8
    y = para(d, lx, y,
             "The opposition Kuomintang won 11 of 22 mayor and county posts, against 10 for "
             "the ruling DPP and one independent, as counting finished overnight. In the same "
             "day's referendum, 7.43 million voters said yes to using nuclear power and scrapping "
             "the 'nuclear-free homeland' policy, against 4.56 million no votes: 62 percent in favour. "
             "Taipei re-elected Mayor Chiang Wan-an; the DPP flipped Taichung.",
             font(SANS, 17), lw, 23)
    y += 10
    # seat bar: KMT 11 / DPP 10 / IND 1, labels inside the wide segments
    bx, bw, bh = lx, lw, 24
    segs = [(11, BLUE, "KMT 11"), (10, RED, "DPP 10"), (1, GOLD, "")]
    cx = bx
    for n, col, lab in segs:
        wseg = int(bw * n / 22)
        d.rectangle([cx, y, cx + wseg - 2, y + bh], fill=col, outline=INK, width=1)
        if lab:
            d.text((cx + 8, y + 3), lab, font=font(SANS_B, 14), fill=WHITE)
        cx += wseg
    y += bh + 6
    d.text((lx, y), "Mayor and county posts, all 22 decided:  KMT 11  •  DPP 10  •  Independent 1",
           font=font(SANS, 15), fill=GREY)
    y += 24
    # referendum yes/no bar
    d.text((lx, y), "REFERENDUM No. 22", font=font(SANS_B, 15), fill=INK)
    d.rectangle([lx, y + 20, lx + 380, y + 44], fill=RED, outline=INK, width=2)
    d.rectangle([lx + 236, y + 20, lx + 380, y + 44], fill=GREY, outline=INK, width=2)
    d.text((lx + 8, y + 24), "YES 62%", font=font(SANS_B, 14), fill=WHITE)
    d.text((lx + 244, y + 24), "NO 38%", font=font(SANS_B, 13), fill=WHITE)
    d.text((lx + 396, y + 22), "7.43m yes  •  4.56m no", font=font(SANS, 15), fill=GREY)

    # Right column (x 660-994, width 334)
    rx0 = M + 630
    rw = R - rx0
    rule(d, rx0 - 15, 146, rx0 - 15, 1, GREY, 556)
    y = 146
    y = kicker(d, rx0, y, "Spain  •  Election day")
    y = headline(d, rx0, y, "SPAIN GOES TO THE POLLS",
                 font(SERIF, 26), rw, 31)
    y += 4
    draw_ballot(d, rx0, y + 2, 54)
    y = para(d, rx0 + 66, y,
             "Snap general election today: 38.7m voters, 350 seats, 176 for a majority. "
             "Sanchez's eight years in power at stake.",
             font(SANS, 16), rw - 66, 21)
    y += 12
    rule(d, rx0, y, R, 1, GREY)
    y += 12
    y = kicker(d, rx0, y, "New Zealand  •  Deadlock")
    y = headline(d, rx0, y, "WELLINGTON DEADLOCKED",
                 font(SERIF, 26), rw, 31)
    y += 4
    draw_parliament(d, rx0 + 6, y + 2, 150, 50)
    y += 62
    y = para(d, rx0, y,
             "The final count ties parliament 65-65. The seven-seat Opportunity Party, "
             "led by Qiulae Wong, holds the balance of power.",
             font(SANS, 16), rw, 21)

    # ---------------- middle row: y 574-792, four columns ----------------
    rule(d, M, 570, R, 3)
    rule(d, M, 576, R, 1)
    colw = (R - M - 3 * 18) // 4
    cols = [
        ("Kuwait  •  Gulf", "TWO ITALIANS KILLED IN KUWAIT",
         "Two Italian technicians killed by drone debris; a Kuwaiti and a Pakistani are wounded.",
         draw_drone),
        ("Afghanistan  •  Kunar", "SCHOOL BLAST KILLS 10, WOUNDS 110",
         "Blast beside a school in Asadabad kills 10 and wounds 110, most of them children.",
         draw_school),
        ("United States  •  Cyber", "HACKERS BREACH U.S. AIR FORCE CLOUD",
         "Hackers got into Cloud One, the Air Force cloud platform, Reuters reported on Friday.",
         draw_cloud),
        ("Israel  •  Unity talks", "NETANYAHU OFFERS RIVAL THE TOP JOB",
         "Netanyahu offers rival Eisenkot the premiership first in a unity-government deal.",
         draw_handshake),
    ]
    top = 590
    for i, (kick, head, body, icon) in enumerate(cols):
        x = M + i * (colw + 18)
        y = top
        y = kicker(d, x, y, kick)
        y = headline(d, x, y, head, font(SERIF, 21), colw, 26)
        y += 6
        icon(d, x, y, 44)
        y += 50
        y = para(d, x, y, body, font(SANS, 14), colw, 19)
        if i < 3:
            rule(d, x + colw + 9, top, x + colw + 9, 1, GREY, 786)

    # ---------------- sport strip: y 808-952 ----------------
    rule(d, M, 808, R, 3)
    y = 824
    draw_tennis(d, M + 2, y + 2, 50)
    d.text((M + 68, y), "SPORT", font=font(SANS_B, 16), fill=RED)
    y = headline(d, M + 68, y + 22,
                 "ALCARAZ SENDS SPAIN INTO THE DAVIS CUP FINAL",
                 font(SERIF, 26), R - M - 68, 31)
    y += 6
    y = para(d, M + 68, y,
             "Spain beat Great Britain 2-0 in Bologna on Saturday: Carlos Alcaraz won 6-2, 6-1. "
             "Also in brief: a 5.0-magnitude quake rattles the Los Angeles area; the 100th Macy's "
             "Thanksgiving parade steps off a day late after the storm; Saudi Arabia intercepts "
             "missiles as Houthi rebels claim attacks on Riyadh airport and energy sites.",
             font(SANS, 16), R - M - 68, 21)

    # ---------------- footer: y 962-1010 ----------------
    rule(d, M, 960, R, 2)
    d.text((M, 970),
           "Sources: Taiwan Central Election Commission; Reuters; The Hindu; Wall Street Journal; BBC; New York Times.",
           font=font(SANS, 13), fill=GREY)
    d.text((M, 990),
           "Drawn in code. Every figure as reported on 29 November 2026.",
           font=font(SANS, 13), fill=GREY)
    d.text((R - 150, 990), "29 NOV 2026", font=font(SANS_B, 13), fill=RED)

    os.makedirs(OUT, exist_ok=True)
    img.save(PATH, format="PNG", optimize=True)
    print("wrote", PATH)


if __name__ == "__main__":
    main()
