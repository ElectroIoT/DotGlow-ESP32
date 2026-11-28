"""Concept drawings for the DotGlow speaker case (to scale, mm).

    python make_concepts.py        writes concept-a/b/c/d.svg and stack-and-latch.svg next to this file

Sizes come from photos of the real stack (see NOTES.md). Speaker size is an estimate until measured.
"""
from math import cos, pi, sin
from pathlib import Path

HERE = Path(__file__).resolve().parent

# ---- measured / assumed, mm ------------------------------------------------------------
DISP_W, DISP_H = 128, 32
MATRIX_T, PCB_T, GAP = 8.0, 1.6, 12.0          # LED block, each PCB, space between the two PCBs
CONN_T, PLUG_T = 6.5, 7.0                      # JST XA sockets, and the room the plugs and wires need
SPK_D, SPK_T = 45.0, 10.0                      # speaker: ESTIMATE from the photos
ACR_T, WALL, FRONT, BACK = 2.0, 2.4, 1.6, 2.4

CASE_W = 140
BAR_H = 40
BAR_D = 46
STACK = MATRIX_T + PCB_T + GAP + PCB_T + CONN_T                # 29.7 without plugs

C = dict(bg='#10131a', panel='#171b24', line='#2b3140', text='#e9ebf1', muted='#8d95a6', red='#ff3b3b',
         off='#3a1518', case='#23262d', case2='#2e323b', case3='#1a1c22', edge='#4b5160', acr='#0b0b0d',
         pcb='#1f7a4a', conn='#e8e4d8', spk='#0e0e10', cone='#2a2a2e', dim='#6fb7ff', accent='#ff3b3b')

DIGITS = [
    [0x0E, 0x11, 0x13, 0x15, 0x19, 0x11, 0x0E], [0x04, 0x0C, 0x04, 0x04, 0x04, 0x04, 0x0E],
    [0x0E, 0x11, 0x01, 0x02, 0x04, 0x08, 0x1F], [0x1F, 0x02, 0x04, 0x02, 0x01, 0x11, 0x0E],
    [0x02, 0x06, 0x0A, 0x12, 0x1F, 0x02, 0x02], [0x1F, 0x10, 0x1E, 0x01, 0x01, 0x11, 0x0E],
    [0x06, 0x08, 0x10, 0x1E, 0x11, 0x11, 0x0E], [0x1F, 0x01, 0x02, 0x04, 0x08, 0x08, 0x08],
    [0x0E, 0x11, 0x11, 0x0E, 0x11, 0x11, 0x0E], [0x0E, 0x11, 0x11, 0x0F, 0x01, 0x02, 0x0C],
]


def lit(time='12:45'):
    """Lit LED positions on the 32 x 8 grid."""
    on, xs = set(), [2, 8, 19, 25]
    for slot, ch in enumerate(time.replace(':', '')):
        for r, bits in enumerate(DIGITS[int(ch)]):
            for c in range(5):
                if bits & (0x10 >> c):
                    on.add((xs[slot] + c, r))
    for c in (15, 16):
        for r in (1, 2, 4, 5):
            on.add((c, r))
    on.update((x, 7) for x in range(19))
    return on


