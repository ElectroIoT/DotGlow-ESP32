"""Case W: design B with a pine frame (planks 40 wide x 6 thick) and 3D printed inner parts.

    python make_wood.py        writes concept-wood.svg next to this file

x left to right seen from the front, h up from the desk, z from the front face to the back (mm).
"""
from make_concepts import C, HERE, Svg, leds, panel

T, W_WOOD = 6, 40                     # plank thickness, plank width (= frame depth)
IN_W, IN_H = 130, 84                  # inside the frame: 128 mm boards + 1 mm each side
OUT_W, OUT_H = IN_W + 2 * T, IN_H + 2 * T
FEET, BACK = 3, 2
BAY = 49                              # speaker bay height; the display bay is the rest
SPK_H = FEET + T + BAY / 2
DISP_H = FEET + T + BAY + 1.6 + 16.7  # centre of the display

WOOD, WOOD_TOP, WOOD_SIDE, GRAIN, ENDG = '#d9ac6e', '#e6bd81', '#bd8d52', '#a87740', '#c4935a'
PRINT, PRINT2, BRK = '#22252b', '#2d313a', '#4aa3ff'


def proj(x0, y0, k, a=0.5, b=0.32):
    return lambda x, h, z: (x0 + (x + a * z) * k, y0 - (h + b * z) * k)


def plank(s, Q, x1, x2, h1, h2, z1, z2, along):
    """A wooden block: front, top and right faces, with grain running along 'x' or 'h'."""
    front = [Q(x1, h1, z1), Q(x2, h1, z1), Q(x2, h2, z1), Q(x1, h2, z1)]
    top = [Q(x1, h2, z1), Q(x2, h2, z1), Q(x2, h2, z2), Q(x1, h2, z2)]
    right = [Q(x2, h1, z1), Q(x2, h1, z2), Q(x2, h2, z2), Q(x2, h2, z1)]
    s.poly(right, ENDG if along == 'x' else WOOD_SIDE, '#6d4a25', 1)
    s.poly(top, WOOD_TOP, '#6d4a25', 1)
    s.poly(front, WOOD, '#6d4a25', 1)
    if z2 == z1:
        a, b = ((x1 + 4, (h1 + h2) / 2), (x2 - 6, (h1 + h2) / 2)) if along == 'x' else (((x1 + x2) / 2, h1 + 3), ((x1 + x2) / 2, h2 - 4))
        s.line(*Q(a[0], a[1], z1), *Q(b[0], b[1], z1), GRAIN, 1, 'opacity="0.8"')
        return
    if along == 'x':
        for t, wob in ((0.2, 0.5), (0.45, -0.4), (0.7, 0.3), (0.9, -0.3)):      # top face
            z = z1 + (z2 - z1) * t
            pts = [Q(x1 + (x2 - x1) * i / 12, h2, z + wob * (1 if i % 4 < 2 else -1)) for i in range(13)]
            s.add('<polyline fill="none" stroke="%s" stroke-width="1" opacity="0.75" points="%s"/>'
                  % (GRAIN, ' '.join('%.1f,%.1f' % p for p in pts)))
        s.line(*Q(x1 + 4, (h1 + h2) / 2, z1), *Q(x2 - 6, (h1 + h2) / 2 + 0.6, z1), GRAIN, 1, 'opacity="0.7"')
        cx, cy = Q(x2, (h1 + h2) / 2, (z1 + z2) / 2)                          # growth rings on the end
        for r in (4, 9, 15):
            s.add(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{r}" ry="{r * 0.28:.1f}" fill="none" stroke="#8a5c2c" '
                  f'stroke-width="0.8" transform="rotate(-32 {cx:.1f} {cy:.1f})" opacity="0.7"/>')
    else:
        for t in (0.22, 0.5, 0.78):
            z = z1 + (z2 - z1) * t
            s.line(*Q(x2, h1 + 1, z), *Q(x2, h2 - 2, z + 1.2), GRAIN, 1, 'opacity="0.75"')
        s.line(*Q((x1 + x2) / 2, h1 + 3, z1), *Q((x1 + x2) / 2 + 0.7, h2 - 4, z1), GRAIN, 1, 'opacity="0.7"')


def front_panel(s, Q, k, x1, h1, z):
    """The printed black front: LED window above, speaker slots and light sensor below."""
    P = lambda x, h: Q(x1 + x, h1 + h, z)
    s.poly([P(0, 0), P(IN_W, 0), P(IN_W, IN_H), P(0, IN_H)], PRINT, C['edge'], 1)
    top = BAY + 1.6 + 33.2
    s.poly([P(0.5, top - 33), P(129.5, top - 33), P(129.5, top), P(0.5, top)], C['acr'])
    leds(s, lambda mx, my: P(1 + mx, top - 0.5 - my), k)
    cx, cz = IN_W / 2, BAY / 2
    for i in range(-6, 7):
        h = i * 3.4
        half = (22.5 ** 2 - h ** 2) ** 0.5
        s.line(*P(cx - half, cz + h), *P(cx + half, cz + h), '#060708', 1.35 * k, 'stroke-linecap="round"')
    ring = [P(cx + 25 * c, cz + 23.8 * sn) for c, sn in _circle()]
    s.poly(ring, 'none', C['accent'], 2)
    s.circle(*P(113, 33), 2.6 * k, '#3a2f12', '#ffd166', 2)


