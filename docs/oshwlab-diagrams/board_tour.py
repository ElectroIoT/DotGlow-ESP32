"""Board tour scene: the real 3D render of the board with glowing callouts and moving signal pulses (frames drawn with PIL)."""
import math, subprocess
from PIL import Image, ImageDraw, ImageFilter, ImageFont

BOARD = r"D:\My Project\ElectroIoT\DotGlow-ESP32\docs\pcb\final\pcb-3d-top-blue.png"
S, BX, BY = 1800 / 2576, 60, 330                 # the render is 2576 px wide when displayed
def P(x, y): return (BX + x * S, BY + y * S)
O, R, V, T, G = (255, 167, 38), (255, 77, 90), (169, 139, 255), (31, 209, 238), (68, 224, 122)
# (colour, part centre, part size, label, label position on screen, sentence number)
CALL = [
    (O, (1405, 90), (230, 190), "USB-C: 5 V power + programming", (1042, 220), 2),
    (O, (1415, 550), (170, 140), "SS34 diodes: USB-C or 5 V adapter", (1260, 905), 3),
    (O, (1795, 345), (90, 80), "3.3 V regulator", (1314, 150), 4),
    (T, (2150, 330), (570, 420), "ESP32-S3: WiFi + Bluetooth", (1700, 235), 5),
    (R, (395, 285), (150, 260), "74AHCT125: 3.3 V to 5 V", (336, 220), 6),
    (R, (45, 330), (90, 280), "Display header", (200, 830), 6),
    (V, (1015, 420), (110, 110), "MAX98357A amplifier", (769, 905), 7),
    (V, (1090, 560), (170, 150), "Speaker connector", (800, 830), 7),
    (G, (1120, 40), (380, 110), "Reset / Boot buttons", (842, 95), 8),
    (G, (1590, 60), (130, 80), "RGB status LED", (1171, 95), 8),
]
PATHS = [  # (colour, points, sentence when it starts)
    (O, [(1405, 175), (1415, 490), (1740, 540), (1795, 390), (1880, 345)], 2),
    (R, [(1885, 300), (455, 300), (340, 310), (80, 330)], 6),
    (V, [(1885, 425), (1060, 430), (1020, 470), (1090, 545)], 7),
]
def font(s): return ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", s)

def render(out_mp4, dur, bounds):
    """bounds[k] = time when sentence k starts (k = 1..). Writes a silent video."""
    W, H = 1920, 1080
    bg = Image.new("RGB", (W, H), (16, 19, 26)); board = Image.open(BOARD).convert("RGB").resize((1800, round(1800 * 983 / 3970)))
    bg.paste(board, (BX, BY)); base = bg.convert("RGBA")
    d = ImageDraw.Draw(base); f = font(34); tt = "The real DotGlow V1 board"; d.text(((W - f.getlength(tt)) / 2, 8), tt, font=f, fill="white")
    f2 = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 20); nt = "signal routes are drawn schematically"
    d.text(((W - f2.getlength(nt)) / 2, 1030), nt, font=f2, fill=(150, 156, 170))
    layers = []
    for col, c, sz, label, lp, sen in CALL:
        x, y = P(*c); w, h = sz[0] * S, sz[1] * S; box = (x - w / 2, y - h / 2, x + w / 2, y + h / 2)
        g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g); gd.rounded_rectangle(box, 10, outline=col + (255,), width=7)
        glow = g.filter(ImageFilter.GaussianBlur(12)); g = Image.alpha_composite(glow, g)
        pill = ImageDraw.Draw(g); ff = font(30); tw = ff.getlength(label); px, py = lp
        pb = (px - tw / 2 - 22, py - 25, px + tw / 2 + 22, py + 25)
        ty = box[3] if py > y else box[1]; pill.line([(x, ty), (px, pb[1] if py > y else pb[3])], fill=col + (255,), width=3)
        pill.rounded_rectangle(pb, 25, fill=(12, 14, 20, 235), outline=col + (255,), width=3); pill.text((px - tw / 2, py - 20), label, font=ff, fill="white")
        layers.append((g, sen))
    path_px = []
    for col, pts, sen in PATHS:
        pp = [P(*q) for q in pts]; L = [math.dist(pp[i], pp[i + 1]) for i in range(len(pp) - 1)]; path_px.append((col, pp, L, sen))
    def at(pp, L, s):
        s %= sum(L)
        for i, l in enumerate(L):
            if s <= l: return (pp[i][0] + (pp[i + 1][0] - pp[i][0]) * s / l, pp[i][1] + (pp[i + 1][1] - pp[i][1]) * s / l)
            s -= l
    ant = P(2330, 330)
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", out_mp4], stdin=subprocess.PIPE)
    for n in range(int(dur * 30)):
        t = n / 30; fr = base.copy()
        for g, sen in layers:
            p = min(1, max(0, (t - bounds[sen]) / 0.5))
            if p > 0: fr = Image.alpha_composite(fr, g if p >= 1 else Image.eval(g, lambda v: v) if False else _fade(g, p))
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        for col, pp, L, sen in path_px:
            if t < bounds[sen] + 0.4: continue
            tot = sum(L)
            for k in range(3):                                     # three dots with fading tails
                for j in range(7):
                    s = (t * 330 + k * tot / 3 - j * 16) % tot; x, y = at(pp, L, s); a = int(255 * (1 - j / 7)); r = 11 - j
                    od.ellipse((x - r - 5, y - r - 5, x + r + 5, y + r + 5), fill=col + (a // 4,)); od.ellipse((x - r, y - r, x + r, y + r), fill=col + (a,))
        if t >= bounds[5]:                                         # Bluetooth / WiFi rings at the antenna
            for k in range(3):
                ph = ((t - bounds[5]) * 0.7 + k / 3) % 1; r = 20 + ph * 130
                od.ellipse((ant[0] - r, ant[1] - r, ant[0] + r, ant[1] + r), outline=T + (int(220 * (1 - ph)),), width=5)
        fr = Image.alpha_composite(fr, ov); ff.stdin.write(fr.convert("RGB").tobytes())
    ff.stdin.close(); ff.wait()

def _fade(g, p):
    a = g.split()[3].point(lambda v: int(v * p)); r = g.copy(); r.putalpha(a); return r