class Svg:
    def __init__(self, w, h):
        self.w, self.h, self.items = w, h, []

    def add(self, s):
        self.items.append(s)

    def rect(self, x, y, w, h, fill, r=0, stroke=None, sw=1, extra=''):
        st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r:.1f}" fill="{fill}"{st} {extra}/>')

    def circle(self, x, y, r, fill, stroke=None, sw=1, extra=''):
        st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
        self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}"{st} {extra}/>')

    def poly(self, pts, fill, stroke=None, sw=1, extra=''):
        st = f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"' if stroke else ''
        p = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
        self.add(f'<polygon points="{p}" fill="{fill}"{st} {extra}/>')

    def line(self, x1, y1, x2, y2, stroke, sw=1, extra=''):
        self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')

    def text(self, x, y, s, size=14, fill=None, anchor='start', weight=400, extra=''):
        s = s.replace('&', '&amp;').replace('<', '&lt;')
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill or C["text"]}" text-anchor="{anchor}" '
                 f'font-weight="{weight}" {extra}>{s}</text>')

    def dim(self, x1, y1, x2, y2, label, off=0):
        """Dimension line, horizontal or vertical, pushed off by `off` px."""
        col = C['dim']
        if abs(y1 - y2) < 0.5:
            y = y1 + off
            self.line(x1, y1, x1, y + (4 if off > 0 else -4), col, 0.7)
            self.line(x2, y2, x2, y + (4 if off > 0 else -4), col, 0.7)
            self.line(x1, y, x2, y, col, 1, 'marker-start="url(#a)" marker-end="url(#a)"')
            self.text((x1 + x2) / 2, y - 5 if off < 0 else y + 15, label, 12.5, col, 'middle', 600)
        else:
            x = x1 + off
            self.line(x1, y1, x + (4 if off > 0 else -4), y1, col, 0.7)
            self.line(x2, y2, x + (4 if off > 0 else -4), y2, col, 0.7)
            self.line(x, y1, x, y2, col, 1, 'marker-start="url(#a)" marker-end="url(#a)"')
            tx = x + 7 if off > 0 else x - 7
            self.text(tx, (y1 + y2) / 2 + 4, label, 12.5, col, 'start' if off > 0 else 'end', 600)

    def save(self, path):
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}" '
                'font-family="Segoe UI, Arial, sans-serif">'
                '<defs><marker id="a" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
                f'<path d="M1 2 L9 5 L1 8 Z" fill="{C["dim"]}"/></marker></defs>')
        path.write_text(head + ''.join(self.items) + '</svg>\n', encoding='utf-8')
        print(path.name)


def panel(s, x, y, w, h, title):
    s.rect(x, y, w, h, C['panel'], 14, C['line'])
    s.text(x + 18, y + 28, title.upper(), 13, C['muted'], weight=700, extra='letter-spacing="1.5"')


def leds(s, put, scale):
    """The 32 x 8 matrix. put(mm_x, mm_y_from_top) -> pixel position inside the 128 x 32 window."""
    on = lit()
    for row in range(8):
        for col in range(32):
            x, y = put(col * 4 + 2, row * 4 + 2)
            if (col, row) in on:
                s.circle(x, y, 2.6 * scale, C['red'], extra='opacity="0.28"')
                s.circle(x, y, 1.5 * scale, '#ff5b52')
            else:
                s.circle(x, y, 1.35 * scale, C['off'])


# ---- views -------------------------------------------------------------------------------

def front_bar(s, x0, y0, k, h=BAR_H):
    """Front of the display bar with its smoked window; returns nothing."""
    s.rect(x0, y0, CASE_W * k, h * k, C['case'], 5 * k, C['edge'])
    wx, wy = x0 + (CASE_W - 132) / 2 * k, y0 + (h - 35) / 2 * k
    s.rect(wx, wy, 132 * k, 35 * k, C['acr'], 2 * k)
    leds(s, lambda mx, my: (wx + (mx + 2) * k, wy + (my + 1.5) * k), k)


def section(s, x0, base, k, body, extra):
    """Side section: z (depth) to the right, h (height) up from `base`. body = outline points (z, h)."""
    def P(z, h):
        return x0 + z * k, base - h * k
    s.poly([P(*p) for p in body], C['case3'], C['edge'], 2)
    extra(P)


