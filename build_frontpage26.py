#!/usr/bin/env python3
"""Render the front page for Thursday 26 November 2026.

A single 1024 by 1024 broadsheet-style image for the make.fun
news-image-20261126 bounty. Six stories, all checked against the
briefings published on 26 November 2026: new US tariffs on fourteen
trading partners; a drone strike in Kuwait that killed two Italian
technicians; Russian missiles hitting Kyiv; Israeli strikes in Gaza;
a new ECB chief; UK net migration falling to 77,000.

Everything is fixed: flat colours, fonts from disk, no random
numbers and no network, so every run paints identical bytes.
"""
import os

from PIL import Image as PillowImage
from PIL import ImageDraw as PillowDraw
from PIL import ImageFont as PillowFont

CANVAS_W, CANVAS_H = 1024, 1024
PAPER = (247, 244, 236)
INK = (18, 18, 18)
CRIMSON = (178, 34, 28)
NAVY = (16, 42, 78)
MUTED = (52, 52, 52)
FAINT = (92, 92, 92)
ORANGE = (240, 120, 20)
GOLD = (232, 190, 90)
FONT_DIR = "/usr/share/fonts/truetype/noto"
FONT_FILES = {
    "serif_bold": os.path.join(FONT_DIR, "NotoSerif-Bold.ttf"),
    "serif": os.path.join(FONT_DIR, "NotoSerif-Regular.ttf"),
    "sans_bold": os.path.join(FONT_DIR, "NotoSans-Bold.ttf"),
    "sans": os.path.join(FONT_DIR, "NotoSans-Regular.ttf"),
}


class Typefaces:
    """Small cache so each font file is opened once per size."""

    def __init__(self):
        self._cache = {}

    def get(self, kind, size):
        key = (kind, size)
        if key not in self._cache:
            self._cache[key] = PillowFont.truetype(FONT_FILES[kind], size)
        return self._cache[key]


class Sheet:
    """The page plus the helpers that draw on it."""

    def __init__(self):
        self.image = PillowImage.new("RGB", (CANVAS_W, CANVAS_H), PAPER)
        self.pen = PillowDraw.Draw(self.image)
        self.type = Typefaces()

    def hline(self, left, top, right, thick=2, colour=INK):
        self.pen.line([(left, top), (right, top)], fill=colour, width=thick)

    def wrapped(self, text, kind, size, width):
        fnt = self.type.get(kind, size)
        words = text.split()
        rows, current = [], ""
        for word in words:
            trial = (current + " " + word).strip()
            if self.pen.textlength(trial, font=fnt) <= width:
                current = trial
            else:
                if current:
                    rows.append(current)
                current = word
        if current:
            rows.append(current)
        return rows

    def block(self, left, top, text, kind, size, width, colour, leading=None):
        fnt = self.type.get(kind, size)
        step = leading if leading is not None else int(size * 1.2)
        cursor = top
        for row in self.wrapped(text, kind, size, width):
            self.pen.text((left, cursor), row, font=fnt, fill=colour)
            cursor += step
        return cursor

    def centred(self, centre_x, top, text, kind, size, colour):
        fnt = self.type.get(kind, size)
        self.pen.text((centre_x, top), text, font=fnt, fill=colour, anchor="ma")

    def story(self, left, top, width, section, headline, deck):
        self.pen.text(
            (left, top), section, font=self.type.get("sans_bold", 18), fill=CRIMSON
        )
        after_head = self.block(
            left, top + 28, headline, "sans_bold", 30, width, INK, leading=35
        )
        return self.block(
            left, after_head + 8, deck, "sans", 20, width, MUTED, leading=26
        )

    def save(self, path):
        self.image.save(path)
        print("saved", path, self.image.size)


PAGE = Sheet()
MID = CANVAS_W // 2

# Masthead and dateline.
PAGE.centred(MID, 28, "THE WORLD", "serif_bold", 96, INK)
PAGE.hline(28, 138, 996, thick=4)
PAGE.centred(
    MID, 146, "THURSDAY  26  NOVEMBER  2026  \u2022  WORLD NEWS IN ONE PAGE",
    "sans_bold", 22, INK,
)
PAGE.hline(28, 182, 996, thick=2)

# Lead picture: tariffs climbing, drawn as a rising line over bars.
CHART_X, CHART_Y, CHART_W, CHART_H = 28, 196, 612, 190
PAGE.pen.rectangle(
    [CHART_X, CHART_Y, CHART_X + CHART_W, CHART_Y + CHART_H], fill=NAVY
)
PAGE.pen.rectangle(
    [CHART_X, CHART_Y + 150, CHART_X + CHART_W, CHART_Y + CHART_H],
    fill=(12, 34, 62),
)
BAR_HEIGHTS = [58, 82, 68, 106, 90, 128, 116]
for slot, height in enumerate(BAR_HEIGHTS):
    bx = CHART_X + 60 + slot * 70
    PAGE.pen.rectangle(
        [bx, CHART_Y + 150 - height, bx + 44, CHART_Y + 150], fill=ORANGE
    )
TREND = [(CHART_X + 82, CHART_Y + 92), (CHART_X + 152, CHART_Y + 68),
         (CHART_X + 222, CHART_Y + 82), (CHART_X + 292, CHART_Y + 44),
         (CHART_X + 362, CHART_Y + 60), (CHART_X + 432, CHART_Y + 22),
         (CHART_X + 502, CHART_Y + 34)]
PAGE.pen.line(TREND, fill=GOLD, width=5)
for point in TREND:
    PAGE.pen.ellipse(
        [point[0] - 6, point[1] - 6, point[0] + 6, point[1] + 6], fill=GOLD
    )
