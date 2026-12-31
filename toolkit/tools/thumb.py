"""thumb.py raw.jpg X0 Y0 W "TEXT" out.jpg : crop a 16:9 region (x0,y0,width in the 854x480 frame), 1280x720, big title text bottom"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
src, x0, y0, w, text, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5], sys.argv[6]
im = Image.open(src).convert("RGB"); h = int(w * 9 / 16)
im = im.crop((x0, y0, min(im.width, x0 + w), min(im.height, y0 + h))).resize((1280, 720), Image.LANCZOS)
im = ImageEnhance.Color(im).enhance(1.25); im = ImageEnhance.Contrast(im).enhance(1.08)
d = ImageDraw.Draw(im); INK = (34, 20, 70)
def font(px):
    f = ImageFont.truetype("/home/claude/bbf/assets/Fredoka.ttf", px)
    try: f.set_variation_by_name("Bold")
    except Exception: pass
    return f
words = text.split(); lines = [text] if len(text) <= 16 else [" ".join(words[:len(words) // 2 + len(words) % 2]), " ".join(words[len(words) // 2 + len(words) % 2:])]
px = 120
while any(d.textlength(l, font=font(px)) > 1180 for l in lines): px -= 6
y = 720 - 40 - px * len(lines) * 1.05
for l in lines:
    d.text((640, y + px / 2), l, font=font(px), fill=(255, 210, 60), stroke_width=10, stroke_fill=INK, anchor="mm"); y += px * 1.05
d.text((1240, 40), "BRO BROS FUN", font=font(34), fill=(255, 255, 255), stroke_width=4, stroke_fill=INK, anchor="rm")
im.save(out, quality=92); print("thumb", out)