def stack(s, P, h0, k):
    """Acrylic, LED block, two PCBs, sockets and plug room; h0 = bottom of the 32 mm display."""
    z = FRONT

    def box(z0, t, lo, hi, fill, stroke=None):
        x, y = P(z0, h0 + hi)
        s.rect(x, y, t * k, (hi - lo) * k, fill, 1, stroke)
    box(z, ACR_T, -1.5, 33.5, '#3d3f46')
    z += ACR_T + 0.4
    box(z, MATRIX_T, 0, 32, '#e9e7e2')
    z += MATRIX_T
    box(z, PCB_T, 0.4, 31.5, C['pcb'])
    z_disp_back = z + PCB_T
    z = z_disp_back
    for lo in (2, 27):
        box(z, GAP, lo, lo + 2.6, '#222')
    z += GAP
    box(z, PCB_T, 0.4, 31.5, '#2a9d63')
    z += PCB_T
    box(z, CONN_T, 1.5, 9, C['conn'])
    box(z, 2.2, 14, 26, '#444')
    x, y = P(z + CONN_T, h0 + 9)
    s.rect(x, y, PLUG_T * k, 7.5 * k, 'none', 2, '#ffd166', 1, 'stroke-dasharray="4 3"')
    # the two snap latches behind the display PCB
    for h, d in ((33.6, -1), (-1.6, 1)):
        zs, ze = 3.0, z_disp_back + 1.2
        s.poly([P(zs, h0 + h), P(ze, h0 + h), P(ze, h0 + h + 1.9 * d), P(z_disp_back + 0.05, h0 + h + 1.9 * d),
                P(z_disp_back + 0.05, h0 + h + 1.2 * d), P(zs, h0 + h + 1.2 * d)], C['accent'])


def speaker_side(s, P, k, z0, h0, axis):
    """Speaker seen from the side. axis 'v' = lying flat firing down, 'z' = standing, firing to the front."""
    if axis == 'v':     # z0..z0+D wide, h0..h0+T tall
        s.poly([P(z0, h0), P(z0 + SPK_D, h0), P(z0 + SPK_D - 3, h0 + 4), P(z0 + SPK_D - 12, h0 + SPK_T),
                P(z0 + 12, h0 + SPK_T), P(z0 + 3, h0 + 4)], C['spk'], C['edge'])
        s.line(*P(z0 + 4, h0 + 0.8), *P(z0 + SPK_D - 4, h0 + 0.8), C['cone'], 3)
    else:               # z0..z0+T deep, h0..h0+D tall
        s.poly([P(z0, h0), P(z0, h0 + SPK_D), P(z0 + 4, h0 + SPK_D - 3), P(z0 + SPK_T, h0 + SPK_D - 12),
                P(z0 + SPK_T, h0 + 12), P(z0 + 4, h0 + 3)], C['spk'], C['edge'])
        s.line(*P(z0 + 0.8, h0 + 4), *P(z0 + 0.8, h0 + SPK_D - 4), C['cone'], 3)


def iso(x0, y0, k, a=0.55, b=0.34):
    """Projection of (x across, h up, z deep) to the page."""
    return lambda x, h, z: (x0 + (x + a * z) * k, y0 - (h + b * z) * k)


def extrude(s, Q, profile, x1, x2, colours, a=0.55, b=0.34):
    """A prism: `profile` (z, h) runs front-bottom -> up -> back -> bottom, stretched from x1 to x2."""
    faces = []
    n = len(profile)
    for i in range(n):
        (z1, h1), (z2, h2) = profile[i], profile[(i + 1) % n]
        nz, nh = -(h2 - h1), (z2 - z1)
        if b * nh - nz <= 1e-6:
            continue
        front = abs(nh) < abs(nz)
        faces.append(((z1 + z2) / 2, [Q(x1, h1, z1), Q(x2, h1, z1), Q(x2, h2, z2), Q(x1, h2, z2)],
                      colours[0] if front else colours[1]))
    for _, pts, col in sorted(faces, key=lambda f: -f[0]):
        s.poly(pts, col, C['edge'], 1)
    s.poly([Q(x2, h, z) for z, h in profile], colours[2], C['edge'], 1)


def window_on_face(s, Q, k, h_bottom):
    """Smoked window and LEDs on an upright front face (z = 0)."""
    pts = [Q(4, h_bottom + 2.5, 0), Q(136, h_bottom + 2.5, 0), Q(136, h_bottom + 37.5, 0), Q(4, h_bottom + 37.5, 0)]
    s.poly(pts, C['acr'])
    leds(s, lambda mx, my: Q(6 + mx, h_bottom + 36 - my, 0), k)


