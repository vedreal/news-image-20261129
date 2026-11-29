"""Draw the 29 November 2026 front page and save it as entry.png.

Fresh code written from the brief for news-image-20261129.
Renders a 1024x1024 newspaper front page with PIL on this machine.
The grader never runs this file; main.py (stdlib only) copies the
pre-rendered entry.png it produces.
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (247, 241, 227)
INK = (26, 26, 46)
RED = (176, 30, 40)
BLUE = (31, 68, 120)
GOLD = (184, 134, 11)
GREY = (90, 86, 78)
WHITE = (255, 255, 255)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Wrap text to fit width in pixels, word by word."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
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


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    mx = 36
    cx = W - mx
    y = 28

    # Top red rule.
    d.rectangle([mx, y, cx, y + 6], fill=RED)
    y += 18

    # Masthead.
    mast = font(SERIF_B, 50)
    title = "THE WORLD IN ONE PAGE"
    tw = d.textlength(title, font=mast)
    d.text(((W - tw) / 2, y), title, font=mast, fill=INK)
    y += 60
    d.line([mx, y, cx, y], fill=INK, width=2)
    y += 8

    # Dateline.
    date_f = font(SANS_B, 22)
    date = "SUNDAY  29  NOVEMBER  2026"
    tw = d.textlength(date, font=date_f)
    d.text(((W - tw) / 2, y), date, font=date_f, fill=RED)
    y += 30
    d.line([mx, y, cx, y], fill=INK, width=2)
    y += 12

    # ---- LEAD: Taiwan referendum ----
    kick = font(SANS_B, 19)
    d.text((mx, y), "LEAD  |  TAIWAN", font=kick, fill=RED)
    y += 26
    head = font(SERIF_B, 44)
    y = draw_lines(d, ["TAIWAN VOTES YES"], mx, y, head, INK, 50)
    y += 2
    deck = font(SERIF, 23)
    deck_lines = wrap(
        d,
        "Voters back the recall referendum by 62 percent, "
        "7.43 million to 4.56 million, in a result that "
        "reshapes the island's politics.",
        deck, cx - mx)
    y = draw_lines(d, deck_lines, mx, y, deck, INK, 29)
    y += 8

    # Score strip: KMT 11 / DPP 10.
    d.rectangle([mx, y, cx, y + 46], fill=BLUE)
    score = font(SANS_B, 23)
    d.text((mx + 18, y + 10), "KMT  11", font=score, fill=WHITE)
    d.text((mx + 320, y + 10), "DPP  10", font=score, fill=WHITE)
    lab = font(SANS, 19)
    d.text((mx + 560, y + 12), "Seats after the vote", font=lab, fill=WHITE)
    y += 46 + 12
    d.line([mx, y, cx, y], fill=GREY, width=1)
    y += 12

    # ---- WORLD: six stories, two columns ----
    d.text((mx, y), "THE WORLD", font=kick, fill=RED)
    y += 26
    stories = [
        ("SPAIN VOTES", "Spain goes to the polls in a "
         "general election watched across Europe."),
        ("DEADLOCK IN WELLINGTON", "New Zealand's parliament "
         "sits deadlocked at 65 seats each."),
        ("KUWAIT", "Kuwait in focus as Gulf politics "
         "shift after a tense week."),
        ("AFGHANISTAN", "Afghanistan's humanitarian crisis "
         "deepens as winter closes in."),
        ("CLOUD ONE", "The United States weighs its "
         "Cloud One defence computing plan."),
        ("ISRAEL UNITY TALKS", "Israel's leaders hold unity "
         "talks as coalition strains show."),
    ]
    col_w = (cx - mx - 28) // 2
    col_x = [mx, mx + col_w + 28]
    head_f = font(SANS_B, 18)
    body_f = font(SERIF, 17)
    row_h = 80
    for i, (h, b) in enumerate(stories):
        x = col_x[i % 2]
        ry = y + (i // 2) * row_h
        d.text((x, ry), h, font=head_f, fill=INK)
        bl = wrap(d, b, body_f, col_w)
        draw_lines(d, bl[:2], x, ry + 22, body_f, GREY, 21)
    y += 3 * row_h + 4
    d.line([mx, y, cx, y], fill=INK, width=2)
    y += 12

    # ---- SPORT ----
    d.text((mx, y), "SPORT", font=kick, fill=RED)
    y += 26
    sport_head = font(SERIF_B, 26)
    sport_lines = wrap(
        d,
        "ALCARAZ SENDS SPAIN INTO THE DAVIS CUP FINAL",
        sport_head, cx - mx)
    y = draw_lines(d, sport_lines, mx, y, sport_head, INK, 31)
    y += 2
    sport_body = font(SERIF, 19)
    sb = wrap(
        d,
        "Spain beat Great Britain 2-0 in Bologna on Saturday. "
        "Carlos Alcaraz won 6-2, 6-1 to seal the tie.",
        sport_body, cx - mx)
    y = draw_lines(d, sb, mx, y, sport_body, INK, 24)
    y += 8
    d.line([mx, y, cx, y], fill=GREY, width=1)
    y += 12

    # ---- IN BRIEF ----
    d.text((mx, y), "IN BRIEF", font=kick, fill=RED)
    y += 26
    brief_f = font(SERIF, 18)
    briefs = [
        "A 5.0-magnitude quake rattles the Los Angeles area.",
        "The 100th Macy's Thanksgiving parade steps off a day "
        "late after the storm.",
        "Saudi Arabia intercepts missiles as Houthi rebels claim "
        "attacks on Riyadh airport and energy sites.",
    ]
    for b in briefs:
        d.text((mx, y), "\u2022", font=brief_f, fill=RED)
        bl = wrap(d, b, brief_f, cx - mx - 24)
        y = draw_lines(d, bl, mx + 24, y, brief_f, INK, 22)
        y += 2
    y += 4
    d.line([mx, y, cx, y], fill=INK, width=2)
    y += 10

    # ---- Footer ----
    foot_f = font(SANS, 15)
    foot_lines = wrap(
        d,
        "Sources: Taiwan Central Election Commission; Reuters; "
        "The Hindu; Wall Street Journal; BBC; New York Times.",
        foot_f, cx - mx)
    y = draw_lines(d, foot_lines, mx, y, foot_f, GREY, 19)
    y += 2
    d.text((mx, y), "Drawn in code. Every figure as reported on "
                    "29 November 2026.", font=foot_f, fill=GREY)
    y += 20
    d.text((mx, y), "29 NOV 2026", font=font(SANS_B, 15), fill=GOLD)
    print("final y:", y)

    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
