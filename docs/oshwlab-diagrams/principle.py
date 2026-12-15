"""Principle explanation video: diagrams draw themselves, one element at a time, in step with an AI voice.
    python principle.py      (needs Chrome, ffmpeg, kokoro-onnx and the model files in Android/DotGlow/video/tts-models)
"""
import os, re, subprocess, hashlib
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
from kokoro_onnx import Kokoro
import make, board_tour                     # redraws the four diagrams (make.Fig)

HERE = os.path.dirname(os.path.abspath(__file__))
TMP = os.path.join(HERE, "_principle"); os.makedirs(TMP, exist_ok=True)
OUT = r"D:\My Project\ElectroIoT\DotGlow-ESP32\Videos\final"
PHOTO = r"D:\My Project\ElectroIoT\DotGlow-ESP32\Videos\IMG20261210211251.jpg"
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
MODELS = r"D:\My Project\Android\DotGlow\video\tts-models"
Fig = make.Fig

# two more diagrams
f = Fig(1500, 520, "Why a level shifter?  (display signals)")
f.box(60, 190, 300, 140, "ESP32-S3", ["outputs 3.3 V", "DIN, CS, CLK"], "mcu")
f.box(600, 190, 300, 140, "74AHCT125", ["buffer, 5 V supply", "output high = 5 V"], "dsp")
f.box(1140, 190, 300, 140, "MAX7219 display", ["on 5 V it needs a high", "of at least 3.5 V"], "dsp")
f.arrow([(360, 260), (600, 260)], "3.3 V high"); f.arrow([(900, 260), (1140, 260)], "5 V high")
f.text(750, 440, "3.3 V is too close to the 3.5 V limit. The buffer makes the signals clean and safe.", 16)
f.save("5-level-shifter")
f = Fig(1500, 520, "Sound path")
f.box(60, 190, 300, 140, "ESP32-S3", ["sounds = note lists", "made in firmware"], "mcu")
f.box(600, 190, 300, 140, "MAX98357A", ["I2S class-D amplifier", "powered from 5 V"], "snd")
f.box(1140, 190, 300, 140, "Speaker", ["8 ohm"], "snd")
f.arrow([(360, 235), (600, 235)], "I2S: BCLK, LRC, DIN"); f.arrow([(900, 260), (1140, 260)], "bridge output")
f.arrow([(210, 330), (210, 420), (750, 420), (750, 330)], "GPIO15 = mute (SD pin)", "#9aa0ad", 480, 410, True)
f.save("6-audio")

SCENES = [
 ("photo", None, "DotGlow is a clock you build yourself and control from your phone. Here is how it works inside."),
 ("board", None, "This is the real DotGlow board. Power comes in through the U S B C port. Two diodes let you use a five volt adapter as well. A small regulator makes three point three volts. The E S P 32 S 3 module at the right has WiFi and Bluetooth, and it runs everything. Display signals go through a 74 A H C T 125, which lifts them to five volts, and then to the display header. Sound goes to the M A X 9 8 3 5 7 A amplifier and out to the speaker connector. The reset and boot buttons and a status L E D sit along the top."),
 ("diagram", "1-block-diagram", "At the centre is an E S P 32 S 3 chip with WiFi and Bluetooth. Power comes in over U S B C. The chip talks to the display through a level shifter, sends sound to an audio amplifier, and reads buttons and sensors. The phone connects over Bluetooth, and the internet gives the exact time and new firmware."),
 ("diagram", "2-power-tree", "Five volts from the U S B C port, or from an adapter, joins into one rail through two diodes. The display and the amplifier run from that five volt rail. A small regulator makes three point three volts for the chip. A full bright display can draw about one amp, so use a good charger."),
 ("diagram", "5-level-shifter", "The display chip needs a high signal of at least three and a half volts when it runs on five volts. The ESP32 only gives three point three. So a 74 A H C T 125 buffer lifts the data, chip select and clock signals to a clean five volts before they reach the display."),
 ("diagram", "6-audio", "Sounds are made in the firmware as a list of notes. They travel over an I 2 S bus, with three wires, to the amplifier chip, which drives the speaker. One more pin can mute the amplifier."),
 ("diagram", "3-firmware-flow", "At start the firmware counts crashes. After three crashes it enters safe mode, with only WiFi and updates. Otherwise it loads the settings, starts the display, WiFi, web page and Bluetooth, and goes to clock mode. If WiFi is missing, it opens a setup hotspot instead. In the main loop it serves the web page and the app, handles alarms, the timer and the buttons, and draws the display."),
 ("diagram", "4-pairing-and-update", "To pair, the clock shows a six digit PIN on its own display, and the phone types it in. The link is then encrypted, with no account and no cloud. For updates, the clock checks GitHub, or the app sends a file over Bluetooth. A newer version is downloaded and written, and the clock restarts with your settings kept."),
 ("end", None, "That is DotGlow. The board is built and working, and all the files are open on GitHub. Thanks for watching."),
]
SR = 48000
def ff(a): subprocess.run(["ffmpeg", "-v", "error", "-y"] + a, check=True)
tts = Kokoro(os.path.join(MODELS, "kokoro-v1.0.onnx"), os.path.join(MODELS, "voices-v1.0.bin"))
def voice(t):
    p = os.path.join(TMP, "v_" + hashlib.md5(t.encode()).hexdigest()[:10] + ".wav")
    if not os.path.exists(p):
        a, sr = tts.create(t, voice="am_michael", speed=0.97, lang="en-us"); sf.write(p, a, sr)
    return p, sf.info(p).duration