def sheet(letter, name, tagline, size_text, good, bad):
    s = Svg(1600, 1000)
    s.rect(0, 0, 1600, 1000, C['bg'])
    s.circle(46, 46, 24, C['accent'])
    s.text(46, 55, letter, 26, '#fff', 'middle', 800)
    s.text(86, 44, name, 30, weight=800)
    s.text(86, 68, tagline, 15, C['muted'])
    s.text(1572, 44, size_text, 18, C['text'], 'end', 700)
    s.text(1572, 68, 'width x height x depth, mm', 13, C['muted'], 'end')
    panel(s, 24, 92, 940, 500, '3/4 view')
    panel(s, 984, 92, 592, 500, 'Side section (red = snap latches)')
    panel(s, 24, 612, 700, 364, 'Front')
    panel(s, 744, 612, 832, 364, 'Why / why not')
    for i, (mark, col, lines) in enumerate((('+', '#35d07f', good), ('-', '#ffb454', bad))):
        x = 772 + i * 410
        for j, t in enumerate(lines):
            s.text(x, 678 + j * 44, mark, 22, col, weight=800)
            for n, part in enumerate(t.split('|')):
                s.text(x + 22, 676 + j * 44 + n * 17, part, 14.5)
    s.text(772, 955, 'Speaker drawn as 45 mm x 10 mm: an estimate from your photos, please measure it.', 13.5, '#ffd166')
    return s


# ---- concept A: slim block, speaker fires down ------------------------------------------

def concept_a():
    base_h, feet, D = 23, 5, 54
    H = feet + base_h + BAR_H
    s = sheet('A', 'Slim Block', 'One clean box. The speaker lies flat in the base and plays down onto the desk.',
              f'{CASE_W} x {H} x {D}', [
                  'Cleanest front: only the display', 'Low and stable on a desk or shelf',
                  'Desk reflects the sound: fuller|bass than the bare speaker', 'Button, sensor and power on|top and back, out of sight'],
              ['Least direct sound', 'Needs 5 mm feet; a soft cloth|under it muffles the sound', 'Deepest of the upright designs'])
    prof = [(0, feet), (0, H - 4), (4, H), (D - 8, H), (D, H - 8), (D, feet)]
    Q = iso(190, 520, 4.1)
    for x, z in ((8, D - 8), (122, D - 8), (8, 4), (122, 4)):
        s.poly([Q(x, 0, z), Q(x + 10, 0, z), Q(x + 10, feet, z), Q(x, feet, z)], '#0c0d10', C['edge'])
    extrude(s, Q, prof, 0, CASE_W, (C['case'], C['case2'], C['case3']))
    window_on_face(s, Q, 4.1, feet + base_h)
    s.line(*Q(4, feet + base_h, 0), *Q(136, feet + base_h, 0), C['accent'], 3)
    for t in (0.5,):
        x, y = Q(CASE_W / 2, feet + base_h * t, 0)
        s.text(x, y + 5, 'DotGlow', 17, C['muted'], 'middle', 700, 'letter-spacing="4"')
    x, y = Q(104, H, 22)
    s.circle(x, y, 17, C['accent'], '#fff', 1.5)
    s.text(x + 28, y - 10, 'snooze / stopwatch button', 13, C['muted'])
    # front
    x0, base, k = 90, 944, 3.9
    front_bar(s, x0, base - H * k, k)
    s.rect(x0, base - (feet + base_h) * k, CASE_W * k, base_h * k, C['case3'], 8, C['edge'])
    s.line(x0 + 8, base - (feet + base_h) * k, x0 + CASE_W * k - 8, base - (feet + base_h) * k, C['accent'], 3)
    s.text(x0 + CASE_W * k / 2, base - (feet + base_h / 2) * k + 5, 'DotGlow', 16, C['muted'], 'middle', 700, 'letter-spacing="4"')
    for x in (10, 120):
        s.rect(x0 + x * k, base - feet * k, 10 * k, feet * k, '#0c0d10', 3, C['edge'])
    s.dim(x0, base - H * k, x0 + CASE_W * k, base - H * k, f'{CASE_W}', -16)
    s.dim(x0, base - H * k, x0, base, f'{H}', -18)
    # section
    def inside(P):
        stack(s, P, feet + base_h + 4, k2)
        s.rect(*P(3, feet + base_h + 1.2), (D - 6) * k2, 1.8 * k2, C['edge'])
        speaker_side(s, P, k2, (D - SPK_D) / 2, feet + 2.4, 'v')
        for z in range(10, 46, 6):
            s.rect(*P(z, feet + 2.4), 3.2 * k2, 2.4 * k2, C['bg'])
        s.text(*P(D / 2, feet + 17), 'sound chamber', 12.5, C['muted'], 'middle')
        for z in (12, 27, 42):
            s.line(*P(z, feet - 0.3), *P(z, 0.6), '#ffd166', 1.6)
        x, y = P(D, feet + base_h + 16)
        s.rect(x - 6, y, 14, 30, '#777', 2)
        s.text(x - 10, y + 20, 'power', 12.5, C['muted'], 'end')
        x, y = P(20, H)
        s.rect(x, y - 12, 12 * k2, 12, C['accent'], 3)
    k2 = 5.4
    section(s, 1100, 540, k2, prof, inside)
    s.dim(1100, 540, 1100 + D * k2, 540, f'{D}', 14)
    s.dim(1100, 540 - H * k2, 1100, 540, f'{H}', -20)
    s.save(HERE / 'concept-a.svg')


