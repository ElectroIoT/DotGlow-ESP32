# DotGlow speaker case: three designs

A case for the **4-module MAX7219 display + DotGlow V1 board behind it + a round speaker**, with a push switch on
top, a light sensor on the front, and a DHT11 and a DC jack at the back.

![The three designs](renders/lineup.jpg)

| | 1 Pine radio | 2 Printed radio | 3 Slim |
|---|---|---|---|
| Speaker | front | front | lies flat in the base, faces down |
| Body | pine planks + 4 printed brackets | one printed frame | one printed frame |
| Outside, W x H x D (mm) | 146 x 102 x 42 + feet | 138.8 x 94.8 x 42 + feet | 138.8 x 61.8 x 54, + 6 mm feet |
| Plastic, one set (estimate, [details](stl/PARTS.md)) | about 86 g | about 129 g | about 117 g |
| Print files, printed skin | [stl/1-pine](stl/1-pine) | [stl/2-printed](stl/2-printed) | [stl/3-slim](stl/3-slim) |
| Print files, acrylic front | [stl/1-pine-acrylic](stl/1-pine-acrylic) | [stl/2-printed-acrylic](stl/2-printed-acrylic) | [stl/3-slim-acrylic](stl/3-slim-acrylic) |
| Switch hole in the top, 13 mm | 38 mm from the right end, 32 mm from the front | in the frame | in the frame |

> ⚠️ **Experimental: not perfect yet.** The three designs are checked on the computer (no parts collide, display and
> board slide in), but only first test prints of the front exist (white filament blurred the digits, so there is now an
> acrylic version). The rest has **not been printed and fitted**, and the speaker, switch and sensor sizes are assumed
> (see "Measure before printing"). Print the clearance gauge first, expect to adjust, and tell us what you find.

## How the easy mount works

No snap latches and no screws on the display.

1. The **display drops into a pocket** in the face from the back and stands on a shelf. The pocket has a lead-in.
2. **Closing the back panel** holds it: three posts with foam tape press lightly on the DotGlow board.
3. The face goes in from the front with 4 screws; the back closes with 3 screws.
4. The speaker drops into a ring and a lid sits behind it (designs 1 and 2), or goes into a pod screwed from
   underneath (design 3).

## Front window: printed skin or smoked acrylic

| | Printed skin | Smoked acrylic (recommended) |
|---|---|---|
| Folders | `stl/1-pine`, `2-printed`, `3-slim` | `stl/1-pine-acrylic`, `2-printed-acrylic`, `3-slim-acrylic` |
| Front over the LEDs | 0.6 mm of the face filament | open window under a dark acrylic plate |
| Digits | soft; **white filament blurs them badly** (tried) | sharp, good contrast |
| Outside width, design 1 / 2 / 3 (mm) | 146 / 138.8 / 138.8 | **152 / 144.8 / 144.8** |
| Pine top and bottom (design 1) | 146 mm | **152 mm** |

**Print every part from one folder.** The acrylic version is 6 mm wider, so its frame, back and face do not fit the
printed-skin parts. Heights, depths and the switch hole position (38 mm from the right end in pine) are the same.

![Acrylic fronts](renders/acrylic-lineup.jpg)

### The acrylic plate

**Cut 139 x 45.5 mm**, the same for all three designs. Smoked grey (transparent) or red tinted, about 2 mm (1 or
3 mm also fit: it sits on top of the face). Do not use solid black. A cheaper test: clear sheet with dark window film
on it. Print the face in black or another dark colour, so no light edge shows through the tint.

Glue margin on the face: about **4 mm left, right and below** the window, and 6 mm or more above it.

1. Screw the face on first. The two upper screws end up under the acrylic; the clock opens from the back, so the face
   stays in.
2. Put a **thin** line of glue on the margin only, a little away from the window: clear silicone or UV glue, or thin
   double-sided tape. **No superglue:** it fogs and cracks acrylic.
3. Peel the protective film from the inner side, press the plate on, level with the top and sides of the face, and
   peel the outer film.