def shot(svg, png, w, h):
    subprocess.run([CHROME, "--headless", "--disable-gpu", "--hide-scrollbars", f"--window-size={w},{h}", f"--screenshot={png}", "file:///" + svg.replace("\\", "/")],
                   stderr=subprocess.DEVNULL, check=True)
def font(n, s): return ImageFont.truetype("C:/Windows/Fonts/" + n, s)

def photo_still(title, sub, name):
    im = Image.open(PHOTO).convert("RGB"); k = max(1920 / im.width, 1080 / im.height); im = im.resize((round(im.width * k), round(im.height * k)))
    lx, top = (im.width - 1920) // 2, max(0, (im.height - 1080) // 3); im = im.crop((lx, top, lx + 1920, top + 1080))
    ov = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for y in range(1080): d.line((0, y, 1920, y), fill=(6, 6, 10, int(230 * max(0, 1 - y / 520) ** 0.7)))
    im = Image.alpha_composite(im.convert("RGBA"), ov); d = ImageDraw.Draw(im)
    f1, f2 = font("impact.ttf", 120), font("segoeuib.ttf", 48)
    d.text(((1920 - f1.getlength(title)) / 2, 60), title, font=f1, fill="white", stroke_width=6, stroke_fill="black")
    d.text(((1920 - f2.getlength(sub)) / 2, 215), sub, font=f2, fill=(255, 214, 60), stroke_width=3, stroke_fill="black")
    p = os.path.join(TMP, name + ".png"); im.convert("RGB").save(p); return p