# ---- concept B: retro radio, speaker faces you ------------------------------------------

B_TEXT = ('B', 'Retro Radio', 'Display on top, round speaker below it facing you behind a slotted grille.',
          ['Loudest and clearest: alarms|come straight at you', 'Simplest print: flat front,|no supports',
           'Room inside for wires, a sensor|or a battery later', 'Sealed speaker chamber is easy'],
          ['Tallest: more than twice the|display height', 'Looks like a radio more than|a slim clock', 'Uses the most filament'])
D_TEXT = ('D', 'Budget Radio', 'Design B made cheaper: your speaker, two printed parts, no screws, no acrylic.',
          ['Uses your speaker: nothing|new to buy', 'Two prints: shell and slide-in|back, no supports, no screws',
           'Front skin printed in one with|the shell: no acrylic to cut', 'About 120 g of PETG (rough|estimate, about Rs 110)'],
          ['The printed skin dims the LEDs:|print a small test strip first', 'Skin shows faint print lines',
           'Same height as a small radio'])


def concept_b(name='b', text=B_TEXT, D=BAR_D, spk_zone=53):
    feet = 3
    H = feet + spk_zone + BAR_H
    letter, title, tagline, good, bad = text
    s = sheet(letter, title, tagline, f'{CASE_W} x {H} x {D}', good, bad)
    prof = [(0, feet), (0, H - 6), (6, H), (D, H), (D, feet)]
    Q = iso(200, 540, 3.9)
    for x, z in ((8, D - 8), (122, D - 8), (8, 4), (122, 4)):
        s.poly([Q(x, 0, z), Q(x + 10, 0, z), Q(x + 10, feet, z), Q(x, feet, z)], '#0c0d10', C['edge'])
    extrude(s, Q, prof, 0, CASE_W, (C['case'], C['case2'], C['case3']))
    window_on_face(s, Q, 3.9, feet + spk_zone)
    cx, cz = CASE_W / 2, feet + spk_zone / 2
    for i in range(-7, 8):
        h = i * 3.3
        half = (23.5 ** 2 - h ** 2) ** 0.5
        s.line(*Q(cx - half, cz + h, 0), *Q(cx + half, cz + h, 0), '#07080a', 6.5, 'stroke-linecap="round"')
    ring = [Q(cx + 27 * cos(t / 40 * 2 * pi), cz + 25.5 * sin(t / 40 * 2 * pi), 0) for t in range(40)]
    s.poly(ring, 'none', C['accent'], 2.5)
    x, y = Q(112, H, 22)
    s.circle(x, y, 16, C['accent'], '#fff', 1.5)
    # front
    x0, base, k = 210, 952, 3.05
    s.rect(x0, base - H * k, CASE_W * k, (H - feet) * k, C['case'], 18, C['edge'])
    front_bar(s, x0, base - H * k, k)
    cxp, cyp = x0 + cx * k, base - cz * k
    s.circle(cxp, cyp, 25.5 * k, 'none', C['accent'], 2.5)
    for i in range(-7, 8):
        h = i * 3.3
        half = (23 ** 2 - h ** 2) ** 0.5
        s.line(cxp - half * k, cyp - h * k, cxp + half * k, cyp - h * k, '#07080a', 5, 'stroke-linecap="round"')
    for x in (10, 120):
        s.rect(x0 + x * k, base - feet * k, 10 * k, feet * k, '#0c0d10', 2, C['edge'])
    s.dim(x0, base - H * k, x0 + CASE_W * k, base - H * k, f'{CASE_W}', -12)
    s.dim(x0, base - H * k, x0, base, f'{H}', -18)
    # section
    k2 = 4.3

    def inside(P):
        stack(s, P, feet + spk_zone + 4, k2)
        s.rect(*P(2, feet + spk_zone + 1), 36 * k2, 1.8 * k2, C['edge'])
        speaker_side(s, P, k2, FRONT + 1.4, feet + 4, 'z')
        for i in range(-7, 8, 2):
            s.rect(*P(0, cz + i * 3.3 + 1), FRONT * k2, 2.2 * k2, C['bg'])
        s.rect(*P(26, feet + spk_zone - 1), 1.8 * k2, (spk_zone - 3) * k2, C['edge'])
        s.text(*P(19.5, feet + 24), 'chamber', 12.5, C['muted'], 'middle')
        x, y = P(D, feet + 18)
        s.rect(x - 6, y, 14, 28, '#777', 2)
        s.text(x - 10, y + 44, 'power', 12.5, C['muted'], 'end')
        x, y = P(18, H)
        s.rect(x, y - 11, 12 * k2, 11, C['accent'], 3)
    section(s, 1170, 552, k2, prof, inside)
    s.dim(1170, 552, 1170 + D * k2, 552, f'{D}', 12)
    s.dim(1170, 552 - H * k2, 1170, 552, f'{H}', -20)
    s.save(HERE / f'concept-{name}.svg')


