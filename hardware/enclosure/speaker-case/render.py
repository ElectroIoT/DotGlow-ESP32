"""Pictures of the three speaker case designs, made from the OpenSCAD model.

    blender -b -P render.py                 all pictures into renders/
    blender -b -P render.py -- lineup       only the pictures whose name contains "lineup"
    blender -b -P render.py -- --preview    quick small versions
"""
import math
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import bpy
from mathutils import Vector

HERE = Path(__file__).resolve().parent
OPENSCAD = os.environ.get('OPENSCAD', 'C:/Program Files/OpenSCAD/openscad.exe')
OUT = HERE / 'renders'
S = 0.01                       # 1 mm of the model = 0.01 Blender units
ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
PREVIEW = '--preview' in ARGS
ONLY = [a for a in ARGS if not a.startswith('--')]

COMMON = ['face', 'back', 'holder', 'matrix', 'pcbs', 'parts', 'plugs', 'speaker', 'jack', 'dht', 'swbase', 'swtop', 'ldr']
PARTS = {'pine': COMMON + ['lid', 'brackets', 'bottom', 'top', 'left', 'right'],
         'printed': COMMON + ['lid', 'frame'],
         'slim': COMMON + ['pod', 'frame', 'feet']}
# same numbers as speaker_case.scad: wall, space under the display, speaker centre
GEOM = {'pine': dict(wt=6, bay=46, depth=40), 'printed': dict(wt=2.4, bay=46, depth=40), 'slim': dict(wt=2.4, bay=13, depth=52)}

DIGITS = {'1': ['..#..', '.##..', '..#..', '..#..', '..#..', '..#..', '.###.'],
          '2': ['.###.', '#...#', '....#', '...#.', '..#..', '.#...', '#####'],
          '4': ['...#.', '..##.', '.#.#.', '#..#.', '#####', '...#.', '...#.'],
          '5': ['#####', '#....', '####.', '....#', '....#', '#...#', '.###.'],
          ':': ['.', '.', '#', '.', '#', '.', '.']}


def export_stls(folder):
    def one(job):
        design, part = job
        path = folder / f'{design}-{part}.stl'
        name, window = (part[:-8], 'acrylic') if part.endswith('_acrylic') else (part, 'skin')
        subprocess.run([OPENSCAD, '-o', str(path), '-D', f'design="{design}"', '-D', f'part="asm_{name}"',
                        '-D', f'window="{window}"', str(HERE / 'speaker_case.scad')], check=True, capture_output=True)
    with ThreadPoolExecutor(6) as pool:
        list(pool.map(one, [(d, p) for d, parts in PARTS.items() for p in parts + [q + '_acrylic' for q in parts + ['acrylic']]]))


# ---------------------------------------------------------------- materials
def material(name, colour, rough=0.45, metal=0.0, emit=None):
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*colour, 1)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    if emit:
        b.inputs['Emission Color'].default_value = (*colour, 1)
        b.inputs['Emission Strength'].default_value = emit
    return m


