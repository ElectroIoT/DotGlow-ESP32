# DotGlow speaker case: photo notes and plan

A new case for the **4-module display + DotGlow V1 board stacked behind it + a round speaker**. These are the
working notes. Status: **three designs modelled** (pine radio, printed radio, slim with the speaker facing down),
see [README.md](README.md). The model dropped the snap latches of the concepts for a drop-in pocket held by posts
on the back panel. The tables below are the starting point: the drawings and the 140 mm sizes are the concept stage.

| Concept | Drawing | Size W x H x D (mm) | Speaker |
|---|---|---|---|
| A Slim Block | [concept-a.svg](concept-a.svg) | 140 x 68 x 54 | lies flat in the base, fires down |
| B Retro Radio | [concept-b.svg](concept-b.svg) | 140 x 96 x 46 | stands below the display, fires forward |
| C Floating Pod | [concept-c.svg](concept-c.svg) | 140 x 73 x 58 | round pod under a floating bar, 360° slots |
| **D Budget Radio (suggested)** | [concept-d.svg](concept-d.svg) | 140 x 94 x 42 | as B, with the present speaker |

Measurements: [stack-and-latch.svg](stack-and-latch.svg) (its latch is not used any more). Regenerate with `python make_concepts.py`.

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

## Part placement

Concept drawing: [layout-d.svg](layout-d.svg) (`python make_layout.py`). The model keeps these places.

| Part | Place in the case | Board socket (pins) |
|---|---|---|
| Push switch (momentary): stopwatch, snooze, stop | top, right, towards the back | U4 (1 GND, 2 IO4) |
| Light sensor, 5 mm LDR | front, lower right | U3 (1 3V3, 2 IO1) |
| DHT11 | own pocket on the back panel, right, air slots | U6 (1 GND, 2 DATA, 3 3V3) |
| DC jack, 5 V only (DC-005) | back, lower left | U10 (1 GND, 2 +5V) |
| Speaker | closed chamber (front or down firing) | U5 (1 SP+, 2 SP-) |

Open: the real switch (photo and size), the speaker size, the DHT11 type (bare 4-pin sensor or 3-pin module). The
firmware does not read a DHT sensor yet.

## Model decisions

- Front: first test in white filament (2026-11-29) lights up but blurs the digits. Added `window = "acrylic"`: open
  window and a smoked acrylic plate glued on the face.
- Acrylic version made 6 mm wider (`acr_extra`) for about 4 mm of glue margin beside the window; plate 139 x 45.5,
  pine top and bottom 152. It has its own STL folders.
- Correction (2026-11-29): the first model put the back of the DotGlow board 23.8 mm behind the front, although the
  photos say 25.5 to 26 behind the LEDs. The posts were about 2 mm too long. Now `stack = 26`. Back panels exported
  before this are wrong.
- Display fit: free space of 1, 1.5 or 2 mm beside the display, chosen with the printed gauge. It stands on a shelf;
  above it there is twice that, at most 3 mm (the upper screw bars).
- No latches (printed upright they break) and no screws on the display: foam tipped posts on the back panel.
- The posts press at (28, 10), (41, 16) and on the ESP32 module at (102, 20), in the V1 board's component view
  (mm from the top left corner), checked against the V1 PCB drawing.
- Frame sizes do not change with the clearance. Pine cuts: 146 mm x 2 and 90 mm x 2 (earlier notes said 142 and 84,
  then 87: those are obsolete).
- No back screw at the top left corner, next to the antenna.

Estimates of the filament for the finished designs are in [stl/PARTS.md](stl/PARTS.md). Keeping the present speaker
remains the cheapest choice: a smaller one saves little plastic, costs money and is quieter.