# ---- concept C: floating bar on a round speaker pod -------------------------------------

def concept_c():
    pod_d, pod_h, neck = 58, 26, 7
    H = pod_h + neck + BAR_H
    D = max(BAR_D, pod_d)
    s = sheet('C', 'Floating Pod', 'A slim display bar that seems to float on a round speaker with a ring of sound slots.',
              f'{CASE_W} x {H} x {D}', [
                  'Most striking look: bar floats,|glowing red ring under it', 'Sound spreads all around (360|degrees) through the slot ring',
                  'Smallest-looking from the front', 'Pod and bar print separately, so|two colours without painting'],
              ['Narrow foot: can be knocked,|pod needs a weight inside', 'Wires must pass through a|18 mm wide neck', 'Two or three parts to join'])
    bar = [(0, 0), (0, BAR_H - 5), (5, BAR_H), (BAR_D - 6, BAR_H), (BAR_D, BAR_H - 6), (BAR_D, 5), (BAR_D - 5, 0)]
    Q = iso(190, 520, 4.1)
    # pod: a level cylinder under the middle of the bar
    cx = CASE_W / 2
    px, py = Q(cx, 0, BAR_D * 0.22)
    rx = pod_d / 2 * 4.1 * 1.08
    ry = rx * 0.27
    top = py - pod_h * 4.1

    def oval(y, r, fill, stroke=None, sw=1, extra=''):
        st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
        s.add(f'<ellipse cx="{px:.1f}" cy="{y:.1f}" rx="{r:.1f}" ry="{r * ry / rx:.1f}" fill="{fill}"{st} {extra}/>')
    oval(py, rx, C['case3'], C['edge'])
    s.rect(px - rx, top, 2 * rx, py - top, C['case'])
    for side in (-rx, rx):
        s.line(px + side, top, px + side, py, C['edge'], 1)
    for i in range(1, 30):
        a = pi * i / 30
        x, dy = px - rx * cos(a), ry * sin(a)
        s.line(x, py - 11 * 4.1 + dy, x, py - 4 * 4.1 + dy, '#050506', 1.5 + 4 * sin(a), 'stroke-linecap="round"')
    oval(top, rx, C['case2'], C['edge'])
    oval(top, rx * 0.72, C['accent'], None, 1, 'opacity="0.35"')
    oval(top, rx * 0.55, C['case3'], C['accent'], 3)
    s.rect(px - 9 * 4.1, top - neck * 4.1 - 6, 18 * 4.1, neck * 4.1 + 6, C['case3'], 3, C['edge'])
    lifted = [(z, h + pod_h + neck) for z, h in bar]
    extrude(s, Q, lifted, 0, CASE_W, (C['case'], C['case2'], C['case3']))
    window_on_face(s, Q, 4.1, pod_h + neck)
    x, y = Q(108, H, 22)
    s.circle(x, y, 16, C['accent'], '#fff', 1.5)
    # front
    x0, base, k = 90, 944, 3.9
    pw = pod_d * k
    px = x0 + (CASE_W * k - pw) / 2
    s.rect(px, base - pod_h * k, pw, pod_h * k, C['case'], 12, C['edge'])
    for i in range(10):
        s.rect(px + 18 + i * (pw - 40) / 9, base - 11 * k, 5, 7 * k, '#050506', 2.5)
    s.rect(x0 + (CASE_W / 2 - 9) * k, base - (pod_h + neck) * k, 18 * k, neck * k, C['case3'])
    s.line(px + 30, base - pod_h * k - 3, px + pw - 30, base - pod_h * k - 3, C['accent'], 4)
    front_bar(s, x0, base - H * k, k)
    s.dim(x0, base - H * k, x0 + CASE_W * k, base - H * k, f'{CASE_W}', -14)
    s.dim(x0, base - H * k, x0, base, f'{H}', -18)
    s.dim(px, base, px + pw, base, f'pod {pod_d}', 8)
    # section
    k2 = 5.2
    off = (pod_d - BAR_D) / 2

    def P(z, h):
        return 1120 + z * k2, 540 - h * k2
    s.poly([P(0, 2), P(0, pod_h), P(pod_d, pod_h), P(pod_d, 2), P(pod_d - 2.5, 0), P(2.5, 0)], C['case3'], C['edge'], 2)
    s.rect(*P(pod_d / 2 - 9, pod_h + neck), 18 * k2, neck * k2, C['case2'], 0, C['edge'])
    s.poly([P(z + off, h + pod_h + neck) for z, h in bar], C['case3'], C['edge'], 2)
    stack(s, lambda z, h: P(z + off, h), pod_h + neck + 4, k2)
    speaker_side(s, P, k2, (pod_d - SPK_D) / 2, 11.5, 'v')
    for z in (0, pod_d - 2.4):
        s.rect(*P(z, 10.5), 2.4 * k2, 6.5 * k2, C['bg'])
    s.rect(*P(14, 6), 30 * k2, 3.5 * k2, '#555b66', 3)
    s.text(*P(pod_d / 2, 3), 'steel weight', 12, C['muted'], 'middle')
    s.poly([P(pod_d / 2 - 12, 9.5), P(pod_d / 2, 7), P(pod_d / 2 + 12, 9.5)], C['edge'])
    s.line(*P(pod_d / 2, 21.5), *P(pod_d / 2, pod_h + neck + 3), C['accent'], 2, 'stroke-dasharray="5 3"')
    x, y = P(off + 18, H)
    s.rect(x, y - 12, 12 * k2, 12, C['accent'], 3)
    s.dim(1120, 540, 1120 + pod_d * k2, 540, f'{pod_d}', 14)
    s.dim(1120, 540 - H * k2, 1120, 540, f'{H}', -20)
    s.save(HERE / 'concept-c.svg')


