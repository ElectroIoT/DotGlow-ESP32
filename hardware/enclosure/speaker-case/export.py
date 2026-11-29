"""Writes every STL of the speaker case, checks them and lists size and weight.

    python export.py        writes stl/<design>/*.stl and stl/PARTS.md

Set OPENSCAD to the path of the openscad program if it is not in the usual Windows place.
"""
import os
import struct
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
OPENSCAD = os.environ.get('OPENSCAD', 'C:/Program Files/OpenSCAD/openscad.exe')
CLEARANCES = (1, 1.5, 2)
PETG = 1.27          # g per cm3
FILL = 0.9           # these thin parts print almost solid with 3 walls

# folder: (title, design, [(file, part, pieces to print)])
FOLDERS = {
    '1-pine': ('Design 1: pine frame, speaker in front', 'pine', [
        ('face', 'face', 1), ('back', 'back', 1), ('bracket_print-4', 'bracket', 4),
        ('speaker_lid', 'spk_lid', 1), ('switch_holder', 'switch_holder', 1)]),
    '2-printed': ('Design 2: all printed, speaker in front', 'printed', [
        ('frame', 'frame', 1), ('face', 'face', 1), ('back', 'back', 1),
        ('speaker_lid', 'spk_lid', 1), ('switch_holder', 'switch_holder', 1)]),
    '3-slim': ('Design 3: slim, speaker facing down', 'slim', [
        ('frame', 'frame', 1), ('face', 'face', 1), ('back', 'back', 1),
        ('speaker_pod', 'pod', 1),
        ('foot_print-4', 'foot', 4), ('switch_holder', 'switch_holder', 1)]),
    'fit-test': ('Print first: clearance test (any design)', 'pine', [
        ('gauge', 'gauge', 1), ('shims', 'shims', 1)]),
}
PER_CLEARANCE = {'face', 'gauge'}
# the same designs for the acrylic front: 6 mm wider, open window; every file differs, so each has its own folder
for _name in ('1-pine', '2-printed', '3-slim'):
    _title, _design, _parts = FOLDERS[_name]
    FOLDERS[f'{_name}-acrylic'] = (f'{_title}, ACRYLIC front', _design, _parts)
FOLDERS = dict(sorted(FOLDERS.items()))


def jobs():
    for folder, (_, design, parts) in FOLDERS.items():
        for name, part, count in parts:
            for c in (CLEARANCES if part in PER_CLEARANCE else (1.5,)):
                suffix = f'_gap-{c:.1f}mm' if part in PER_CLEARANCE else ''
                yield folder, design, part, c, count, HERE / 'stl' / folder / f'{name}{suffix}.stl'


def render(job):
    _, design, part, c, _, path = job
    path.parent.mkdir(parents=True, exist_ok=True)
    window = 'acrylic' if path.parent.name.endswith('-acrylic') else 'skin'
    r = subprocess.run([OPENSCAD, '-o', str(path), '-D', f'design="{design}"', '-D', f'disp_clear={c}', '-D', f'window="{window}"',
                        '-D', f'part="{part}"', str(HERE / 'speaker_case.scad')], capture_output=True, text=True)
    bad = [line for line in r.stderr.splitlines() if 'WARNING' in line or 'ERROR' in line]
    if r.returncode or not path.exists():
        bad.append(f'failed, exit {r.returncode}')
    return job, bad


def read_binary(path):
    data = path.read_bytes()
    n = struct.unpack_from('<I', data, 80)[0]
    for i in range(n):
        v = struct.unpack_from('<12f', data, 84 + i * 50)
        yield v[3:6], v[6:9], v[9:12]


def measure(path):
    """Size (mm), solid volume (cm3), number of separate bodies, number of open edges."""
    volume, parent, edges = 0.0, {}, {}
    lo, hi = [1e9] * 3, [-1e9] * 3

    def find(k):
        while parent.setdefault(k, k) != k:
            parent[k] = parent[parent[k]]
            k = parent[k]
        return k
    for a, b, c in read_binary(path):
        volume += (a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0])
                   + a[2] * (b[0] * c[1] - b[1] * c[0])) / 6
        keys = [tuple(round(x, 3) for x in p) for p in (a, b, c)]
        for p in (a, b, c):
            for i in range(3):
                lo[i], hi[i] = min(lo[i], p[i]), max(hi[i], p[i])
        for i in range(3):
            u, w = keys[i], keys[(i + 1) % 3]
            parent[find(u)] = find(w)
            edges[frozenset((u, w))] = edges.get(frozenset((u, w)), 0) + 1
    bodies = len({find(k) for k in list(parent)})
    open_edges = sum(1 for k, n in edges.items() if len(k) == 2 and n % 2)
    return [h - l for l, h in zip(lo, hi)], volume / 1000, bodies, open_edges


def main():
    todo = list(jobs())
    with ThreadPoolExecutor(6) as pool:
        results = list(pool.map(render, todo))
    problems = [(job[-1].name, bad) for job, bad in results if bad]
    for name, bad in problems:
        print('PROBLEM', name, bad)
    subprocess.run([sys.executable, str(HERE.parent / 'stl_to_binary.py'), str(HERE / 'stl')], check=True,
                   stdout=subprocess.DEVNULL)

    lines = ['# Printed parts', '', 'Written by `python export.py`. Sizes are as exported (already in print position).',
             'Weights are estimates from the solid volume (PETG, 90 %); your slicer gives the real figure.', '']
    for folder, (title, _, _) in FOLDERS.items():
        lines += [f'## {title} (`{folder}/`)', '', '| File | Print | Size on the bed, mm (X x Y x height) | Grams each |',
                  '|---|---|---|---|']
        total = 0.0
        for job in todo:
            f, _, part, c, count, path = job
            if f != folder or not path.exists():
                continue
            size, cm3, bodies, open_edges = measure(path)
            grams = cm3 * PETG * FILL
            if part not in PER_CLEARANCE or c == 1.5:
                total += grams * count
            expected = 6 if part == 'shims' else 1
            if bodies != expected or open_edges:
                print(f'CHECK {folder}/{path.name}: {bodies} bodies (expected {expected}), {open_edges} open edges')
            lines.append(f'| {path.name} | {count} | {size[0]:.1f} x {size[1]:.1f} x {size[2]:.1f} | {grams:.0f} |')
        if folder != 'fit-test':
            lines += ['', f'**One complete set: about {total:.0f} g** (one face, 1.5 mm).']
            print(f'{folder}: about {total:.0f} g')
        lines.append('')
    (HERE / 'stl' / 'PARTS.md').write_text('\n'.join(lines), encoding='utf-8')
    print(len(todo), 'files,', len(problems), 'with problems')


if __name__ == '__main__':
    main()
