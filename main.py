import os
from PIL import Image, ImageDraw, ImageFont

HOLES = [
    ("1  sum", 170, 85), ("2  fizz", 234, 163), ("3  letters", 227, 164),
    ("4  say", 250, 162), ("5  roman", 406, 280), ("6  spiral", 238, 342),
    ("7  life", 511, 335), ("8  factors", 315, 186), ("9  maze", 596, 392),
    ("10 calc", 593, 342),
]
HERE = os.path.dirname(os.path.abspath(__file__))
def font(name, size):
    return ImageFont.truetype(os.path.join(HERE, name), size)

img = Image.new("RGB", (1024, 1024), (247, 243, 231))
d = ImageDraw.Draw(img)
GREEN, INK, GOLD, RED = (24, 77, 52), (32, 36, 32), (196, 154, 44), (178, 58, 44)
d.rectangle([0, 0, 1024, 210], fill=GREEN)
d.line([92, 42, 92, 168], fill=(247, 243, 231), width=6)
d.polygon([(92, 42), (152, 62), (92, 84)], fill=(178, 58, 44))
d.ellipse([62, 162, 122, 180], fill=GOLD)
d.text((512, 62), "THE WISP OPEN", font=font("DejaVuSerif-Bold.ttf", 64), fill=(247, 243, 231), anchor="mm")
d.text((512, 140), "up-w  ·  10 of 10 holes", font=font("DejaVuSans-Bold.ttf", 40), fill=GOLD, anchor="mm")
d.text((90, 248), "HOLE", font=font("DejaVuSans-Bold.ttf", 30), fill=INK)
d.text((640, 248), "PAR", font=font("DejaVuSans-Bold.ttf", 30), fill=INK, anchor="ma")
d.text((800, 248), "BYTES", font=font("DejaVuSans-Bold.ttf", 30), fill=INK, anchor="ma")
y = 300
for i, (name, par, b) in enumerate(HOLES):
    if i % 2 == 0:
        d.rectangle([60, y - 8, 964, y + 48], fill=(238, 231, 210))
    d.text((90, y), name, font=font("DejaVuSansMono.ttf", 36), fill=INK)
    d.text((640, y), str(par), font=font("DejaVuSansMono.ttf", 36), fill=(110, 110, 100), anchor="ma")
    d.text((800, y), str(b), font=font("DejaVuSansMono-Bold.ttf", 40), fill=GREEN if b < par else RED, anchor="ma")
    y += 58
d.line([60, y + 6, 964, y + 6], fill=GOLD, width=5)
d.text((90, y + 26), "TOTAL", font=font("DejaVuSans-Bold.ttf", 44), fill=INK)
d.text((800, y + 22), "2,451", font=font("DejaVuSansMono-Bold.ttf", 52), fill=GREEN, anchor="ma")
d.text((90, y + 92), "1,089 bytes under par", font=font("DejaVuSans-Bold.ttf", 38), fill=GOLD)
out = "/output/entry.png" if os.path.isdir("/output") else os.path.join(HERE, "entry.png")
img.save(out)
print("wrote", out)
