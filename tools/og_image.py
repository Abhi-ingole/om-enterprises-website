"""Draws images/og-image.jpg, the 1200x630 picture WhatsApp, Facebook and
LinkedIn show when someone shares the website link.
Run from the site folder:  python3 tools/og_image.py
"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT_DIR = '/usr/share/fonts/opentype/inter/'
BOLD = ImageFont.truetype(FONT_DIR + 'InterDisplay-Bold.otf', 54)
MED = ImageFont.truetype(FONT_DIR + 'Inter-Medium.otf', 25)
CHIP = ImageFont.truetype(FONT_DIR + 'Inter-SemiBold.otf', 19)
INK, MUTED, ORANGE, BROWN = (28, 19, 11), (109, 93, 79), (217, 130, 43), (138, 79, 29)

W, H = 1200, 630
img = Image.new('RGB', (W, H), (255, 255, 255))

# right: a finished OM project, cropped to fill
photo = Image.open(os.path.join(ROOT, 'images', 'IMG 12.jpeg')).convert('RGB')
pw, ph = 470, H - 14
scale = max(pw / photo.width, ph / photo.height)
photo = photo.resize((int(photo.width * scale), int(photo.height * scale)), Image.LANCZOS)
left = (photo.width - pw) // 2
photo = photo.crop((left, 0, left + pw, ph))
mask = Image.new('L', (pw, ph), 255)
md = ImageDraw.Draw(mask)
md.polygon([(0, 0), (70, 0), (0, ph)], fill=0)  # slanted left edge
img.paste(photo, (W - pw, 0), mask)

d = ImageDraw.Draw(img)
# logo
logo = Image.open(os.path.join(ROOT, 'images', 'logo.jpg')).convert('RGB')
lw = 400
logo = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS)
img.paste(logo, (64, 100))

y = 100 + logo.height + 40
for line in ['Painting, waterproofing', '& building repair']:
    d.text((64, y), line, font=BOLD, fill=INK)
    y += 64
y += 14
d.text((64, y), 'For housing societies in Mumbai · Since 2013', font=MED, fill=MUTED)
y += 62

x = 64
for label, dot in [('Free site inspection', True), ('100+ painters', False), ('Colour Studio', False)]:
    tw = d.textlength(label, font=CHIP)
    w = tw + 40 + (16 if dot else 0)
    d.rounded_rectangle((x, y, x + w, y + 44), radius=22, outline=(40, 30, 22), width=2, fill=(255, 255, 255))
    tx = x + 20
    if dot:
        d.ellipse((tx, y + 17, tx + 10, y + 27), fill=ORANGE)
        tx += 16
    d.text((tx, y + 11), label, font=CHIP, fill=INK)
    x += w + 12

d.rectangle((0, H - 14, W, H), fill=ORANGE)
out = os.path.join(ROOT, 'images', 'og-image.jpg')
img.save(out, quality=86, optimize=True, progressive=True)
print(out, os.path.getsize(out))
