#!/usr/bin/env python3
"""Draw the 28 November 2026 world-news front page, 1024x1024, deterministic.

No network, no external images. Every panel is drawn with Pillow shapes and
DejaVu text, so running this twice gives the same PNG bytes.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 242, 231)
INK = (22, 22, 22)
RED = (178, 28, 28)
NAVY = (28, 58, 95)
TEAL = (14, 92, 86)
GREY = (90, 86, 78)
LIGHT = (233, 226, 210)
GOLD = (196, 148, 32)
SEA = (38, 84, 124)
SKY = (214, 228, 238)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


SERIF = lambda s: font("DejaVuSerif.ttf", s)
SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)


def wrap(draw, text, fnt, width):
    """Wrap text to a pixel width, returning lines."""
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


def para(draw, x, y, width, text, fnt, fill=INK, leading=5):
    lines = wrap(draw, text, fnt, width)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + leading
    return y


def headline(draw, x, y, width, text, fnt, fill=INK, leading=2):
    lines = wrap(draw, text, fnt, width)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + leading
    return y


def kicker(draw, x, y, text, colour=RED):
    draw.text((x, y), text.upper(), font=SANS_B(13), fill=colour)
    return y + 20


def rule(draw, x, y, width, colour=INK, wdt=2):
    draw.line([(x, y), (x + width, y)], fill=colour, width=wdt)
    return y + wdt


def panel(draw, x, y, w, h, fill=(255, 255, 255), outline=INK):
    draw.rectangle([x, y, x + w, y + h], fill=fill, outline=outline, width=2)
    return x, y, w, h


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 34  # margin

    # --- masthead ---
    d.text((m, 18), "THE WORLD TODAY", font=SERIF_B(58), fill=INK)
    d.text((W - m - 218, 34), "ONE IMAGE  •  ONE DAY", font=SANS_B(14), fill=RED)
    rule(d, m, 92, W - 2 * m, INK, 4)
    d.text((m, 102), "SATURDAY  28  NOVEMBER  2026", font=SANS_B(24), fill=NAVY)
    d.text((m, 134), "The world's news of Saturday 28 November 2026 — in one picture",
           font=SERIF(16), fill=GREY)
    d.text((W - m - 150, 134), "No. 332  •  WORLD", font=SANS_B(13), fill=GREY)
    rule(d, m, 162, W - 2 * m, RED, 3)

    # --- lead story: the Gulf ---
    y = 176
    kicker(d, m, y, "Lead  •  The Gulf  •  Iran  •  Yemen  •  Saudi Arabia", RED)
    y = headline(d, m, y + 22, 620,
                 "U.S. DISABLES SHIP IN IRAN BLOCKADE AS HOUTHIS AND SAUDIS TRADE MISSILES",
                 SERIF_B(31))
    y = para(d, m, y + 6, 620,
             "The U.S. military fired on the Palau-flagged tanker Pacific Archer in the "
             "Gulf of Oman, saying it tried to run its blockade of Iranian ports. The ship "
             "lost propulsion; its crew was unhurt. Iran's rial fell to a record low.",
             SANS(15), leading=4)
    y = para(d, m, y + 4, 620,
             "Saudi Arabia said it shot down missiles aimed at Riyadh, including a cruise "
             "missile. The Houthis claimed strikes on Riyadh airport, a refinery in Jazan "
             "and two power stations, as air strikes hit Sanaa.",
             SANS(15), leading=4)

    # Lead illustration: sea, tanker, missile arcs, 300 x 210 at right
    ix, iy, iw, ih = 686, 176, 270, 214
    panel(d, ix, iy, iw, ih, fill=SKY)
    d.rectangle([ix, iy + 130, ix + iw, iy + ih], fill=SEA)
    # sun / smoke
    d.ellipse([ix + 210, iy + 12, ix + 246, iy + 48], fill=GOLD)
    d.ellipse([ix + 30, iy + 22, ix + 62, iy + 54], fill=(200, 200, 200))
    d.ellipse([ix + 48, iy + 14, ix + 80, iy + 46], fill=(210, 210, 210))
    # missile arcs
    d.arc([ix + 20, iy + 30, ix + 140, iy + 110], 200, 340, fill=RED, width=3)
    d.arc([ix + 100, iy + 36, ix + 220, iy + 116], 200, 340, fill=RED, width=3)
    d.ellipse([ix + 128, iy + 38, ix + 136, iy + 46], fill=RED)
    d.ellipse([ix + 208, iy + 44, ix + 216, iy + 52], fill=RED)
    # tanker
    d.polygon([(ix + 40, iy + 150), (ix + 230, iy + 150), (ix + 215, iy + 185),
               (ix + 55, iy + 185)], fill=(60, 60, 60))
    d.rectangle([ix + 90, iy + 118, ix + 170, iy + 150], fill=(178, 28, 28))
    d.rectangle([ix + 180, iy + 128, ix + 200, iy + 150], fill=(240, 240, 240))
    for wx in range(ix + 150, ix + 262, 26):
        d.arc([wx, iy + 188, wx + 22, iy + 200], 0, 180, fill=(255, 255, 255), width=2)
    d.text((ix + 8, iy + 192), "GULF OF OMAN", font=SANS_B(11), fill=(255, 255, 255))

    # --- middle row: two panels ---
    my = 428
    # Afghanistan + Myanmar
    panel(d, m, my, 468, 218, fill=(255, 255, 255))
    kicker(d, m + 14, my + 12, "Afghanistan  •  Myanmar", RED)
    headline(d, m + 14, my + 34, 440,
             "SCHOOL BLAST KILLS 10 CHILDREN; MYANMAR STRIKES HIT A WEDDING",
             SERIF_B(21))
    para(d, m + 14, my + 106, 440,
         "A blast beside a school in Asadabad, Kunar, killed 10 pupils and wounded "
         "about 110, most of them children. Officials blamed a mining-explosives depot.",
         SANS(14), leading=3)
    para(d, m + 14, my + 168, 440,
         "In Myanmar, air strikes killed dozens of civilians — about 20 at a wedding "
         "venue in the north-east, and more at a market in the west.",
         SANS(14), leading=3)
    # Spain + Israel
    panel(d, 522, my, 468, 218, fill=(255, 255, 255))
    kicker(d, 536, my + 12, "Spain  •  Israel", NAVY)
    headline(d, 536, my + 34, 440,
             "SPAIN VOTES ON SUNDAY AS RIGHT LEADS; NETANYAHU OFFERS RIVAL THE TOP JOB",
             SERIF_B(21))
    para(d, 536, my + 106, 440,
         "Spain holds a snap election on Sunday. Polls put the conservative PP and "
         "far-right Vox ahead of Socialist PM Pedro Sanchez, in office since 2018.",
         SANS(14), leading=3)
    para(d, 536, my + 168, 440,
         "In Israel, caretaker PM Netanyahu offered rival Gadi Eisenkot the premiership "
         "first in a rotation unity government. Talks open on Sunday morning.",
         SANS(14), leading=3)

    # --- lower row: Ukraine + California ---
    ly = 662
    panel(d, m, ly, 468, 170, fill=LIGHT)
    kicker(d, m + 14, ly + 12, "Ukraine", RED)
    headline(d, m + 14, ly + 34, 440,
             "RUSSIA SAYS IT DOWNED 1,246 DRONES; 9 KILLED",
             SERIF_B(20))
    para(d, m + 14, ly + 82, 440,
         "Moscow said it shot down 1,246 Ukrainian drones overnight, near a record. "
         "At least nine people were killed across Ukraine, seven in Nizhyn. Zelensky "
         "called Trump's friendship with Putin \"strange\".",
         SANS(14), leading=3)
    panel(d, 522, ly, 468, 170, fill=LIGHT)
    kicker(d, 536, ly + 12, "California, USA", TEAL)
    headline(d, 536, ly + 34, 440,
             "QUAKE OF 5.0 SHAKES LOS ANGELES; JET ABORTS LANDING AT LAX",
             SERIF_B(20))
    # seismograph line, kept clear of the text below it
    pts = []
    for i in range(30):
        px = 536 + i * 14
        py = ly + 104 + (10 if i % 7 == 3 else -6 if i % 5 == 0 else 2)
        if i in (10, 11, 12):
            py = ly + 104 + (20 if i == 11 else -16)
        pts.append((px, py))
    d.line(pts, fill=TEAL, width=2)
    para(d, 536, ly + 128, 440,
         "The quake struck off Manhattan Beach at 9:30am. Glass broke at LAX; a "
         "Delta jet pulled out of landing. No major damage.",
         SANS(13), leading=3)

    # --- bottom strip: briefs ---
    by = 848
    rule(d, m, by, W - 2 * m, INK, 3)
    d.text((m, by + 10), "ALSO ON SATURDAY 28 NOVEMBER", font=SANS_B(14), fill=INK)
    briefs = [
        ("BLACK FRIDAY", "U.S. online spending hit a record $13.1bn, up 11% (Adobe)."),
        ("KENYA", "Pastor Mackenzie guilty of 123 more Shakahola deaths."),
        ("TAIWAN", "Local elections held; voters also decide on nuclear power."),
        ("PERU", "El Nino floods hit Peru and Ecuador; helicopter crash kills 8."),
        ("UGANDA", "Africa's first trial of an mRNA Ebola vaccine begins."),
        ("EUROPE", "EU leaders fail to agree on the 2028-2034 budget."),
    ]
    bx, bw = m, 310
    for i, (tag, txt) in enumerate(briefs):
        col, row = i % 3, i // 3
        x = m + col * 322
        yy = by + 36 + row * 52
        d.text((x, yy), tag + " — ", font=SANS_B(13), fill=RED)
        tw = d.textlength(tag + " — ", font=SANS_B(13))
        para(d, x + int(tw), yy, 322 - int(tw) - 8, txt, SANS(13), leading=2)

    rule(d, m, 972, W - 2 * m, INK, 2)
    d.text((m, 982),
           "Sources: BBC, Reuters, Al Jazeera, The Guardian, AP, Adobe Analytics — 28 Nov 2026",
           font=SANS(12), fill=GREY)
    d.text((W - m - 210, 982), "THE WORLD TODAY  •  28.11.2026",
           font=SANS_B(12), fill=GREY)
    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