The display touches the back of the plate.

## Display clearance: 1, 1.5 or 2 mm

Print the **gauge** first (`stl/fit-test/`, about 15 minutes each). It is the left end of the pocket. Push your
display into it and choose the size that slides in without force; then print that face.

| File suffix | Free space at each side | Free space above | Pocket, W x H (mm) |
|---|---|---|---|
| `gap-1.0mm` | 1 mm | 2 mm | 130 x 34 |
| `gap-1.5mm` (start here) | 1.5 mm | 3 mm | 131 x 35 |
| `gap-2.0mm` | 2 mm | 3 mm (the upper screw bars set the limit) | 132 x 35 |

If it rattles, push a strip from `stl/fit-test/shims.stl` (0.5, 1, 1.5 mm) or a bit of foam tape beside it.
Only the face and the gauge change with the clearance.

## Pictures

| | Front | Back | Exploded |
|---|---|---|---|
| 1 Pine radio | ![](renders/1-pine-front.jpg) | ![](renders/1-pine-back.jpg) | ![](renders/1-pine-exploded.jpg) |
| 2 Printed radio | ![](renders/2-printed-front.jpg) | ![](renders/2-printed-back.jpg) | ![](renders/2-printed-exploded.jpg) |
| 3 Slim | ![](renders/3-slim-front.jpg) | ![](renders/3-slim-back.jpg) | ![](renders/3-slim-exploded.jpg) |

Inside (back panel removed): [pine](renders/1-pine-inside.jpg), [slim](renders/3-slim-inside.jpg).
Underside of the slim case: [speaker slots and feet](renders/3-slim-underside.jpg).
The wood grain and the lit digits are drawn by the render program; your wood and display will differ a little.

## Parts to buy

| Part | Qty | Note |
|---|---|---|
| Screw M2.6 x 8, countersunk, self-tapping | 7 (design 3: 9) | face 4, back 3, slim pod 2 |
| Round speaker, about 45 x 10 mm | 1 | the one you have |
| 12 x 12 momentary push switch with round cap | 1 | to socket U4 |
| 5 mm LDR | 1 | to U3 |
| DHT11 (sensor or small module) | 1 | to U6; the firmware does not read it yet |
| DC-005 jack (PCB type) | 1 | to U10, **5 V only** |
| JST XA leads: 2-pin x 4, 3-pin x 1 | | button, sensor, speaker, jack; DHT11 |
| Foam tape, 2 mm | | on the posts and behind the speaker |
| Smoked acrylic 139 x 45.5 mm + clear glue or thin double-sided tape | 1 | only for the acrylic version |
| Glue (cyanoacrylate or epoxy) | | brackets, switch holder, jack |
| Rubber stick-on feet | 4 | designs 1 and 2 (design 3 has printed feet) |
| 5 V, 2 A adapter, centre positive | 1 | |
| Pine plank 300 x 40 x 6 mm | 2 | design 1 only |

## Pine cut list (design 1)

Straight cuts only. **Acrylic version: top and bottom are 152 mm**; cut one 152 and one 90 from each of two planks.
Measure your planks first; if they are not 40 x 6 mm, change `plank_w` and `plank_t` and export
again.

| Piece | Qty | Size (mm) | From |
|---|---|---|---|
| Top and bottom | 2 | 146 x 40 x 6 | plank 1 |
| Left and right side | 2 | 90 x 40 x 6 | plank 2 |

Drill the 13 mm switch hole in the **top** plank: centre 38 mm from the right end and 32 mm from the front edge.
The top and bottom planks cover the ends of the side planks.

## Print settings

PETG or PLA, 0.2 mm layers, 3 walls, 15 % infill, **no supports**. Every STL is already turned the way it prints
(face: front down; back: outside down; frame: back edge down; bracket: legs down; pod: closed end down). The
largest part is 152 x 102 mm (back of design 1, acrylic). The printed skin in front of the LEDs is 0.6 mm: first layers slow. If you do not like
how the digits look through it, use the acrylic face instead.