# ---- measurement sheet + latch detail ----------------------------------------------------

def stack_and_latch():
    s = Svg(1600, 900)
    s.rect(0, 0, 1600, 900, C['bg'])
    s.text(36, 48, 'Measured stack and the display latch', 30, weight=800)
    s.text(36, 74, 'From your 7 photos, read against the ruler. Allow about 1 mm; speaker needs a caliper.', 15, C['muted'])
    panel(s, 24, 96, 960, 780, 'Side view of your assembly (mm)')
    k, x0, base = 13, 180, 640

    def P(z, h):
        return x0 + z * k, base - h * k
    parts = [(0, 8, 0, 32, '#e9e7e2', 'LED matrix', 8), (8, 1.6, 0.4, 31.5, C['pcb'], 'display PCB', 1.6),
             (21.6, 1.6, 0.4, 31.5, '#2a9d63', 'DotGlow PCB', 1.6), (23.2, 6.5, 1.5, 12, C['conn'], 'JST sockets', 6.5)]
    for z, t, lo, hi, col, _, _ in parts:
        s.rect(*P(z, hi), t * k, (hi - lo) * k, col, 2, C['edge'])
    for lo in (2, 27):
        s.rect(*P(9.6, lo + 2.6), 12 * k, 2.6 * k, '#222', 1, C['edge'])
    s.rect(*P(29.7, 12), 7 * k, 10.5 * k, 'none', 4, '#ffd166', 1.5, 'stroke-dasharray="6 4"')
    s.text(*P(33.2, 6), 'plugs', 14, '#ffd166', 'middle')
    for z, label, h in ((4, 'LED matrix', 17), (8.8, 'display PCB', -2.3), (22.4, 'DotGlow PCB', -2.3), (27, 'sockets', 13.5)):
        s.text(*P(z, h), label, 14, C['text'] if label != 'LED matrix' else '#333', 'middle', 600)
    for z1, z2, h, label in ((0, 8, 34, '8'), (9.6, 21.6, 34, 'gap 12'), (0, 23.2, 37, '23 to 26'), (0, 29.7, 38.4, '30 to 32 without plugs')):
        s.dim(*P(z1, h), *P(z2, h), label, -4)
    s.dim(*P(0, -4), *P(37, -4), 'inside depth needed: 38', 14)
    s.dim(*P(0, 32), *P(0, 0), '32', -20)
    s.text(44, 800, 'Front view: 128 x 32 (4 modules of 32 x 32). PCBs 128 x 31.1.', 16)
    s.text(44, 828, 'Long screws now reach about 36 mm: use 12 mm M3 spacers and short screws instead.', 16, '#ffb454')
    s.text(44, 856, 'Speaker: round, about 40 to 47 across and 9 to 11 deep, two wires to U5.', 16, '#ffd166')
    panel(s, 1004, 96, 572, 780, 'Snap latch (4 pieces: 2 top, 2 bottom)')
    k, x0, base = 30, 1070, 560

    def Q(z, h):
        return x0 + z * k, base - h * k
    s.rect(*Q(0, 8.4), 1.6 * k, 11 * k, C['case2'], 2, C['edge'])
    s.poly([Q(1.6, 7.4), Q(12.4, 7.4), Q(12.4, 5.4), Q(11.6, 4.6), Q(10.9, 5.4), Q(10.9, 6.2), Q(1.6, 6.2)], C['accent'], '#fff', 1.2)
    s.rect(*Q(1.6, 8.4), 11.4 * k, 0.5 * k, C['case2'], 0, C['edge'])
    s.rect(*Q(2.0, 5.9), 7.2 * k, 8.5 * k, '#e9e7e2', 2)
    s.rect(*Q(9.2, 5.9), 1.6 * k, 8.5 * k, C['pcb'], 1)
    s.text(*Q(5.6, 1.5), 'LED matrix', 16, '#333', 'middle', 700)
    s.text(*Q(11.6, -0.5), 'display PCB', 14, C['text'])
    s.text(*Q(5.5, 11.0), 'top wall of the case', 14, C['muted'], 'middle')
    s.dim(*Q(1.6, 7.4), *Q(12.4, 7.4), 'arm 11', -62)
    for j, t in enumerate((
            'The display pushes in from the back and clicks.',
            'Arm 1.2 thick, 8 wide; hook 0.8 over the PCB edge.',
            '45 degree ramp in, flat face holds it.',
            'Bend an arm out with a small screwdriver to remove.',
            'Placed 32 and 96 mm from the left end, clear of the',
            'headers at both ends. Check no chip sits at the edge.',
            'Print the shell in PETG (PLA arms may crack).')):
        s.text(1034, 690 + j * 25, t, 15.5)
    s.save(HERE / 'stack-and-latch.svg')


if __name__ == '__main__':
    concept_a()
    concept_b()
    concept_c()
    concept_b('d', D_TEXT, D=42, spk_zone=51)
    stack_and_latch()
