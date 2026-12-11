#!/usr/bin/env python3
"""OG image 1200x630 for Ellie's Quality General — navy brand field + own squirrel logo."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
NAVY = (0, 39, 81)
GREEN = (47, 74, 62)
CREAM = (248, 241, 224)
GOLD = (201, 162, 75)
ORANGE = (224, 122, 63)
FADED = (207, 200, 180)

img = Image.new("RGB", (W, H), NAVY)
d = ImageDraw.Draw(img)

def F(name, size):
    paths = {
        "gb": "/System/Library/Fonts/Supplemental/Georgia Bold.ttf",
        "g": "/System/Library/Fonts/Supplemental/Georgia.ttf",
        "gi": "/System/Library/Fonts/Supplemental/Georgia Italic.ttf",
    }
    return ImageFont.truetype(paths[name], size)

# bottom banner strip (their own sign lettering)
d.rectangle([0, H - 74, W, H], fill=GREEN)
strip = "GOOD NEIGHBORS  ·  GOOD FOOD  ·  LOCAL PRODUCE  ·  FINE WINES"
f = F("g", 25)
tw = d.textlength(strip, font=f)
d.text(((W - tw) / 2, H - 52), strip, font=f, fill=CREAM)

# logo (solid navy bg blends into the field)
logo = Image.open("/Users/rleon/.hermes/profiles/websites/cache/scratch/ellies-ig/logo.png").convert("RGB")
logo = logo.resize((250, 250), Image.LANCZOS)
img.paste(logo, (96, 150))

# name block — fit "QUALITY GENERAL" inside the right field
x = 400
MAXW = W - x - 60
size = 78
while size > 40 and d.textlength("QUALITY GENERAL", font=F("gb", size)) > MAXW:
    size -= 2
d.text((x, 96), "ELLIE'S", font=F("gb", size), fill=CREAM)
d.text((x, 96 + int(size * 1.12)), "QUALITY GENERAL", font=F("gb", size), fill=CREAM)
ry = 96 + int(size * 1.12) + size + 22
d.rectangle([x + 2, ry, x + 322, ry + 4], fill=GOLD)
d.text((x, ry + 26), "Neighborhood Market & Restaurant", font=F("g", 36), fill=CREAM)
d.text((x, ry + 74), "James Island  ·  Charleston, SC", font=F("gi", 30), fill=FADED)
d.text((x, ry + 136), "Opening December 15, 2026", font=F("gb", 36), fill=ORANGE)
d.text((x, ry + 188), "1919 Maybank Hwy  ·  (843) 640-3138", font=F("g", 27), fill=FADED)

# top-right corner mark — drawn diamond (Georgia has no ✦ glyph)
cx, cy, r = W - 90, 66, 16
d.polygon([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)], outline=GOLD, width=3)

img.save("/Users/rleon/.hermes/projects/websites/sites/ellies-quality-general/public/og.png", "PNG", optimize=True)
print("og.png written", img.size)
