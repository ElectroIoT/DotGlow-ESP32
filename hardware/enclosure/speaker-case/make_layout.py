"""Where every part sits in case D: front, back, side and top views with the wiring (to scale, mm).

    python make_layout.py        writes layout-d.svg next to this file

x runs left to right seen from the front, h up from the desk, z from the front face to the back.
"""
from make_concepts import BAR_H, C, CASE_W, HERE, Svg, leds, panel

H, D, FEET, ZONE = 94, 42, 3, 51
SPK_X, SPK_H, SPK_R = 70, FEET + ZONE / 2, 22.5
BUTTON = (108, 32, 12)          # x, z, hole diameter: 12 mm until the real switch is known
LDR = (121, 40)                 # x, h on the front, in the lower zone so the LEDs do not light it
DHT = (102, 136, 6, 34)         # pocket: x from, x to, h from, h to (right of the speaker chamber)
JACK = (20, 16)                 # x, h on the back, left of the speaker chamber

K = 4.0
PART = {'button': '#ff3b3b', 'ldr': '#ffd166', 'dht': '#35d07f', 'jack': '#6fb7ff', 'spk': '#b58cff'}


def tag(s, x, y, n, colour):
    s.circle(x, y, 11, colour, '#10131a', 2)
    s.text(x, y + 5, str(n), 13.5, '#10131a', 'middle', 800)


def grille(s, cx, cy):
    s.circle(cx, cy, 25.5 * K, 'none', C['accent'], 2.5)
    for i in range(-7, 8):
        h = i * 3.2
        half = (23 ** 2 - h ** 2) ** 0.5
        s.line(cx - half * K, cy - h * K, cx + half * K, cy - h * K, '#07080a', 5, 'stroke-linecap="round"')