def pine(name, stretch, shift):
    """Procedural pine: noise drawn out along the grain, cut into growth rings."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    n, link = m.node_tree.nodes, m.node_tree.links.new
    b = n['Principled BSDF']
    b.inputs['Roughness'].default_value = 0.52
    co, mp = n.new('ShaderNodeNewGeometry'), n.new('ShaderNodeMapping')
    mp.inputs['Scale'].default_value = stretch
    mp.inputs['Location'].default_value = (shift, shift * 0.7, shift * 1.3)
    noise = n.new('ShaderNodeTexNoise')
    noise.inputs['Scale'].default_value = 1.0
    noise.inputs['Detail'].default_value = 1.5
    noise.inputs['Distortion'].default_value = 0.35
    times = n.new('ShaderNodeMath')
    times.operation = 'MULTIPLY'
    times.inputs[1].default_value = 11.0
    rings = n.new('ShaderNodeMath')
    rings.operation = 'FRACT'
    ramp = n.new('ShaderNodeValToRGB')
    cr = ramp.color_ramp
    cr.elements[0].position, cr.elements[0].color = 0.0, (0.66, 0.42, 0.19, 1)
    cr.elements[1].position, cr.elements[1].color = 0.55, (0.58, 0.34, 0.135, 1)
    for position, colour in ((0.80, (0.33, 0.15, 0.048, 1)), (0.90, (0.40, 0.19, 0.065, 1)), (1.0, (0.66, 0.42, 0.19, 1))):
        cr.elements.new(position).color = colour
    link(co.outputs['Position'], mp.inputs['Vector'])
    link(mp.outputs['Vector'], noise.inputs['Vector'])
    link(noise.outputs['Fac'], times.inputs[0])
    link(times.outputs[0], rings.inputs[0])
    link(rings.outputs[0], ramp.inputs['Fac'])
    link(ramp.outputs['Color'], b.inputs['Base Color'])
    return m


def look(part):
    black = ('black PETG', (0.012, 0.013, 0.016), 0.42)
    table = {'face': black, 'back': ('black PETG back', (0.02, 0.022, 0.027), 0.5),
             'frame': ('graphite PETG', (0.035, 0.04, 0.048), 0.42),
             'holder': ('grey PETG', (0.09, 0.1, 0.13), 0.5), 'lid': ('grey PETG', (0.09, 0.1, 0.13), 0.5),
             'pod': ('grey PETG', (0.09, 0.1, 0.13), 0.5), 'feet': black,
             'brackets': ('blue PETG', (0.01, 0.17, 0.62), 0.4), 'matrix': ('LED block', (0.6, 0.6, 0.58), 0.6),
             'pcbs': ('PCB', (0.008, 0.11, 0.035), 0.35), 'parts': ('parts', (0.07, 0.07, 0.075), 0.35, 0.6),
             'plugs': ('plugs', (0.75, 0.72, 0.62), 0.5), 'speaker': ('speaker', (0.11, 0.11, 0.12), 0.3, 0.8),
             'jack': ('jack', (0.01, 0.01, 0.01), 0.3), 'dht': ('DHT11', (0.02, 0.3, 0.75), 0.45),
             'swbase': ('switch body', (0.02, 0.02, 0.02), 0.35), 'swtop': ('red cap', (0.72, 0.012, 0.008), 0.25),
             'ldr': ('LDR', (0.75, 0.35, 0.05), 0.25),
             'acrylic': ('smoked acrylic', (0.006, 0.002, 0.002), 0.04)}
    if part in ('bottom', 'top'):
        return pine(f'pine {part}', (0.45, 3.2, 9.0), 1.3 if part == 'top' else 4.1)
    if part in ('left', 'right'):
        return pine(f'pine {part}', (9.0, 3.2, 0.45), 2.2 if part == 'left' else 5.7)
    return material(*table[part])


# ---------------------------------------------------------------- scene
def clear():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def add_case(folder, design, at=(0, 0, 0), skip=(), move=None, lit=True, acrylic=False):
    """One case; `move` shifts parts (mm) for exploded views."""
    move = move or {}
    objects = []
    for part in PARTS[design] + (['acrylic'] if acrylic else []):
        if part in skip:
            continue
        path = folder / f'{design}-{part}{"_acrylic" if acrylic else ""}.stl'
        bpy.ops.wm.stl_import(filepath=str(path), global_scale=S)
        o = bpy.context.selected_objects[0]
        o.name = f'{design} {part}'
        o.data.materials.clear()
        o.data.materials.append(look(part))
        o.location = (Vector(at) + Vector(move.get(part, (0, 0, 0)))) * S
        if part in ('acrylic', 'face', 'back', 'frame', 'bottom', 'top', 'left', 'right', 'brackets', 'swtop', 'feet'):
            bevel = o.modifiers.new('soft edges', 'BEVEL')
            bevel.width, bevel.segments = 0.45 * S, 2
            bevel.limit_method, bevel.angle_limit = 'ANGLE', math.radians(40)
        objects.append(o)
    if lit:
        front = Vector((0, -2.0, 0)) if acrylic else Vector((0, 0, 0))       # the strip is 2 mm proud
        objects += leds(design, Vector(at) + Vector(move.get('face', (0, 0, 0))) + front, width=140 if acrylic else 134)
    if not move:
        objects += screws(design, Vector(at), 'face' not in skip, 'back' not in skip, acrylic)
    return objects


def screws(design, at, front, back, acrylic=False):
    g = GEOM[design]
    steel = material('screw', (0.12, 0.12, 0.13), 0.35, 1.0)
    hole = material('screw socket', (0.004, 0.004, 0.004), 0.8)
    xs = (g['wt'] + 3.5, g['wt'] + (140 if acrylic else 134) - 3.5)
    zs = (g['wt'] + 3.5, g['wt'] + g['bay'] + 44 - 3.5)
    places = [(x, -0.05, z, -1) for x in xs for z in (zs[:1] if acrylic else zs)] if front else []   # strip covers the top two
    if back:                     # none at the top left corner (antenna)
        places += [(x, g['depth'] + 2.05, z, 1) for x in xs for z in zs if not (x == xs[0] and z == zs[1])]
    objects = []
    for x, y, z, way in places:
        for radius, lift, mat in ((2.35, 0.0, steel), (1.0, 0.04, hole)):
            bpy.ops.mesh.primitive_circle_add(vertices=24 if radius > 2 else 6, radius=radius * S, fill_type='NGON',
                                              rotation=(math.pi / 2, 0, 0),
                                              location=(at + Vector((x, y + way * lift, z))) * S)
            o = bpy.context.object
            o.data.materials.append(mat)
            objects.append(o)
    return objects


def leds(design, at, text='12:45', width=134):
    """The LEDs shining through the printed skin."""
    g = GEOM[design]
    disp_x, disp_z = g['wt'] + (width - 128) / 2, g['wt'] + g['bay'] + 2
    columns = []
    for ch in text:
        glyph = DIGITS[ch]
        for i in range(len(glyph[0])):
            columns.append([row[i] == '#' for row in glyph])
        columns.append([False] * 7)
    columns.pop()
    first = (32 - len(columns)) // 2
    red = material('LED', (1.0, 0.012, 0.004), 0.5, emit=2.6)
    bpy.ops.mesh.primitive_circle_add(vertices=20, radius=1.45 * S, fill_type='NGON', rotation=(math.pi / 2, 0, 0))
    master = bpy.context.object
    master.data.materials.append(red)
    objects = []
    for i, column in enumerate(columns):
        for row, on in enumerate(column):
            if not on:
                continue
            o = master.copy()
            bpy.context.collection.objects.link(o)
            o.location = (at + Vector((disp_x + 2 + 4 * (first + i), -0.08, disp_z + 2 + 4 * (7 - row)))) * S
            objects.append(o)
    bpy.data.objects.remove(master)
    return objects


def label(text, x, y, z, size=9, colour=(0.02, 0.02, 0.025)):
    curve = bpy.data.curves.new(text, 'FONT')
    curve.body, curve.size, curve.align_x = text, size * S, 'CENTER'
    o = bpy.data.objects.new(text, curve)
    o.location = (x * S, y * S, z * S)
    o.data.materials.append(material('label', colour, 0.8))
    bpy.context.collection.objects.link(o)
    return o


def area(position, power, size, target, colour=(1, 1, 1)):
    light = bpy.data.lights.new('area', 'AREA')
    light.energy, light.size, light.color = power, size, colour
    o = bpy.data.objects.new('area', light)
    o.location = position
    o.rotation_euler = (Vector(target) - Vector(position)).to_track_quat('-Z', 'Y').to_euler()
    bpy.context.collection.objects.link(o)


def stage(objects, azimuth, elevation, floor_z, name, size, lens=70, margin=1.1):
    """Lights, floor and a camera that frames `objects`, then render."""
    scene = bpy.context.scene
    bpy.context.view_layer.update()
    corners = [o.matrix_world @ Vector(c) for o in objects for c in o.bound_box]
    lo = Vector([min(c[i] for c in corners) for i in range(3)])
    hi = Vector([max(c[i] for c in corners) for i in range(3)])
    centre, radius = (lo + hi) / 2, (hi - lo).length / 2

    if floor_z is not None:
        bpy.ops.mesh.primitive_plane_add(size=200, location=(centre.x, centre.y, floor_z * S - 0.001))
        bpy.context.object.data.materials.append(material('floor', (0.46, 0.45, 0.43), 0.65))
    world = bpy.data.worlds.new('w')
    scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes['Background']
    bg.inputs['Color'].default_value = (0.62, 0.64, 0.68, 1)
    bg.inputs['Strength'].default_value = 0.55

    az, el = math.radians(azimuth), math.radians(elevation)
    # azimuth 0 looks straight at the front, positive turns the camera to the right
    toward = Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el)))
    side = Vector((math.cos(az), math.sin(az), 0))
    k = max(radius, 0.8)
    area(centre + (toward * 2 - side * 2 + Vector((0, 0, 2.2))) * k, 75 * k * k, 1.6 * k, centre, (1.0, 0.95, 0.88))
    area(centre + (toward * 1.5 + side * 2.6 + Vector((0, 0, 0.8))) * k, 30 * k * k, 2.2 * k, centre, (0.85, 0.9, 1.0))
    area(centre + (-toward * 1.8 + Vector((0, 0, 2.4))) * k, 55 * k * k, 1.2 * k, centre)

    cam_data = bpy.data.cameras.new('cam')
    cam_data.lens = lens
    cam = bpy.data.objects.new('cam', cam_data)
    scene.collection.objects.link(cam)
    scene.camera = cam
    cam.rotation_euler = (-toward).to_track_quat('-Z', 'Y').to_euler()
    scene.render.resolution_x, scene.render.resolution_y = size
    scene.render.resolution_percentage = 50 if PREVIEW else 100
    bpy.context.view_layer.update()
    flat = [v for c in corners for v in c]
    spot, _ = cam.camera_fit_coords(bpy.context.evaluated_depsgraph_get(), flat)
    cam.location = Vector(spot) + toward * (Vector(spot) - centre).length * (margin - 1)

    scene.render.engine = 'CYCLES'
    use_gpu(scene)
    scene.cycles.samples = 24 if PREVIEW else 128
    scene.cycles.use_denoising = True
    scene.view_settings.view_transform = 'AgX'
    scene.view_settings.look = 'AgX - Medium High Contrast'
    scene.render.image_settings.file_format = 'JPEG'
    scene.render.image_settings.quality = 92
    scene.render.filepath = str(OUT / f'{name}.jpg')
    bpy.ops.render.render(write_still=True)
    print('rendered', name, flush=True)


def use_gpu(scene):
    prefs = bpy.context.preferences.addons['cycles'].preferences
    for kind in ('OPTIX', 'CUDA', 'HIP', 'ONEAPI'):
        try:
            prefs.compute_device_type = kind
        except TypeError:
            continue
        prefs.get_devices()
        found = [d for d in prefs.devices if d.type == kind]
        if found:
            for d in prefs.devices:
                d.use = d.type == kind
            scene.cycles.device = 'GPU'
            return
    scene.cycles.device = 'CPU'


# ---------------------------------------------------------------- the pictures
def pictures(folder):
    wide, tall = (1600, 1000), (1600, 1200)

    def shot(name):
        return not ONLY or any(o in name for o in ONLY)

    if shot('lineup'):
        clear()
        objects = []
        for i, (design, title) in enumerate((('pine', '1  Pine radio'), ('printed', '2  Printed radio'), ('slim', '3  Slim, speaker down'))):
            x = i * 185
            objects += add_case(folder, design, (x, 0, 6 if design == 'slim' else 0))
            objects.append(label(title, x + 73, -36, 0.3, 13))
        stage(objects, -14, 17, 0, 'lineup', (2000, 900), lens=85, margin=1.04)

    for design, number in (('pine', '1-pine'), ('printed', '2-printed'), ('slim', '3-slim')):
        base = -6 if design == 'slim' else 0
        if shot(f'{number}-front'):
            clear()
            stage(add_case(folder, design), -27, 20, base, f'{number}-front', wide, margin=1.22)
        if shot(f'{number}-back'):
            clear()
            stage(add_case(folder, design, lit=False), 152, 20, base, f'{number}-back', wide, margin=1.22)
        if shot(f'{number}-exploded'):
            clear()
            move = {'face': (0, -105, 0), 'back': (0, 125, 0), 'matrix': (0, 52, 38), 'pcbs': (0, 66, 38),
                    'parts': (0, 66, 38), 'plugs': (0, 66, 38), 'swtop': (0, 0, 48), 'swbase': (0, 0, 30),
                    'holder': (0, 0, 16), 'jack': (0, 90, 0), 'dht': (0, 90, 0), 'ldr': (0, -70, 0)}
            if design == 'slim':
                move.update({'pod': (0, 108, -34), 'speaker': (0, 108, -66), 'feet': (0, 0, -40), 'back': (0, 175, 0),
                             'jack': (0, 140, 0), 'dht': (0, 140, 0)})
            else:
                move.update({'speaker': (0, -62, 0), 'lid': (0, -34, 0)})
            if design == 'pine':
                move.update({'top': (0, 0, 14), 'bottom': (0, 0, -14), 'left': (-20, 0, 0), 'right': (20, 0, 0)})
            stage(add_case(folder, design, move=move, lit=False), -52, 24, None, f'{number}-exploded', tall, margin=1.04)

    if shot('acrylic-lineup'):
        clear()
        objects = []
        for i, (design, title) in enumerate((('pine', '1  Pine radio'), ('printed', '2  Printed radio'), ('slim', '3  Slim, speaker down'))):
            x = i * 185
            objects += add_case(folder, design, (x, 0, 6 if design == 'slim' else 0), acrylic=True)
            objects.append(label(title, x + 73, -36, 0.3, 13))
        stage(objects, -14, 17, 0, 'acrylic-lineup', (2000, 900), lens=85, margin=1.04)
    if shot('acrylic-pine'):
        clear()
        stage(add_case(folder, 'pine', acrylic=True), -27, 20, 0, 'acrylic-pine', wide, margin=1.22)
    if shot('acrylic-slim'):
        clear()
        stage(add_case(folder, 'slim', acrylic=True), -27, 20, -6, 'acrylic-slim', wide, margin=1.22)

    if shot('3-slim-underside'):
        clear()
        stage(add_case(folder, 'slim', lit=False), -24, -38, None, '3-slim-underside', wide, margin=1.18)
    if shot('1-pine-inside'):
        clear()
        stage(add_case(folder, 'pine', skip=('back', 'jack', 'dht'), lit=False), 156, 24, 0, '1-pine-inside', wide, margin=1.2)
    if shot('3-slim-inside'):
        clear()
        stage(add_case(folder, 'slim', skip=('back', 'jack', 'dht'), lit=False), 156, 24, -6, '3-slim-inside', wide, margin=1.2)


def main():
    OUT.mkdir(exist_ok=True)
    folder = Path(tempfile.mkdtemp(prefix='dotglow-case-'))
    export_stls(folder)
    pictures(folder)


main()
