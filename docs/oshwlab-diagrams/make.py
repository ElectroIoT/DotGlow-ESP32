"""Diagrams for the OSHWLab project page:  python make.py  ->  *.svg  (render to PNG with render.py)."""
import os, html
HERE = os.path.dirname(os.path.abspath(__file__))
COL = {"mcu": ("#0f4a52", "#22d3ee"), "io": ("#242836", "#7b8499"), "pwr": ("#5a3a0c", "#ffab2e"), "dsp": ("#4a1822", "#ff4d5e"),
       "snd": ("#33265e", "#ae92ff"), "ext": ("#14472a", "#4ae883"), "dec": ("#4a4a10", "#f5f542")}


class Fig:
    def __init__(s, w, h, title):
        s.o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Segoe UI, Arial, sans-serif">',
               '<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0 0L10 5L0 10z" fill="#aeb4c0"/></marker></defs>',
               f'<defs><filter id="glow" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs><rect width="{w}" height="{h}" fill="#10131a"/>',
               f'<text x="{w/2}" y="40" font-size="26" font-weight="700" fill="#fff" text-anchor="middle">{title}</text>']

    def box(s, x, y, w, h, title, lines=(), kind="io", r=14):
        f, st = COL[kind]
        s.o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{st}" stroke-width="2.6" filter="url(#glow)"/>')
        ty = y + (26 if lines else h / 2 + 6)
        s.o.append(f'<text x="{x+w/2}" y="{ty}" font-size="20" font-weight="700" fill="#fff" text-anchor="middle">{html.escape(title)}</text>')
        for i, l in enumerate(lines):
            s.o.append(f'<text x="{x+w/2}" y="{ty+25+i*21}" font-size="15.5" fill="#b7bcc8" text-anchor="middle">{html.escape(l)}</text>')

    def diamond(s, cx, cy, w, h, t):
        s.o.append(f'<path d="M{cx} {cy-h/2}L{cx+w/2} {cy}L{cx} {cy+h/2}L{cx-w/2} {cy}Z" fill="{COL["dec"][0]}" stroke="{COL["dec"][1]}" stroke-width="2"/>')
        parts = t.split("|")
        for i, l in enumerate(parts):
            s.o.append(f'<text x="{cx}" y="{cy+4+i*16-(len(parts)-1)*8}" font-size="15" font-weight="700" fill="#fff" text-anchor="middle">{html.escape(l)}</text>')

    def arrow(s, pts, label="", col="#aeb4c0", lx=None, ly=None, dash=False):
        d = "M" + "L".join(f"{x} {y}" for x, y in pts)
        da = ' stroke-dasharray="7 5"' if dash else ""
        s.o.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="3" marker-end="url(#a)"{da}/>')
        if label:
            x, y = (lx, ly) if lx is not None else ((pts[0][0] + pts[1][0]) / 2, (pts[0][1] + pts[1][1]) / 2 - 8)
            s.o.append(f'<text x="{x}" y="{y}" font-size="16" fill="#ffd23c" text-anchor="middle">{html.escape(label)}</text>')

    def text(s, x, y, t, size=17, col="#9aa0ad", a="middle"):
        s.o.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{col}" text-anchor="{a}">{html.escape(t)}</text>')

    def save(s, name):
        s.o.append("</svg>")
        open(os.path.join(HERE, name + ".svg"), "w", encoding="utf-8").write("\n".join(s.o))


# 1 block diagram
f = Fig(1500, 860, "DotGlow V1: functional block diagram")
f.box(40, 120, 230, 110, "USB-C (5 V, data)", ["power + programming", "USBLC6 ESD protection"], "pwr")
f.box(40, 290, 230, 90, "5 V adapter input", ["optional, two SS34 diodes"], "pwr")
f.box(330, 205, 230, 120, "Power", ["+5 V rail", "XC6220 3.3 V regulator (1 A)", "power LED"], "pwr")
f.box(640, 130, 360, 360, "ESP32-S3-WROOM-1-N16R8", ["WiFi + Bluetooth LE", "native USB, 16 MB flash, 8 MB PSRAM", "", "firmware: clock, alarms, timer,",
      "stopwatch, web page, BLE service,", "GitHub / Bluetooth updates"], "mcu")
f.box(1090, 110, 370, 110, "74AHCT125 level shifter", ["3.3 V SPI to 5 V: DIN, CS, CLK"], "dsp")
f.box(1090, 260, 370, 110, "5-pin header to the display", ["VCC GND DIN CS CLK -> MAX7219 LED module", "4 to 16 modules chained"], "dsp")
f.box(1090, 410, 370, 100, "MAX98357A I2S amplifier", ["BCLK, LRC, DIN, SD (mute) -> 8 ohm speaker"], "snd")
f.box(640, 560, 230, 120, "Buttons", ["RESET (EN), BOOT (GPIO0)", "STOPWATCH (GPIO4)"], "io")
f.box(900, 560, 270, 120, "Sensors", ["LDR light (GPIO1), NTC (GPIO2)", "DHT22 header (GPIO13)", "I2C header (GPIO8 / 9)"], "io")
f.box(1210, 560, 250, 120, "Phone and network", ["Android app over Bluetooth", "NTP time, GitHub updates"], "ext")
f.box(330, 400, 230, 110, "Status", ["RGB LED, 16 test points"], "io")
f.arrow([(270, 175), (330, 240)]); f.arrow([(270, 335), (330, 290)]); f.arrow([(560, 265), (640, 265)], "3.3 V")
f.arrow([(1000, 190), (1090, 165)], "SPI"); f.arrow([(1275, 220), (1275, 260)])
f.arrow([(1000, 440), (1090, 460)], "I2S"); f.arrow([(755, 490), (755, 560)]); f.arrow([(950, 490), (950, 560)])
f.arrow([(1000, 505), (1210, 590)], "WiFi / BLE", "#4da3ff", 1130, 535)
f.arrow([(560, 455), (640, 400)])
f.text(750, 810, "5 V from USB-C also feeds the display and the amplifier directly. Full brightness can draw about 1 A: use a 5 V / 1 A charger or better.", 15)
f.save("1-block-diagram")

# 2 power tree
f = Fig(1500, 520, "Power tree and display supply")
f.box(60, 200, 220, 100, "USB-C 5 V", ["or 5 V adapter"], "pwr")
f.box(350, 200, 220, 100, "SS34 OR diodes", ["two sources, one rail"], "pwr")
f.box(640, 200, 200, 100, "+5 V rail", ["22 uF bulk"], "pwr")
f.box(930, 100, 240, 100, "XC6220B331 (3.3 V)", ["1 A LDO"], "pwr")
f.box(930, 330, 240, 100, "Display + amplifier", ["MAX7219 module, MAX98357A"], "dsp")
f.box(1260, 100, 190, 100, "ESP32-S3", ["+ sensors, logic"], "mcu")
f.box(1260, 330, 190, 100, "Speaker", ["8 ohm"], "snd")
f.arrow([(280, 250), (350, 250)]); f.arrow([(570, 250), (640, 250)]); f.arrow([(840, 230), (930, 160)]); f.arrow([(840, 270), (930, 370)])
f.arrow([(1170, 150), (1260, 150)], "3.3 V"); f.arrow([(1170, 380), (1260, 380)])
f.text(750, 480, "Display and amplifier take 5 V directly from the rail; only the logic runs from 3.3 V. The level shifter keeps the display signals at a clean 5 V.", 15)
f.save("2-power-tree")

# 3 firmware flow
f = Fig(1500, 900, "Firmware flow: boot and main loop")
f.box(80, 90, 240, 70, "Power on / reset", kind="io")
f.box(80, 200, 240, 70, "Safe mode check", ["crash counter"], "dec")
f.diamond(200, 330, 230, 90, "3 crashes?")
f.box(380, 295, 270, 70, "SAFE MODE", ["WiFi + update only"], "pwr")
f.box(80, 410, 240, 70, "Load settings", ["NVS"], "io")
f.box(40, 520, 320, 70, "Start display, WiFi, web, BLE", kind="mcu")
f.diamond(200, 650, 240, 90, "WiFi ok?")
f.box(380, 615, 270, 70, "SETUP MODE", ["hotspot DotGlow-XXXX + web page"], "pwr")
f.box(80, 740, 240, 70, "CLOCK MODE", ["NTP time, mDNS dotglow.local"], "mcu")
f.box(760, 120, 300, 90, "Main loop", ["no slow work in the handlers"], "mcu")
loops = [("Web server + BLE requests", "settings, play now, messages"), ("Alarms and timer", "start / stop ringing, sounds"),
         ("Buttons", "stopwatch, BOOT, snooze"), ("Pairing PIN / update progress", "shown on the display"),
         ("Draw the display", "digits, effects, scrolling text")]
for i, (a, b) in enumerate(loops):
    f.box(760, 250 + i * 110, 300, 80, a, [b], "io")
f.box(1150, 250, 290, 100, "Every night / on request", ["check GitHub for a new version"], "ext")
f.box(1150, 400, 290, 100, "New version?", ["download, restart to install"], "ext")
f.arrow([(200, 160), (200, 200)]); f.arrow([(200, 270), (200, 285)]); f.arrow([(315, 330), (380, 330)], "yes"); f.arrow([(200, 375), (200, 410)], "no")
f.arrow([(200, 480), (200, 520)]); f.arrow([(200, 590), (200, 605)]); f.arrow([(320, 650), (380, 650)], "no"); f.arrow([(200, 695), (200, 740)], "yes")
f.arrow([(320, 775), (700, 775), (700, 165), (760, 165)])
for i in range(4):
    f.arrow([(910, 330 + i * 110), (910, 360 + i * 110)])
f.arrow([(1060, 300), (1150, 300)]); f.arrow([(1295, 350), (1295, 400)])
f.save("3-firmware-flow")

# 4 pairing and update
f = Fig(1500, 700, "Pairing and updating")
f.text(750, 85, "Pairing with the Android app (Bluetooth LE Secure Connections)", 18, "#fff")
steps = [("App scans", "finds DotGlow-XXXX"), ("Clock shows PIN", "6 digits, on its own display"), ("User types PIN", "Android pairing request"),
         ("Encrypted link", "no account, no cloud"), ("Settings sent", "same commands as the web page")]
for i, (a, b) in enumerate(steps):
    f.box(40 + i * 290, 110, 250, 90, a, [b], ["io", "mcu", "io", "ext", "io"][i])
    if i < 4:
        f.arrow([(290 + i * 290, 155), (330 + i * 290, 155)])
f.text(750, 300, "Firmware update", 18, "#fff")
f.box(40, 330, 250, 90, "Check", ["GitHub release (WiFi)", "or app file (Bluetooth)"], "io")
f.diamond(430, 375, 220, 90, "newer than|installed?")
f.box(570, 330, 250, 90, "Download", ["checked with the GitHub root", "certificates"], "ext")
f.box(870, 330, 250, 90, "Write and restart", ["settings are kept"], "mcu")
f.box(1170, 330, 250, 90, "Clock runs new version", ["safe mode if it keeps crashing"], "pwr")
f.arrow([(290, 375), (320, 375)]); f.arrow([(540, 375), (570, 375)], "yes"); f.arrow([(820, 375), (870, 375)]); f.arrow([(1120, 375), (1170, 375)])
f.arrow([(430, 420), (430, 480)], "no"); f.box(330, 480, 200, 60, "Stay on this version", kind="io")
f.text(750, 620, "The app can also install a new board over USB, and the web flasher does the same from a browser.", 15)
f.save("4-pairing-and-update")
