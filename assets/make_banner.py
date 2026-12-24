"""Draws the profile banner the way the e-ink dashboard draws its screen:
one one-bit layer for black ink and one for red, with no anti-aliasing.

Usage: python make_banner.py /path/to/Raspberry-Pi-E-Ink-Dashboard/src/eink_dashboard/assets/font
"""

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

FONTS = Path(sys.argv[1])
HERE = Path(__file__).parent
WIDTH, HEIGHT, SCALE = 420, 94, 4

black = Image.new("1", (WIDTH, HEIGHT), 255)
red = Image.new("1", (WIDTH, HEIGHT), 255)
draw_black, draw_red = ImageDraw.Draw(black), ImageDraw.Draw(red)

bold = ImageFont.truetype(str(FONTS / "Rubik-Bold.ttf"), 38)
regular = ImageFont.truetype(str(FONTS / "Rubik-Regular.ttf"), 17)
light = ImageFont.truetype(str(FONTS / "Rubik-Light.ttf"), 14)

draw_red.text((2, 0), "Zohar Fischer", font=bold, fill=0)
draw_black.text((3, 44), "Engineering manager", font=regular, fill=0)
draw_black.text((3, 74), "developer platforms  ·  AI enablement  ·  hardware on the side", font=light, fill=0)
draw_red.rectangle((0, 69, WIDTH - 1, 69), fill=0)

for name, ink, accent in (("banner-light.png", (31, 35, 40), (200, 30, 30)),
                          ("banner-dark.png", (230, 237, 243), (255, 107, 107))):
    out = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    out.paste(ink + (255,), mask=ImageOps.invert(black.convert("L")))
    out.paste(accent + (255,), mask=ImageOps.invert(red.convert("L")))
    out.resize((WIDTH * SCALE, HEIGHT * SCALE), Image.NEAREST).save(HERE / name, optimize=True)
    print(name, out.size)
