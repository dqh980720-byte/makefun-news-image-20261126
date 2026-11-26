#!/usr/bin/env python3
"""Build the Nov 26 2026 world-news front page (1024x1024) for make.fun
bounty news-image-20261126. Stories verified from Nov 26 2026 briefings:
US tariffs on 14 partners; Kuwait drone attack kills 2 Italians;
Russia hits Kyiv, 7 wounded; Israel strikes Gaza, 9 killed;
ECB picks Hernandez de Cos; UK net migration falls to 77,000.
Deterministic: flat colours, fixed fonts, no randomness, no network."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, fill, leading=None):
    lines = wrap(draw, text, fnt, max_w)
    lh = leading or int(fnt.size * 1.18)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def rule(draw, x0, y, x1, w=3, fill=(20, 20, 20)):
    draw.line([(x0, y), (x1, y)], fill=fill, width=w)


img = Image.new("RGB", (W, H), (248, 245, 238))
d = ImageDraw.Draw(img)
INK = (18, 18, 18)
RED = (178, 34, 28)
NAVY = (16, 42, 78)
GREY = (50, 50, 50)

# --- Masthead ---
d.text((512, 28), "THE WORLD", font=font(SERIF, 96), fill=INK, anchor="ma")
rule(d, 28, 138, 996, 4)
d.text((512, 146), "THURSDAY  26  NOVEMBER  2026  \u2022  WORLD NEWS IN ONE PAGE",
       font=font(SANS, 22), fill=INK, anchor="ma")
rule(d, 28, 182, 996, 2)

# --- Lead scene: tariff chart, rising bars ---
sx, sy, sw, sh = 28, 196, 612, 190
d.rectangle([sx, sy, sx + sw, sy + sh], fill=(24, 58, 96))
d.rectangle([sx, sy + 150, sx + sw, sy + sh], fill=(12, 34, 62))
# bar chart, tariffs climbing
bars = [(60, 60), (130, 84), (200, 70), (270, 108), (340, 92), (410, 130), (480, 118)]
for bx, bh in bars:
    d.rectangle([sx + bx, sy + 150 - bh, sx + bx + 44, sy + 150],
                fill=(240, 120, 20))
d.line([(sx + 40, sy + 30), (sx + 540, sy + 8)], fill=(250, 200, 60), width=5)
d.text((sx + 420, sy + 22), "+20%", font=font(SANS, 34), fill=(250, 200, 60))
d.text((sx + 16, sy + 158), "TARIFFS  UP  ON  14  PARTNERS",
       font=font(SANS, 20), fill=(248, 245, 238))

ly = 400
d.text((28, ly), "TRADE  \u2022  WASHINGTON", font=font(SANS, 20), fill=RED)
ly = para(d, 28, 428, "U.S. UNVEILS NEW TARIFFS ON 14 PARTNERS",
          font(SANS, 42), 612, INK, leading=48)
para(d, 28, 530, "Washington proposes new duties on China, the EU, Japan, South Korea, India and nine more, citing excess factory capacity.",
     font(SANS_R, 21), 612, GREY, leading=25)
rule(d, 660, 196, 996, 2)


# --- Right column: Kuwait drone / Kyiv ---
def side_block(x, y, w, kicker, headline, deck):
    d.text((x, y), kicker, font=font(SANS, 18), fill=RED)
    y = para(d, x, y + 28, headline, font(SANS, 30), w, INK, leading=35)
    para(d, x, y + 8, deck, font(SANS_R, 20), w, GREY, leading=26)


side_block(660, 200, 336, "KUWAIT  \u2022  DRONE ATTACK",
           "DRONE STRIKE KILLS 2 ITALIANS IN KUWAIT",
           "Italy and Kuwait blame Iran for the attack; Tehran denies any role.")
rule(d, 660, 368, 996, 2)
# missile strip
d.rectangle([660, 382, 996, 424], fill=(16, 42, 78))
d.polygon([(700, 418), (716, 388), (732, 418)], fill=(248, 245, 238))
d.rectangle([708, 402, 724, 418], fill=(240, 120, 20))
d.ellipse([760, 390, 790, 420], fill=(232, 190, 90))
d.text((800, 394), "KYIV HIT", font=font(SANS, 20), fill=(248, 245, 238))
d.text((660, 434), "UKRAINE WAR", font=font(SANS, 18), fill=RED)
y = para(d, 660, 460, "RUSSIA HITS KYIV, 7 WOUNDED",
         font(SANS, 30), 336, INK, leading=33)
para(d, 660, y + 6, "Ballistic missiles strike the capital overnight; grain ships hit near Odesa.",
     font(SANS_R, 19), 336, GREY, leading=24)

rule(d, 28, 610, 996, 3)

# --- Bottom row: three stories ---
def bottom_block(x, w, kicker, headline, deck, band, draw_band):
    d.rectangle([x, 630, x + w, 730], fill=band)
    draw_band(x, 630, w)
    d.text((x, 746), kicker, font=font(SANS, 18), fill=RED)
    y = para(d, x, 774, headline, font(SANS, 30), w, INK, leading=35)
    para(d, x, y + 8, deck, font(SANS_R, 19), w, GREY, leading=25)


def band_gaza(x, y, w):
    d.rectangle([x + 30, y + 30, x + 120, y + 88], fill=(60, 60, 60))
    d.rectangle([x + 140, y + 45, x + 230, y + 88], fill=(90, 90, 90))
    d.polygon([(x + 250, y + 88), (x + 270, y + 35), (x + 290, y + 88)],
              fill=(240, 120, 20))


def band_ecb(x, y, w):
    d.ellipse([x + 90, y + 18, x + 210, y + 88], fill=(232, 190, 90))
    d.text((x + 118, y + 42), "\u20ac", font=font(SERIF, 44), fill=(16, 42, 78))
    d.rectangle([x + 20, y + 60, x + 70, y + 88], fill=(248, 245, 238))
    d.rectangle([x + 240, y + 60, x + 290, y + 88], fill=(248, 245, 238))


def band_uk(x, y, w):
    d.rectangle([x + 30, y + 55, x + 270, y + 88], fill=(178, 34, 28))
    d.rectangle([x + 30, y + 55, x + 90, y + 88], fill=(248, 245, 238))
    d.text((x + 110, y + 58), "77,000", font=font(SANS, 26),
           fill=(248, 245, 238))


bottom_block(28, 304, "GAZA",
             "ISRAELI STRIKES KILL 9 IN GAZA",
             "Strikes hit Deir al-Balah overnight, killing a Hamas-appointed deputy minister.",
             (24, 58, 96), band_gaza)
bottom_block(360, 304, "EUROPE  \u2022  CENTRAL BANK",
             "ECB PICKS HERNANDEZ DE COS AS CHIEF",
             "Eurozone leaders choose Spain's Pablo Hernandez de Cos to succeed Christine Lagarde.",
             (16, 42, 78), band_ecb)
bottom_block(692, 304, "UNITED KINGDOM",
             "UK NET MIGRATION FALLS TO 77,000",
             "Lowest since 1997 outside the pandemic years, official figures show.",
             (60, 60, 60), band_uk)

# footer
rule(d, 28, 986, 996, 2)
d.text((512, 992), "Sources: Reuters  \u2022  AP  \u2022  Al Jazeera  \u2022  Euronews  \u2022  26 November 2026",
       font=font(SANS_R, 16), fill=(90, 90, 90), anchor="ma")

img.save("frontpage.png")
print("saved frontpage.png", img.size)