segs, spans, t = [], [], 0.0
for i, (kind, name, say) in enumerate(SCENES):
    vp, vl = voice(say); dur = round((vl + 1.2) * 30) / 30
    frames = []                                                     # (png, seconds)
    if kind == "board":
        sents = re.split(r"(?<=\.)\s+", say); cs = np.cumsum([0] + [len(x) for x in sents])
        bounds = {k + 1: 0.5 + vl * cs[k] / cs[-1] for k in range(len(sents))}
        sil = os.path.join(TMP, f"board_{i}.mp4")
        if not os.path.exists(sil): board_tour.render(sil, dur, bounds)
        seg = os.path.join(TMP, f"seg{i}.mov")
        ff(["-i", sil, "-i", vp, "-filter_complex", f"[0:v]fade=t=in:d=0.3,fade=t=out:st={dur-0.3:.2f}:d=0.3[v];[1:a]aresample=48000,adelay=500|500,volume=1.7,apad,atrim=0:{dur:.3f}[a]",
            "-map", "[v]", "-map", "[a]", "-t", f"{dur:.3f}", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", seg])
        segs.append(seg); t += dur; print(i, "board", round(dur, 1), flush=True); continue
    if kind == "diagram":
        lines = open(os.path.join(HERE, name + ".svg"), encoding="utf-8").read().split("\n")
        m = re.search(r'width="(\d+)" height="(\d+)"', lines[0]); w, h = int(m[1]), int(m[2])
        head, body = lines[:4], lines[4:-1]
        groups = []
        for ln in body:
            if (ln.startswith("<rect") or ln.startswith("<path")) or not groups: groups.append([ln])
            else: groups[-1].append(ln)
        n = len(groups); step = dur * 0.82 / n
        for k in range(1, n + 1):
            svg = os.path.join(TMP, f"{name}_{k}.svg"); png = os.path.join(TMP, f"{name}_{k}.png")
            if not os.path.exists(png):
                open(svg, "w", encoding="utf-8").write("\n".join(head + [l for g in groups[:k] for l in g] + ["</svg>"]))
                shot(svg, png, w, h)
            frames.append((png, step if k < n else dur - step * (n - 1)))
        sc = f"scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:-1:-1:color=#10131a"
    else:
        frames = [(photo_still("HOW DOTGLOW WORKS" if kind == "photo" else "DOTGLOW", "inside the clock: board, firmware, app" if kind == "photo" else "built, working, open source", f"s{i}"), dur)]
        sc = "scale=1920:1080"
    lst = os.path.join(TMP, f"l{i}.txt")
    open(lst, "w").write("".join(f"file '{p.replace(chr(92), '/')}'\nduration {d:.3f}\n" for p, d in frames) + f"file '{frames[-1][0].replace(chr(92), '/')}'\n")
    seg = os.path.join(TMP, f"seg{i}.mov")
    ff(["-f", "concat", "-safe", "0", "-i", lst, "-i", vp, "-filter_complex",
        f"[0:v]fps=30,{sc},format=yuv420p,fade=t=in:d=0.3,fade=t=out:st={dur-0.3:.2f}:d=0.3[v];[1:a]aresample=48000,adelay=500|500,volume=1.7,apad,atrim=0:{dur:.3f}[a]",
        "-map", "[v]", "-map", "[a]", "-t", f"{dur:.3f}", "-c:v", "libx264", "-crf", "17", "-c:a", "pcm_s16le", seg])
    segs.append(seg); t += dur; print(i, name or kind, round(dur, 1), flush=True)

# quiet original background music (made here)
beat, mus = 0.6, np.zeros(int(t * SR) + SR)
def add(at, fr, d, g, att):
    n = int(d * SR); x = np.arange(n) / SR; e = np.minimum(1, x / att) * np.minimum(1, (d - x) / (d * .5)); i0 = int(at * SR); m = min(n, len(mus) - i0)
    if m > 0: mus[i0:i0 + m] += (g * e * (np.sin(2 * np.pi * fr * x) + .25 * np.sin(4 * np.pi * fr * x)))[:m]
ch = [(110.0, [220, 261.6, 329.6]), (87.3, [174.6, 220, 261.6]), (130.8, [261.6, 329.6, 392]), (98.0, [196, 246.9, 293.7])]
at, k = 0.0, 0
while at < t:
    b, c = ch[k % 4]; add(at, b, beat * 4, .3, .05)
    for fr in c: add(at, fr, beat * 4, .09, .6)
    at += beat * 4; k += 1
mus = mus[:int(t * SR)] / np.abs(mus).max() * 0.09; mus[-2 * SR:] *= np.linspace(1, 0, 2 * SR)
mw = os.path.join(TMP, "music.wav"); sf.write(mw, mus, SR)
lst = os.path.join(TMP, "all.txt"); open(lst, "w").write("".join(f"file '{s.replace(chr(92), '/')}'\n" for s in segs))
out = os.path.join(OUT, "DotGlow-principle-YouTube.mp4")
ff(["-f", "concat", "-safe", "0", "-i", lst, "-i", mw, "-filter_complex", "[0:a][1:a]amix=inputs=2:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000[a]",
    "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out])
print("done %d:%02d" % (t // 60, t % 60), out)
