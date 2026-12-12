# DotGlow 32x8 green case with built-in feet (9.5 degree lean)

![front](renders/front.png)

For the **MAX7219-1588 four-in-one module** (four 1.5 inch matrices, 32 x 8) with a D1 mini inside.
170 x 52 mm face on two 11 mm feet, rounded top corners, acrylic front, screwed back cover.

> **Not printed yet, and the module size is assumed** (152 x 38.5 x 15 mm). Measure yours first, change
> `MOD_L`, `MOD_H`, `MOD_T` at the top of `case.scad`, and print `stl/fit.stl` before the whole case.

| File | What | Print |
|---|---|---|
| `stl/body.stl` | case and stand in one piece | front face down |
| `stl/cover.stl` | back cover with vents, module pads, D1 mini ledges | outside down |
| `stl/fit.stl` | only the front 9 mm, to check the module fits | front face down |
| `stl/acrylic.dxf` | 164 x 46 mm front, 2 mm, four 2.4 mm holes | laser cut |

Hardware: 8 x M2 x 8-10 mm self-tapping screws, double-sided foam tape for the D1 mini.
The D1 mini sits at the left end; its USB plug goes through the slot in the side wall.

Export again: `openscad -o stl/body.stl -D part=\"body\" case.scad` (body, cover, fit, acrylic).