def _circle():
    from math import cos, pi, sin
    return [(cos(i / 40 * 2 * pi), sin(i / 40 * 2 * pi)) for i in range(40)]


def switch(s, Q, k, h):
    x, y = Q(108, h, 30)
    s.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{7 * k:.1f}" ry="{3.3 * k:.1f}" fill="#111" stroke="#555"/>')
    s.add(f'<ellipse cx="{x:.1f}" cy="{y - 2.2 * k:.1f}" rx="{5.6 * k:.1f}" ry="{2.6 * k:.1f}" fill="{C["accent"]}" stroke="#fff"/>')


def bracket_front(s, P, k, x, h, fx, fh):
    """An L corner bracket seen from the front; fx / fh = which way the legs point."""
    leg, t = 16, 3
    pts = [(0, 0), (leg * fx, 0), (leg * fx, t * fh), (t * fx, t * fh), (t * fx, leg * fh), (0, leg * fh)]
    s.poly([P(x + a, h + b) for a, b in pts], BRK, '#fff', 1)


def main():
    s = Svg(1600, 1100)
    s.rect(0, 0, 1600, 1100, C['bg'])
    s.circle(46, 46, 24, '#c4935a')
    s.text(46, 55, 'W', 26, '#fff', 'middle', 800)
    s.text(86, 44, 'Pine Radio: wood frame, printed face', 30, weight=800)
    s.text(86, 68, 'Your 40 x 6 mm pine planks make the box; only the black face, back and brackets are printed.', 15, C['muted'])
    s.text(1576, 44, f'{OUT_W} x {OUT_H + FEET} x {W_WOOD + BACK}', 20, anchor='end', weight=800)
    s.text(1576, 68, 'width x height x depth, mm', 13, C['muted'], 'end')

    # ---- 3/4 view ----------------------------------------------------------------
    panel(s, 24, 92, 900, 560, '3/4 view')
    k = 4.5
    Q = proj(120, 628, k)
    for x in (8, OUT_W - 20):
        s.poly([Q(x, 0, 5), Q(x + 12, 0, 5), Q(x + 12, FEET, 5), Q(x, FEET, 5)], '#111', C['edge'])
    plank(s, Q, 0, OUT_W, FEET, FEET + T, 0, W_WOOD, 'x')                       # bottom
    plank(s, Q, 0, T, FEET + T, FEET + T + IN_H, 0, W_WOOD, 'h')                # left
    plank(s, Q, OUT_W - T, OUT_W, FEET + T, FEET + T + IN_H, 0, W_WOOD, 'h')    # right
    plank(s, Q, 0, OUT_W, FEET + T + IN_H, FEET + OUT_H, 0, W_WOOD, 'x')        # top
    front_panel(s, Q, k, T, FEET + T, 0.6)
    switch(s, Q, k, FEET + OUT_H)

    # ---- front with sizes -------------------------------------------------------
    panel(s, 944, 92, 632, 420, 'Front')
    k = 3.45
    x0, base = 1020, 478
    F = proj(x0, base, k, 0, 0)
    for x in (8, OUT_W - 20):
        s.poly([F(x, 0, 0), F(x + 12, 0, 0), F(x + 12, FEET, 0), F(x, FEET, 0)], '#111', C['edge'])
    front_panel(s, F, k, T, FEET + T, 0)
    for x1, x2, h1, h2, along in ((0, OUT_W, FEET, FEET + T, 'x'), (0, T, FEET + T, FEET + T + IN_H, 'h'),
                                  (OUT_W - T, OUT_W, FEET + T, FEET + T + IN_H, 'h'),
                                  (0, OUT_W, FEET + T + IN_H, FEET + OUT_H, 'x')):
        plank(s, F, x1, x2, h1, h2, 0, 0, along)
    s.rect(*F(102, FEET + OUT_H + 3.4, 0), 12 * k, 3.4 * k, C['accent'], 3)
    s.dim(*F(0, FEET + OUT_H, 0), *F(OUT_W, FEET + OUT_H, 0), f'{OUT_W}', -22)
    s.dim(*F(0, FEET + OUT_H, 0), *F(0, 0, 0), f'{OUT_H + FEET}', -20)
    s.dim(*F(T, FEET + T, 0), *F(T + IN_W, FEET + T, 0), f'inside {IN_W}', 38)

    # ---- cut list ---------------------------------------------------------------
    panel(s, 944, 532, 632, 296, 'Wood cut list (one clock)')
    heads = ((970, 'Piece'), (1130, 'Qty'), (1200, 'Length x width x thick'), (1420, 'From'))
    for x, t in heads:
        s.text(x, 590, t, 13.5, C['muted'], weight=700)
    for i, (name, qty, size, src) in enumerate((('Top', '1', f'{OUT_W} x 40 x 6', 'plank 1'),
                                                ('Bottom', '1', f'{OUT_W} x 40 x 6', 'plank 1'),
                                                ('Left side', '1', f'{IN_H} x 40 x 6', 'plank 2'),
                                                ('Right side', '1', f'{IN_H} x 40 x 6', 'plank 2'))):
        y = 620 + i * 30
        s.line(966, y - 20, 1552, y - 20, C['line'])
        for x, t in zip((970, 1130, 1200, 1420), (name, qty, size, src)):
            s.text(x, y, t, 15.5, weight=700 if x == 1200 else 400)
    for j, t in enumerate((
            f'Only straight cuts. Why {OUT_W}, not 140: at 140 the inside is 128 mm,',
            'exactly the board length, so it would not slide in.',
            'One 12 mm hole in the top for the switch: 34 mm from the right end, 30 mm back.',
            '2 planks per clock, so your set of 10 makes 5 clocks.')):
        s.text(970, 748 + j * 22, t, 14.5, '#ffd166' if j < 2 else C['text'])

    # ---- brackets, seen from the back -------------------------------------------------
    panel(s, 24, 672, 520, 404, 'Inside from the back: 4 printed corner brackets')
    k = 2.9
    R = proj(78, 1030, k, 0, 0)
    s.rect(*R(0, OUT_H, 0), OUT_W * k, OUT_H * k, WOOD_SIDE, 3, '#6d4a25')
    s.rect(*R(T, T + IN_H, 0), IN_W * k, IN_H * k, '#14161b', 0, '#6d4a25')
    s.rect(*R(T + 1, T + BAY + 34, 0), 128 * k, 32 * k, '#1f7a4a', 2)
    s.text(*R(OUT_W / 2, T + BAY + 17, 0), 'DotGlow board on the display', 13, '#fff', 'middle')
    s.rect(*R(T + 39, T + BAY - 1, 0), 52 * k, (BAY - 2) * k, 'none', 6, '#b58cff', 1.5, 'stroke-dasharray="7 4"')
    s.text(*R(OUT_W / 2, T + 24, 0), 'speaker chamber', 13, '#b58cff', 'middle')
    for x, h, fx, fh in ((T, T, 1, 1), (T + IN_W, T, -1, 1), (T, T + IN_H, 1, -1), (T + IN_W, T + IN_H, -1, -1)):
        bracket_front(s, lambda a, b: R(a, b, 0), k, x, h, fx, fh)
    s.text(48, 1058, 'Top brackets sit behind the DotGlow board, so nothing collides.', 13.5, C['muted'])

    # ---- bracket detail ------------------------------------------------------------
    panel(s, 564, 672, 360, 404, 'Bracket (print 4)')
    k = 8
    B = proj(640, 920, k, 0.55, 0.36)
    leg, t, deep = 16, 3, 12
    outline = [(0, 0), (leg, 0), (leg, t), (t, t), (t, leg), (0, leg)]
    for i in range(len(outline)):
        (a1, b1), (a2, b2) = outline[i], outline[(i + 1) % len(outline)]
        if (b2 - b1) < 0 or (a2 - a1) < 0:
            s.poly([B(a1, b1, 0), B(a2, b2, 0), B(a2, b2, deep), B(a1, b1, deep)], '#2f7fd6', '#dbeaff', 1)
    s.poly([B(a, b, 0) for a, b in outline], BRK, '#fff', 1.5)
    for x, h in ((10, 3), (3, 10)):
        px, py = B(x, h, 6)
        s.add(f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="10" ry="6" fill="#0b2c52"/>')
    s.dim(*B(0, 0, 0), *B(leg, 0, 0), f'{leg}', 20)
    s.dim(*B(0, leg, 0), *B(0, 0, 0), f'{leg}', -20)
    for j, line in enumerate(('3 mm thick, 12 mm deep.', '2.6 x 8 mm screws from inside', '(1.5 mm pilot hole in the pine),',
                              'or wood glue. Rear face has a', 'screw boss for the back panel.')):
        s.text(590, 977 + j * 21, line, 14)

    # ---- assembly --------------------------------------------------------------------
    panel(s, 944, 848, 632, 228, 'Assembly')
    for j, line in enumerate((
            '1. Cut, sand (220 grit) and drill the top. Oil or varnish before assembly.',
            '2. Join the planks with the brackets. Glue the top-left one: no screws by the antenna.',
            '3. Push the printed black face in from the front until flush.',
            '4. Snap in the display, fit the speaker in its chamber, plug in the cables.',
            '5. Screw on the printed back: DC jack lower left, DHT11 vents lower right.',
            'Printed: about 90 g of filament instead of about 120 g (rough estimate).',
            'Wood does not block Wi-Fi or Bluetooth the way metal does.')):
        s.text(970, 902 + j * 25, line, 15, '#35d07f' if j == 5 else C['text'])
    s.save(HERE / 'concept-wood.svg')


if __name__ == '__main__':
    main()