## Assembly

### Design 1: pine frame
1. Cut, drill and sand the wood. Oil or varnish it before gluing anything to the outside.
2. Glue a bracket near each end of the top and bottom planks: **6 mm in from the end**, legs at the **back edge**
   (flush), one leg along the plank and one pointing to where the side plank goes. The square bar then stops 2 mm
   behind the front edge.
3. Glue the side planks to the upright legs. Check that the frame is square: the face must slide into the front.
   (The legs also have holes for 6 mm screws, if you can reach them. Keep metal away from the top left corner: the
   antenna is there.)
4. Continue with "All designs". Stick four rubber feet underneath.

### Design 2: printed frame
Nothing to glue: continue with "All designs".

### All designs
1. **Switch:** put it in the switch holder, solder its lead, pass the cap through the top and glue the holder's
   flanges under the top.
2. **Light sensor:** glue the LDR into its tube from behind the face.
3. **Speaker, designs 1 and 2:** lay it in the ring, wires out through the notch, put foam on the lid's ribs and
   set the lid on its ledges.
   **Speaker, design 3:** push it into the pod, face outwards, with foam behind it; lead the wires out of the slot;
   place the pod on the floor of the frame and screw it from underneath (2 screws). Push in the four feet.
4. Slide the **face** into the frame from the front and drive the 4 screws. (Acrylic version: glue the plate on
   after this step.)
5. **Back panel:** glue the DC jack into its cradle and the DHT11 into its pocket. Stick foam tape on the tips of
   the three board posts.
6. Put the **display** (with the board on it) into the pocket from behind. Plug in the leads.
7. Close the back with 3 screws (the top left corner has none, because of the antenna).

| Part | Socket | Pins |
|---|---|---|
| Push switch | U4 | 1 GND, 2 IO4 |
| Light sensor | U3 | 1 3V3, 2 IO1 |
| DHT11 | U6 | 1 GND, 2 DATA, 3 3V3 (check the order printed on your sensor) |
| DC jack | U10 | 1 GND, 2 +5V (check with a meter: never more than 5 V) |
| Speaker | U5 | 1 SP+, 2 SP- |

USB, RESET and BOOT are inside: update over the air from the app, or take the back off. The back has two keyhole
slots, 32 mm apart, for hanging the clock on a wall.

## Measure before printing

| Value in the model | Assumed | Setting |
|---|---|---|
| Speaker diameter, depth | 45, 10 mm | `spk_d`, `spk_t` |
| Switch body, cap diameter, bottom to cap top | 12, 12.6, 12.5 mm | `switch_body`, `switch_cap`, `switch_h` |
| **LED front to the back of the DotGlow board** | 26 mm (photos: 25.5 to 26) | `stack` |
| LED front to the back of the plugs and wires | 38 mm | `plug_reach` |
| Plank width, thickness | 40, 6 mm | `plank_w`, `plank_t` |
| DHT11 | fits a pocket 30 x 20 mm (design 3: 18 x 34) | `dht_x`, `dht_z` |

Also try your plugs: in designs 1 and 2 there is about 13 mm behind the board for the sockets and plugs (design 3
has 25 mm). The posts expect a **V1 board** (they press on empty spots and on the ESP32 module) and stop 1 mm short
of it; fill the rest with foam tape. **Measure `stack` before printing a back panel:** a post that is too long stops
the back from closing.

## Files

| File | What |
|---|---|
| `speaker_case.scad` | the whole model (OpenSCAD); `design = "pine" / "printed" / "slim"`, `window = "skin" / "acrylic"` |
| `export.py` | writes every STL and [stl/PARTS.md](stl/PARTS.md), checks that each part is one closed body |
| `render.py` | the pictures (Blender: `blender -b -P render.py`) |
| `NOTES.md`, `concept-*.svg` | photo measurements and the earlier concept drawings |

```powershell
python export.py
```

Autodesk Fusion: use *Insert > Insert Mesh* to open the STLs. OpenSCAD cannot write STEP files.
