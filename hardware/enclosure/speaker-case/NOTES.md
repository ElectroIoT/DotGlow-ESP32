# DotGlow speaker case: photo notes and plan

A new case for the **4-module display + DotGlow V1 board stacked behind it + a round speaker below**, with snap
latches that hold the display. Status: **concepts drawn, waiting for the choice** (no 3D model yet).

| Concept | Drawing | Size W x H x D (mm) | Speaker |
|---|---|---|---|
| A Slim Block | [concept-a.svg](concept-a.svg) | 140 x 68 x 54 | lies flat in the base, fires down |
| B Retro Radio | [concept-b.svg](concept-b.svg) | 140 x 96 x 46 | stands below the display, fires forward |
| C Floating Pod | [concept-c.svg](concept-c.svg) | 140 x 73 x 58 | round pod under a floating bar, 360° slots |
| **D Budget Radio (suggested)** | [concept-d.svg](concept-d.svg) | 140 x 94 x 42 | as B, with the present speaker |

Measurements and latch: [stack-and-latch.svg](stack-and-latch.svg). Regenerate with `python make_concepts.py`.

## What the photos show

| Photo | Seen | Used for |
|---|---|---|
| Display front, ruler across | Four 8x8 modules, height about 32 mm | window size |
| Display front, ruler along | Length about 128 mm | window and case width |
| Side view (two photos), ruler | LED block, display PCB, a gap, DotGlow PCB, white JST XA sockets facing back | depth of the stack |
| Same side view | The boards are joined at one end by long M3 screws with nuts, at the other by the pin header | spacers |
| Front with speaker below | Speaker hangs below the display on its two wires (to U5) | layout idea |
| Speaker against the stack, with ruler | Round black speaker, about as wide as 1.5 module widths | speaker size |

## Measurements (mm)

Read from photos against the ruler; perspective adds about 1 mm of uncertainty.

| Item | Value | How sure | Check |
|---|---|---|---|
| Display face | 128 x 32 | high (matches the FC-16 module) | |
| Both PCBs | 128 x 31.1 | high (board file) | |
| LED block depth | 7 to 8 | medium | caliper |
| Gap between the two PCBs | 11 to 12.5 | medium | caliper |
| LED front to DotGlow PCB back | 25.5 to 26 | medium (two photos agree) | caliper |
| LED front to socket tops | about 31.5 | medium | caliper |
| Room needed behind the front for plugs and wires | 38 | estimate | try with real plugs |
| **Speaker diameter** | **40 to 47** | **low** | **measure** |
| **Speaker depth** | **9 to 11** | **low** | **measure** |

## From the board design (V1)

Seen from the front, with the V1 board behind the display as photographed:

- **JST sockets** along one long edge: power 5 V, speaker, DHT22, light sensor, stopwatch button, I2C.
- **USB-C, RESET and BOOT** on the opposite long edge, near the middle.
- **Antenna** at the left end (about 15 mm). No metal, screws, steel weight or speaker magnet near it.
- The board's mounting holes are 22.5 mm apart, not 20 (fixed in Rev2). The case must **not** rely on them:
  it holds the display PCB, and the DotGlow board rides on its spacers and header.

## Part placement (design D)

Drawing: [layout-d.svg](layout-d.svg) (`python make_layout.py`).

| Part | Place in the case | Board socket (pins) |
|---|---|---|
| Push switch (momentary): stopwatch, snooze, stop | top, right, towards the back | U4 (1 GND, 2 IO4) |
| Light sensor, 5 mm LDR | front, lower right | U3 (1 3V3, 2 IO1) |
| DHT11 | own pocket at the lower right, air slots in the side | U6 (1 GND, 2 DATA, 3 3V3) |
| DC jack, 5 V only (DC-005) | back, lower left | U10 (1 GND, 2 +5V) |
| Speaker | closed chamber, centre | U5 (1 SP+, 2 SP-) |

Open: the real switch (photo and size), the DHT11 type (bare 4-pin sensor or 3-pin module). The firmware does not
read a DHT sensor yet.

## Case W: pine frame + printed parts (design B / D in wood)

Drawing: [concept-wood.svg](concept-wood.svg) (`python make_wood.py`). Planks: pine 300 x 40 x 6 mm (set of 10).

| Cut (straight cuts only) | Size | From |
|---|---|---|
| Top and bottom | 142 x 40 x 6 (2 pieces) | plank 1 |
| Left and right side | 84 x 40 x 6 (2 pieces) | plank 2 |

- Outer 142 x 99 x 42 mm (3 mm feet; 40 wood + 2 back panel), inside 130 x 84. A 140 mm top would leave 128 mm
  inside, exactly the board length.
- Printed: black front face (window, speaker slots and chamber, latches, light sensor), back panel (DC jack, DHT11
  vents), 4 corner brackets (16 x 16 x 3, 12 deep). About 90 g of PETG (rough estimate).
- One 12 mm hole in the top for the switch, 34 mm from the right end, 30 mm from the front (waits for the switch).
- Glue the top-left bracket: screws there would sit beside the ESP32 antenna.
- Measure the planks first: craft planks can differ by about 0.5 mm; the model takes the real width and thickness.

## Low-cost choice

Rough filament estimates (PETG at an assumed Rs 900 per kg; the slicer will give the real figure):

| Case | Filament | Cost |
|---|---|---|
| A Slim Block | about 105 g | about Rs 95 |
| B Retro Radio | about 130 g | about Rs 115 |
| D Budget Radio | about 120 g | about Rs 110 |
| A case sized for a small speaker | about 85 g | about Rs 75, plus a new speaker |

A smaller speaker saves only about Rs 30 of plastic, costs money itself and is quieter: **keep the present speaker**.

Ways D saves money: front skin of about 0.6 mm printed with the shell instead of smoked acrylic (test a strip
first; window film is the fallback), slide-in back instead of screws, speaker ring and latches printed in the shell,
front-down printing without supports, 0.2 mm layers, 3 walls, 10 % infill.

## Plan

1. **Choose** a concept and send the speaker sizes (diameter, depth, rim or mounting holes).
2. Model in **OpenSCAD** (parametric, like `../dotglow_case.scad`): shell, back plate, speaker holder, button cap.
3. **Test-fit print** first: a 20 mm slice with the latches and a speaker ring.
4. Render the finished design in **Blender** for pictures.
5. Print: PETG, 0.2 mm, 3 walls; smoked acrylic 134 x 37 x 2 in front.

### Features planned for every concept

- Four snap latches for the display (2 top, 2 bottom, at 32 and 96 mm), removable with a small screwdriver.
- Smoked acrylic window; light sensor hole on the front.
- Snooze / stopwatch button on top (12x12 switch to U4).
- Power at the back: a DC jack wired to the 5 V socket (pin 1 = ground, pin 2 = +5 V), or a USB-C extension.
- Closed speaker chamber with a small wire hole, separated from the electronics.
- Back plate with vent slots, screwed or snap fit.

### Before printing

- Replace the long screws with **12 mm M3 spacers** and short screws.
- Check that no chip or part sits at the display PCB edge where the latches grip.