PAGE.pen.text(
    (CHART_X + 16, CHART_Y + 12), "+20%",
    font=PAGE.type.get("sans_bold", 34), fill=GOLD,
)
PAGE.pen.text(
    (CHART_X + 16, CHART_Y + 158), "TARIFFS  UP  ON  14  PARTNERS",
    font=PAGE.type.get("sans_bold", 20), fill=PAPER,
)

# Lead story under the picture.
PAGE.pen.text(
    (28, 400), "TRADE  \u2022  WASHINGTON",
    font=PAGE.type.get("sans_bold", 20), fill=CRIMSON,
)
headline_end = PAGE.block(
    28, 428, "U.S. UNVEILS NEW TARIFFS ON 14 PARTNERS",
    "sans_bold", 42, 612, INK, leading=48,
)
PAGE.block(
    28, 530,
    "Washington proposes new duties on China, the EU, Japan, South Korea, "
    "India and nine more, citing excess factory capacity.",
    "sans", 21, 612, MUTED, leading=25,
)
PAGE.hline(660, 196, 996, thick=2)

# Right-hand column: Kuwait, then Kyiv.
PAGE.story(
    660, 200, 336, "KUWAIT  \u2022  DRONE ATTACK",
    "DRONE STRIKE KILLS 2 ITALIANS IN KUWAIT",
    "Italy and Kuwait blame Iran for the attack; Tehran denies any role.",
)
PAGE.hline(660, 368, 996, thick=2)
PAGE.pen.rectangle([660, 382, 996, 424], fill=NAVY)
PAGE.pen.polygon([(700, 418), (716, 388), (732, 418)], fill=PAPER)
PAGE.pen.rectangle([708, 402, 724, 418], fill=ORANGE)
PAGE.pen.ellipse([760, 390, 790, 420], fill=GOLD)
PAGE.pen.text(
    (800, 394), "KYIV HIT", font=PAGE.type.get("sans_bold", 20), fill=PAPER
)
PAGE.pen.text(
    (660, 434), "UKRAINE WAR", font=PAGE.type.get("sans_bold", 18), fill=CRIMSON
)
kyiv_end = PAGE.block(
    660, 460, "RUSSIA HITS KYIV, 7 WOUNDED",
    "sans_bold", 30, 336, INK, leading=33,
)
PAGE.block(
    660, kyiv_end + 6,
    "Ballistic missiles strike the capital overnight; grain ships hit near Odesa.",
    "sans", 19, 336, MUTED, leading=24,
)

PAGE.hline(28, 610, 996, thick=3)


def motif_gaza(left, top, width):
    PAGE.pen.rectangle([left + 30, top + 30, left + 120, top + 88], fill=(60, 60, 60))
    PAGE.pen.rectangle([left + 140, top + 45, left + 230, top + 88], fill=(90, 90, 90))
    PAGE.pen.polygon(
        [(left + 250, top + 88), (left + 270, top + 35), (left + 290, top + 88)],
        fill=ORANGE,
    )


def motif_ecb(left, top, width):
    PAGE.pen.ellipse([left + 90, top + 18, left + 210, top + 88], fill=GOLD)
    PAGE.pen.text(
        (left + 118, top + 42), "\u20ac",
        font=PAGE.type.get("serif_bold", 44), fill=NAVY,
    )
    PAGE.pen.rectangle([left + 20, top + 60, left + 70, top + 88], fill=PAPER)
    PAGE.pen.rectangle([left + 240, top + 60, left + 290, top + 88], fill=PAPER)


def motif_uk(left, top, width):
    PAGE.pen.rectangle([left + 30, top + 55, left + 270, top + 88], fill=CRIMSON)
    PAGE.pen.rectangle([left + 30, top + 55, left + 90, top + 88], fill=PAPER)
    PAGE.pen.text(
        (left + 110, top + 58), "77,000",
        font=PAGE.type.get("sans_bold", 26), fill=PAPER,
    )


BOTTOM = [
    (28, 304, "GAZA", "ISRAELI STRIKES KILL 9 IN GAZA",
     "Strikes hit Deir al-Balah overnight, killing a Hamas-appointed deputy minister.",
     (24, 58, 96), motif_gaza),
    (360, 304, "EUROPE  \u2022  CENTRAL BANK", "ECB PICKS HERNANDEZ DE COS AS CHIEF",
     "Eurozone leaders choose Spain's Pablo Hernandez de Cos to succeed Christine Lagarde.",
     NAVY, motif_ecb),
    (692, 304, "UNITED KINGDOM", "UK NET MIGRATION FALLS TO 77,000",
     "Lowest since 1997 outside the pandemic years, official figures show.",
     (60, 60, 60), motif_uk),
]

for left, width, section, headline, deck, band, motif in BOTTOM:
    PAGE.pen.rectangle([left, 630, left + width, 730], fill=band)
    motif(left, 630, width)
    PAGE.pen.text(
        (left, 746), section, font=PAGE.type.get("sans_bold", 18), fill=CRIMSON
    )
    head_end = PAGE.block(
        left, 774, headline, "sans_bold", 30, width, INK, leading=35
    )
    PAGE.block(left, head_end + 8, deck, "sans", 19, width, MUTED, leading=25)

# Footer.
PAGE.hline(28, 986, 996, thick=2)
PAGE.centred(
    MID, 992,
    "Sources: Reuters  \u2022  AP  \u2022  Al Jazeera  \u2022  Euronews  \u2022  26 November 2026",
    "sans", 16, FAINT,
)

PAGE.save("frontpage.png")