def main():
    s = Svg(1600, 1060)
    s.rect(0, 0, 1600, 1060, C['bg'])
    s.circle(46, 46, 24, C['accent'])
    s.text(46, 55, 'D', 26, '#fff', 'middle', 800)
    s.text(86, 44, 'Budget Radio: where every part goes', 30, weight=800)
    s.text(86, 68, 'Switch, light sensor, DHT11, DC jack and speaker. Dashed = inside the case.', 15, C['muted'])
    s.text(1576, 52, f'{CASE_W} x {H} x {D} mm', 18, anchor='end', weight=700)

    # ---- front ------------------------------------------------------------------
    panel(s, 24, 92, 640, 484, 'Front')
    x0, base = 64, 536

    def F(x, h):
        return x0 + x * K, base - h * K
    s.rect(*F(0, H), CASE_W * K, (H - FEET) * K, C['case'], 18, C['edge'])
    wx, wy = F(4, H - 2.5)
    s.rect(wx, wy, 132 * K, 35 * K, C['acr'], 8)
    leds(s, lambda mx, my: (wx + (mx + 2) * K, wy + (my + 1.5) * K), K)
    grille(s, *F(SPK_X, SPK_H))
    for x in (10, 120):
        s.rect(*F(x, FEET), 10 * K, FEET * K, '#0c0d10', 2, C['edge'])
    x1, x2, h1, h2 = DHT
    s.rect(*F(x1, h2), (x2 - x1) * K, (h2 - h1) * K, 'none', 6, PART['dht'], 1.6, 'stroke-dasharray="7 4"')
    s.text(*F((x1 + x2) / 2, 19), 'DHT11', 14, PART['dht'], 'middle', 700)
    s.text(*F((x1 + x2) / 2, 14), 'pocket', 13, PART['dht'], 'middle')
    s.circle(*F(*LDR), 2.7 * K, '#3a2f12', PART['ldr'], 2.5)
    tag(s, *F(LDR[0] + 9, LDR[1]), 2, PART['ldr'])
    tag(s, *F(x2 - 2, h2), 3, PART['dht'])
    tag(s, *F(SPK_X + 27, SPK_H + 18), 5, PART['spk'])
    s.rect(*F(BUTTON[0] - 6, H + 2.6), 12 * K, 2.6 * K, PART['button'], 3)
    tag(s, *F(BUTTON[0] + 13, H + 3), 1, PART['button'])
    s.dim(*F(0, H), *F(CASE_W, H), f'{CASE_W}', -26)
    s.dim(*F(0, H), *F(0, 0), f'{H}', -16)

    # ---- back -------------------------------------------------------------------
    panel(s, 680, 92, 640, 484, 'Back (slide-in panel)')
    bx = 720

    def B(x, h):                       # seen from behind, so left and right swap
        return bx + (CASE_W - x) * K, base - h * K
    s.rect(bx, base - H * K, CASE_W * K, (H - FEET) * K, C['case3'], 18, C['edge'])
    s.rect(bx + 12, base - (H - 4) * K, CASE_W * K - 24, (H - 12) * K, C['case'], 10, C['edge'])
    for i in range(14):
        s.rect(bx + 70 + i * 31, base - (H - 12) * K, 9, 17 * K, '#07080a', 4)
    for x in (10, 120):
        s.rect(bx + x * K, base - FEET * K, 10 * K, FEET * K, '#0c0d10', 2, C['edge'])
    jx, jy = B(*JACK)
    s.circle(jx, jy, 5.8 * K, '#2a2e37', PART['jack'], 2.5)
    s.circle(jx, jy, 3.3 * K, '#050506')
    s.circle(jx, jy, 1.0 * K, '#c9ccd3')
    s.text(jx, jy + 45, '5 V DC only', 14, PART['jack'], 'middle', 700)
    tag(s, jx - 40, jy - 22, 4, PART['jack'])
    s.rect(*B(SPK_X + 28, FEET + ZONE - 2), 56 * K, (ZONE - 6) * K, 'none', 8, PART['spk'], 1.4, 'stroke-dasharray="7 4"')
    s.text(*B(SPK_X, 30), 'closed speaker chamber', 13.5, PART['spk'], 'middle')

    # ---- right side ---------------------------------------------------------------
    panel(s, 1336, 92, 240, 484, 'Right side')
    sx = 1372

    def S(z, h):
        return sx + z * K, base - h * K
    s.rect(*S(0, H), D * K, (H - FEET) * K, C['case'], 10, C['edge'])
    for i in range(6):
        s.rect(*S(7 + i * 5.2, 31), 2.4 * K, 22 * K, '#07080a', 4)
    s.text(*S(D / 2, 36), 'air slots', 14, PART['dht'], 'middle', 700)
    tag(s, *S(D - 5, 40), 3, PART['dht'])
    s.rect(*S(BUTTON[1] - 6, H + 2.6), 12 * K, 2.6 * K, PART['button'], 3)
    s.text(*S(1, H + 3), 'front', 12, C['muted'])
    s.dim(*S(0, 0), *S(D, 0), f'{D}', 8)

    # ---- top ----------------------------------------------------------------------
    panel(s, 24, 592, 640, 252, 'Top')
    tx, ty = 64, 806

    def T(x, z):                       # front edge at the bottom
        return tx + x * K, ty - z * K
    s.rect(*T(0, D), CASE_W * K, D * K, C['case2'], 8, C['edge'])
    bxp, byp = T(BUTTON[0], BUTTON[1])
    s.circle(bxp, byp, 7.5 * K, C['case3'], C['edge'])
    s.circle(bxp, byp, BUTTON[2] / 2 * K, PART['button'], '#fff', 1.5)
    tag(s, bxp - 42, byp, 1, PART['button'])
    s.dim(*T(BUTTON[0], BUTTON[1]), *T(CASE_W, BUTTON[1]), f'{CASE_W - BUTTON[0]}', -30)
    s.text(*T(4, 3), 'front edge', 12.5, C['muted'])

    # ---- wiring -------------------------------------------------------------------
    panel(s, 680, 592, 896, 444, 'Wiring to the DotGlow board (JST XA sockets)')
    cols = (726, 880, 960, 1175)
    for x, h in zip(cols, ('Part', 'Socket', 'Pins', 'Good to know')):
        s.text(x, 656, h, 13.5, C['muted'], weight=700)
    rows = [
        (1, 'button', 'Push switch', 'U4', '1 GND, 2 IO4', ['Momentary type only (springs back).', 'Tap: start / pause / snooze. Hold: reset / stop.']),
        (2, 'ldr', 'Light sensor', 'U3', '1 3V3, 2 IO1', ['5 mm LDR, either way round.', 'Turn on Auto brightness in the app.']),
        (3, 'dht', 'DHT11', 'U6', '1 GND, 2 DATA, 3 3V3', ['Check the order printed on your sensor.', 'The firmware does not read it yet.']),
        (4, 'jack', 'DC jack', 'U10', '1 GND, 2 +5V', ['5 V, 2 A adapter, centre positive.', 'Never 9 V or 12 V. Check with a meter.']),
        (5, 'spk', 'Speaker', 'U5', '1 SP+, 2 SP-', ['Your present speaker,', 'in its own closed chamber.']),
    ]
    for i, (n, key, name, socket, pins, notes) in enumerate(rows):
        y = 700 + i * 66
        s.line(702, y - 28, 1554, y - 28, C['line'])
        tag(s, 706, y - 5, n, PART[key])
        s.text(cols[0] + 4, y, name, 15.5, weight=700)
        s.text(cols[1], y, socket, 15.5, PART[key], weight=800)
        s.text(cols[2], y, pins, 14.5)
        for j, line in enumerate(notes):
            s.text(cols[3], y - 8 + j * 19, line, 14)

    s.rect(24, 860, 640, 176, C['panel'], 14, C['line'])
    for j, line in enumerate((
            'Switch: drawn as a 12 mm round button; the hole follows your part.',
            'LDR: low on the front, away from the light of the LEDs.',
            'DHT11: walled off from the warm boards, air through the side slots.',
            'DC jack: PCB type (DC-005) glued in a cradle, two wires to U10.',
            'Antenna end (left, upper half) stays free of metal.')):
        s.text(48, 894 + j * 31, line, 15)
    s.save(HERE / 'layout-d.svg')


if __name__ == '__main__':
    main()
