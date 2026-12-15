# DotGlow big display case (32x8 green, DotGlow V1 board and speaker below)

![front](renders/front.png)

For the **MAX7219-1588 four-in-one module** on top. The **DotGlow V1 board** (128 x 31.1 mm, rotated 180 degrees, components
facing the back) sits **below** the display and is joined to it by five wires. A **round speaker lies flat** beside the board and
sounds downwards, between the two built-in feet. 198 x 82 mm face, 54 mm deep, 9.5 degree lean, feet 16 mm.

> **Not printed yet. Several sizes are assumed:** display module 152 x 38.5 x 15 mm, speaker 45 x 10 mm, board
> component height. Measure yours and change the top of `case.scad`. Print `stl/fit.stl` first (the front 9 mm).

| File | What | Print |
|---|---|---|
| `stl/body.stl` | case, feet, divider, board blocks, speaker ring | front face down |
| `stl/cover.stl` | back cover with DC jack cradle, board posts, module pads, vents | outside down |
| `stl/fit.stl` | front 9 mm only, to test the display window | front face down |
| `stl/acrylic.dxf` | 192 x 41 mm acrylic over the display, four 2.4 mm holes | laser cut |

How it goes together (front to back): acrylic, display module (held by pads on the cover), divider with a slot for the five wires,
the board on four small blocks (three foam-tipped posts from the cover press it), speaker in its ring (glue it).
Under the board: a slot for the USB-C plug and the reset / boot buttons. On top: a 13 mm hole for a push switch (stopwatch, snooze).
At the back: a DC-005 jack in a cradle, 5 V only, to the board's `Power 5V` socket (U10).

Hardware: 8 x M2 x 8-10 mm self-tapping screws (4 front, 4 back share the corner bosses), foam tape, glue for the speaker and the jack.
The board's antenna end points to the left, away from the speaker magnet.
