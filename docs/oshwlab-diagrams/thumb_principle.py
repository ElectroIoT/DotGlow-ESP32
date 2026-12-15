"""Thumbnail for the principle video (1280x720):  python thumb_principle.py"""
from PIL import Image, ImageDraw, ImageFilter, ImageFont
W, H = 1280, 720
S, BX, BY = 1240 / 2576, 20, 372
bg = Image.new("RGB", (W, H), (14, 17, 25)); d0 = ImageDraw.Draw(bg)
for y in range(H): d0.line((0, y, W, y), fill=(14 + int(18 * (1 - y / H)), 17 + int(10 * (1 - y / H)), 25 + int(40 * (1 - y / H))))
board = Image.open(r"D:\My Project\ElectroIoT\DotGlow-ESP32\docs\pcb\final\pcb-3d-top-blue.png").convert("RGB").resize((1240, round(1240 * 983 / 3970)))
bg.paste(board, (BX, BY)); im = bg.convert("RGBA")
def P(x, y): return (BX + x * S, BY + y * S)
O, R, V, T = (255, 171, 46), (255, 77, 94), (174, 146, 255), (34, 211, 238)
parts = [(T, (2150, 330), (570, 420)), (O, (1405, 90), (230, 190)), (R, (395, 285), (150, 260)), (V, (1015, 420), (110, 110))]
g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
for col, c, sz in parts:
    x, y = P(*c); w, h = sz[0] * S, sz[1] * S; gd.rounded_rectangle((x - w / 2, y - h / 2, x + w / 2, y + h / 2), 8, outline=col + (255,), width=6)
im = Image.alpha_composite(im, Image.alpha_composite(g.filter(ImageFilter.GaussianBlur(10)), g))
d = ImageDraw.Draw(im)
def font(n, s): return ImageFont.truetype("C:/Windows/Fonts/" + n, s)
def pill(cx, cy, text, col, up=True, tx=None, ty=None):
    f = font("segoeuib.ttf", 27); w = f.getlength(text); b = (cx - w / 2 - 18, cy - 22, cx + w / 2 + 18, cy + 22)
    d.line([(tx, ty), (cx, b[3] if up else b[1])], fill=col + (255,), width=3)
    d.rounded_rectangle(b, 22, fill=(10, 12, 18, 240), outline=col + (255,), width=3); d.text((cx - w / 2, cy - 17), text, font=f, fill="white")
pill(190, 292, "74AHCT125", R, True, *P(395, 285 - 130)); pill(676, 292, "USB-C", O, True, *P(1405, 90 - 95))
pill(1035, 292, "ESP32-S3", T, True, *P(2150, 330 - 210)); pill(489, 696, "MAX98357A", V, False, *P(1015, 420 + 55))
def big(text, y, size, fill):
    f = font("impact.ttf", size); d.text(((W - f.getlength(text)) / 2, y), text, font=f, fill=fill, stroke_width=7, stroke_fill=(0, 0, 0))
big("HOW IT WORKS", 6, 150, "white"); big("ESP32-S3 LED CLOCK, EXPLAINED", 172, 56, (255, 214, 60))
import os
out = r"D:\My Project\ElectroIoT\DotGlow-ESP32\Videos\final\DotGlow-principle-thumbnail.jpg"
im.convert("RGB").save(out, quality=92); print(out, os.path.getsize(out) // 1024, "KB")
