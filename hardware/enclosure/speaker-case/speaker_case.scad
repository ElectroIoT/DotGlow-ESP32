// DotGlow speaker case: the 4-module display with the DotGlow V1 board behind it and a round speaker.
//
//   design = "pine"     speaker in front; a frame of pine planks (40 wide x 6 thick) joined by 4 printed brackets
//   design = "printed"  speaker in front; the same case with one printed frame instead of the planks
//   design = "slim"     speaker lying flat in the base, facing down; low and deeper, one printed frame
//
// "pine" and "printed" share the face and the speaker lid. Nothing snaps: the display drops into a pocket in the
// face from the back, and closing the back panel holds the boards with foam tipped posts.
//
//   python export.py            writes every STL (all designs, 1 / 1.5 / 2 mm display clearance)
//
// Assembly coordinates: X across (left to right seen from the front), Y depth (0 = front face),
// Z up (0 = underside of the bottom wall). Printed parts are exported lying flat.

design = "pine";     // pine | printed | slim
part   = "assembly"; // see the list at the end

/* [Display fit] */
disp_clear = 1.5;    // free space beside the display in its pocket, per side: 1, 1.5 or 2 mm (above: twice, max 3)
post_gap   = 1.0;    // post tip to the back of the DotGlow board; fill it with foam tape

/* [Your parts: measure these] */
spk_d        = 45;   // speaker diameter
spk_t        = 10;   // speaker depth
plank_t      = 6;    // plank thickness (pine)
plank_w      = 40;   // plank width = depth of the pine and printed cases
slim_depth   = 52;   // depth of the slim case without its back panel: room for the speaker lying flat
foot_h       = 6;    // feet of the slim case: the sound leaves under it
switch_cap   = 12.6; // diameter of the switch cap that passes through the top
switch_body  = 12;   // square body of the switch
switch_h     = 12.5; // underside of the switch body to the top of its cap
switch_proud = 1.5;  // how far the cap stands above the case

/* [Display and board] */
disp_w = 128; disp_h = 32; matrix_t = 8; pcb_h = 31.1; pcb_t = 1.6;
stack      = 26;     // LED front to the back of the DotGlow board (read from photos as 25.5 to 26: measure!)
plug_reach = 38;     // LED front to the back of the plugs and wires

/* [Case] */
base_w     = 134;    // inside width (128 mm boards + 3 mm each side)
acr_extra  = 6;      // the acrylic version is this much wider: glue margin beside the window
face_t     = 2.0;
window     = "skin"; // skin = thin printed front over the LEDs; acrylic = open window under a smoked acrylic strip
skin       = 0.6;    // thickness of the printed skin
acr_t      = 2;      // acrylic strip thickness (any, it sits on top of the face)
acr_below  = 4;      // glue margin under the window: how far the strip reaches below the display
back_t     = 2.0;
print_wall = 2.4;    // wall of the printed frame
print_r    = 4;      // corner radius of the printed case
wall       = 1.6;
tol        = 0.25;
shelf_t    = 2.0;
rim_d      = 4;      // how far the pocket rim reaches back behind the face
chamber_y  = 26;     // back of the speaker chamber
boss       = 7;      // square screw bar in each corner
br_leg     = 16; br_t = 2.4; br_d = 14;
screw      = 2.9;    // clearance hole for a 2.6 mm screw
pilot      = 2.1;    // pilot for a 2.6 mm screw in plastic
cs_d       = 5.0;    // countersink

$fn = 64;

// ---------- derived ----------
c      = disp_clear;
play_top = min(2 * c, 3);          // free height above the standing display (the upper screw bars start at 3)
in_w   = base_w + (window == "acrylic" ? acr_extra : 0);
slim   = design == "slim";
wt     = design == "pine" ? plank_t : print_wall;
depth  = slim ? slim_depth : plank_w;
bay    = slim ? spk_t + 3 : spk_d + 1;   // height of the space under the display
in_h   = bay + shelf_t + 42;             // inside height (pine: the length of the side planks)
out_w  = in_w + 2 * wt;
out_h  = in_h + 2 * wt;
x_in   = wt;
z_in   = wt;
disp_x = x_in + (in_w - disp_w) / 2;
disp_z = z_in + bay + shelf_t;      // the display rests on the shelf
acrylic  = window == "acrylic";
y_matrix = acrylic ? 0 : skin;      // with acrylic the display touches the strip
y_solder = y_matrix + stack;        // component side of the DotGlow board (faces the back)
y_dpcb   = y_matrix + matrix_t;
y_board  = y_solder - pcb_t;
y_post   = skin + stack + post_gap; // one back panel for both windows
acr_z    = [disp_z - acr_below, z_in + in_h - tol];
pcb_z    = disp_z + (disp_h - pcb_h) / 2;
spk_x  = out_w / 2;
spk_z  = z_in + bay / 2;                 // front speaker: height of its centre
pod_r  = spk_d / 2 + 2;                  // slim: outside radius of the speaker pod
spk_y  = face_t + 0.5 + pod_r;           // slim speaker: how far back its centre is
ears   = [-1, 1];
function ear_x(s) = spk_x + s * (pod_r + 3.5);
cw     = spk_d / 2 + 1.5;             // half inside width of the speaker chamber
ldr_x  = x_in + in_w - 15;
ldr_z  = slim ? z_in + 7 : z_in + 34;
sw_x   = x_in + in_w - 32;
sw_y   = slim ? 38 : 32;
jack_x = x_in + (slim ? 16 : 26);
jack_z = z_in + 22;
dht_x  = slim ? [x_in + in_w - 23, x_in + in_w - 5] : [x_in + in_w - 38, x_in + in_w - 8];   // DHT11 pocket on the back panel
dht_z  = slim ? [z_in + 10, z_in + 44] : [z_in + 18, z_in + 38];
drop   = switch_h - wt - switch_proud;   // underside of the switch below the inside of the top

// posts on the back panel: spots on the V1 board with no parts (component view mm: x, y, height of what is there)
board_spots = [[28, 10, 0], [41, 16, 0], [102, 20, 3.1]];   // the third one rests on the ESP32 module
function spot_x(s) = disp_x + disp_w - s[0];
function spot_z(s) = pcb_z + pcb_h - s[1];

// corners as [which way is inwards in x, in z]; [1, -1] is the top left corner, next to the antenna
corners = [[1, 1], [-1, 1], [-1, -1], [1, -1]];
function boss_x(k) = k[0] > 0 ? x_in + boss / 2 : x_in + in_w - boss / 2;
function boss_z(k) = k[1] > 0 ? z_in + boss / 2 : z_in + in_h - boss / 2;
back_corners = [[1, 1], [-1, 1], [-1, -1]];                 // no back screw next to the antenna

if (part == "info") {
    echo(str("Design ", design, ", display clearance ", c, " mm"));
    echo(str("Outside ", out_w, " x ", out_h, " x ", depth + back_t, " mm (without feet)"));
    if (design == "pine")
        echo(str("Cut: top and bottom ", out_w, " mm (2 pieces), sides ", in_h, " mm (2 pieces), ", plank_w, " x ", plank_t));
    echo(str("Acrylic strip ", in_w - 2 * tol, " x ", acr_z[1] - acr_z[0], " mm"));
    echo(str("Switch hole ", switch_cap + 0.4, " mm: ", out_w - sw_x, " mm from the right end, ", sw_y, " mm from the front"));
}

module box(x1, x2, y1, y2, z1, z2) translate([x1, y1, z1]) cube([x2 - x1, y2 - y1, z2 - z1]);
module ycyl(x, y1, y2, z, d) translate([x, y1, z]) rotate([-90, 0, 0]) cylinder(d = d, h = y2 - y1);
module rbox(x1, x2, y1, y2, z1, z2, r) hull() for (x = [x1 + r, x2 - r], z = [z1 + r, z2 - r]) ycyl(x, y1, y2, z, 2 * r);

// ---------- face ----------
module grille() {
    r = spk_d / 2 - 2;
    intersection() {
        ycyl(spk_x, -1, face_t + 1, spk_z, 2 * r);
        for (i = [-7 : 7]) box(spk_x - r, spk_x + r, -1, face_t + 1, spk_z + i * 3.4 - 0.95, spk_z + i * 3.4 + 0.95);
    }
}

// the rim that holds the display: open at the back, with a lead-in so the module finds its own way
module display_rim() {
    side = (in_w - disp_w) / 2 - tol - c;            // thickness of the side rims
    lead = max(0, min(1.2, side - 0.35));
    px1 = disp_x - c;  px2 = disp_x + disp_w + c;
    pz2 = disp_z + disp_h + play_top;
    y2 = face_t + rim_d;
    difference() {
        box(x_in + tol, x_in + in_w - tol, face_t - 0.01, y2, disp_z - 0.01, pz2 + 1.6);
        box(px1, px2, face_t - 0.5, y2 + 0.5, disp_z, pz2);
        hull() {
            box(px1, px2, y2 - lead - 0.01, y2 - lead, disp_z, pz2);
            box(px1 - lead, px2 + lead, y2, y2 + 0.01, disp_z, pz2 + lead);
        }
        // room for the two upper screw bars
        for (k = corners) if (k[1] < 0)
            box(boss_x(k) - boss / 2 - 0.3, boss_x(k) + boss / 2 + 0.3, face_t - 0.5, y2 + 0.5, z_in + in_h - boss - 0.3, z_in + in_h + 1);
    }
}

module face() {
    difference() {
        union() {
            box(x_in + tol, x_in + in_w - tol, 0, face_t, z_in + tol, z_in + in_h - tol);
            // shelf: the display stands on it, the speaker chamber ends under it
            box(x_in + tol, x_in + in_w - tol, face_t - 0.01, chamber_y - 2, z_in + bay, disp_z);
            display_rim();
            // front speaker: seat ring and chamber
            if (!slim) intersection() {
                difference() {
                    ycyl(spk_x, face_t - 0.01, face_t + 4, spk_z, spk_d + 3.6);
                    ycyl(spk_x, face_t - 0.5, face_t + 5, spk_z, spk_d + 0.6);
                }
                box(0, out_w, 0, chamber_y, z_in + tol, z_in + bay + 0.01);
            }
            // side walls of the speaker chamber, with ledges for the lid
            if (!slim) for (s = [-1, 1]) {
                box(spk_x + s * cw - (s < 0 ? wall : 0), spk_x + s * cw + (s > 0 ? wall : 0), face_t - 0.01, chamber_y, z_in + tol, z_in + bay + 0.01);
                translate([spk_x + s * cw, chamber_y - 4, z_in + tol])
                    linear_extrude(bay - tol) polygon([[0, -1], [-s * 1.0, 0], [-s * 1.0, 0.4], [0, 0.4]]);
            }
            // light sensor tube
            difference() {
                ycyl(ldr_x, face_t - 0.01, face_t + 4, ldr_z, 8);
                ycyl(ldr_x, face_t - 0.5, face_t + 5, ldr_z, 5.3);
            }
        }
        // window: a thin skin in front of the LEDs, or open for the acrylic strip
        box(disp_x - c, disp_x + disp_w + c, acrylic ? -1 : skin, face_t + 0.001, disp_z, disp_z + disp_h + play_top);
        if (!slim) grille();
        ycyl(ldr_x, -1, face_t + 5, ldr_z, 5.3);
        // speaker wires leave the chamber here
        if (!slim) box(spk_x + cw - 1, spk_x + cw + wall + 1, chamber_y - 8, chamber_y - 5, z_in + bay - 6, z_in + bay - 2);
        // four countersunk screws into the corner bars
        for (k = corners) {
            ycyl(boss_x(k), -1, face_t + 1, boss_z(k), screw);
            translate([boss_x(k), -0.01, boss_z(k)]) rotate([-90, 0, 0]) cylinder(d1 = cs_d, d2 = screw, h = 1.15);
        }
    }
}

// ---------- speaker lid: drops onto the ledges from the back; two posts on the back panel hold it ----------
module spk_lid() {
    box(spk_x - cw + 0.15, spk_x + cw - 0.15, chamber_y - 3.6, chamber_y - 1.8, z_in + tol, z_in + bay - 0.15);
    // two ribs that press the speaker through a strip of foam
    for (s = [-1, 1]) box(spk_x + s * 9 - 1, spk_x + s * 9 + 1, face_t + spk_t + 2, chamber_y - 3.5, z_in + 8, z_in + bay - 8);
}

// ---------- corner bracket, drawn for the lower left corner; y = 0 is the face end ----------
module bracket() {
    len = plank_w - face_t;
    difference() {
        union() {
            box(0, boss, 0, len, 0, boss);                       // screw bar
            box(0, br_leg, len - br_d, len, 0, br_t);            // legs against the planks
            box(0, br_t, len - br_d, len, 0, br_leg);
        }
        ycyl(boss / 2, -1, 10, boss / 2, pilot);
        ycyl(boss / 2, len - 10, len + 1, boss / 2, pilot);
        translate([11.5, len - br_d / 2, -1]) cylinder(d = 2.8, h = br_t + 2);
        translate([-1, len - br_d / 2, 11.5]) rotate([0, 90, 0]) cylinder(d = 2.8, h = br_t + 2);
    }
}

module bracket_at(k) {
    translate([k[0] > 0 ? x_in : x_in + in_w, face_t, k[1] > 0 ? z_in : z_in + in_h])
        mirror([k[0] > 0 ? 0 : 1, 0, 0]) mirror([0, 0, k[1] > 0 ? 0 : 1]) bracket();
}
module brackets() for (k = corners) bracket_at(k);

// ---------- printed frame (design "printed"): walls and screw bars in one ----------
module frame() {
    difference() {
        rbox(0, out_w, 0, depth, 0, out_h, print_r);
        box(x_in, x_in + in_w, -1, depth + 1, z_in, z_in + in_h);
        switch_hole();
        if (slim) {
            // sound slots under the speaker, screws for the pod
            intersection() {
                translate([spk_x, spk_y, -1]) cylinder(r = spk_d / 2 - 2, h = wt + 2);
                for (i = [-6 : 6]) box(spk_x + i * 3.4 - 0.95, spk_x + i * 3.4 + 0.95, spk_y - spk_d, spk_y + spk_d, -1, wt + 1);
            }
            for (s = ears) translate([ear_x(s), spk_y, 0]) {
                translate([0, 0, -1]) cylinder(d = screw, h = wt + 2);
                translate([0, 0, -0.01]) cylinder(d1 = cs_d, d2 = screw, h = 1.15);
            }
            for (f = feet_spots) translate([f[0], f[1], -1]) cylinder(d = 4.2, h = wt + 2);
        }
    }
    for (k = corners) difference() {
        box(boss_x(k) - boss / 2 - 0.01, boss_x(k) + boss / 2 + 0.01, face_t, depth, boss_z(k) - boss / 2 - 0.01, boss_z(k) + boss / 2 + 0.01);
        ycyl(boss_x(k), face_t - 1, face_t + 10, boss_z(k), pilot);
        ycyl(boss_x(k), depth - 10, depth + 1, boss_z(k), pilot);
    }
}

// slim case: the pod that closes the speaker onto the base, screwed from underneath
module pod() {
    h = bay - 0.5;
    translate([0, 0, z_in]) difference() {
        union() {
            translate([spk_x, spk_y, 0]) cylinder(r = pod_r, h = h);
            for (s = ears) hull() {
                translate([ear_x(s), spk_y, 0]) cylinder(d = 8, h = h);
                translate([spk_x + s * (pod_r - 3), spk_y, 0]) cylinder(d = 8, h = h);
            }
        }
        translate([spk_x, spk_y, -1]) cylinder(d = spk_d + 0.6, h = h - 1.4 + 1);       // the speaker
        for (s = ears) translate([ear_x(s), spk_y, -1]) cylinder(d = pilot, h = 9);
        translate([spk_x - 3, spk_y + spk_d / 2 - 2, h - 5]) cube([6, 8, 3]);              // wires, at the back
    }
}

feet_spots = [for (x = [14, out_w - 14], y = [9, slim_depth - 9]) [x, y]];
module foot() {
    cylinder(d1 = 11, d2 = 13, h = foot_h);
    translate([0, 0, foot_h - 0.01]) cylinder(d = 4, h = print_wall);
}
module feet() for (f = feet_spots) translate([f[0], f[1], -foot_h]) foot();
module switch_hole() translate([sw_x, sw_y, z_in + in_h - 1]) cylinder(d = switch_cap + 0.4, h = wt + 2);

// ---------- back panel ----------
module dc_cradle() {
    // DC-005 PCB jack: body 9 x 11 x 14.2, plug axis 6.5 above the pin side (pins down)
    y1 = depth - 14.2;
    difference() {
        box(jack_x - 4.5 - 1.4, jack_x + 4.5 + 1.4, y1 + 5, depth + 0.01, jack_z - 6.5 - 1.4, jack_z + 1);
        box(jack_x - 4.7, jack_x + 4.7, y1 - 1, depth, jack_z - 6.7, jack_z + 8);
        box(jack_x - 3, jack_x + 3, y1 + 4, depth - 3, jack_z - 10, jack_z - 6);   // pins
    }
}

module post(x, y_tip, z) {
    d = slim ? 7 : 6;
    ycyl(x, y_tip, depth + 0.01, z, d);
    translate([x, depth - 2.5, z]) rotate([-90, 0, 0]) cylinder(d1 = d, d2 = d + 3, h = 2.51);
}

module keyhole(x, z) {
    ycyl(x, depth - 1, depth + back_t + 1, z, 7.5);
    hull() for (dz = [0, 7]) ycyl(x, depth - 1, depth + back_t + 1, z + dz, 3.8);
}

module back() {
    r = design == "pine" ? 2 : print_r;
    difference() {
        union() {
            rbox(0, out_w, depth, depth + back_t, 0, out_h, r);
            dc_cradle();
            // DHT11 pocket: walls around the sensor, closed off from the warm boards
            difference() {
                box(dht_x[0] - wall, dht_x[1] + wall, depth - 11, depth + 0.01, dht_z[0] - wall, dht_z[1] + wall);
                box(dht_x[0], dht_x[1], depth - 12, depth, dht_z[0], dht_z[1]);
                box(dht_x[0] - wall - 1, dht_x[0] + 1, depth - 11, depth - 6, dht_z[1] - 6, dht_z[1] - 2);   // wires
            }
            for (s = board_spots) post(spot_x(s), y_post + s[2], spot_z(s));
            if (!slim) for (s = [-1, 1]) post(spk_x + s * 12, chamber_y - 1.7, spk_z);     // hold the speaker lid
        }
        // DC plug
        ycyl(jack_x, depth - 1, depth + back_t + 1, jack_z, 6.6);
        ycyl(jack_x, depth + 1, depth + back_t + 1, jack_z, 11.5);
        // DHT11 air slots
        for (i = [0 : floor((dht_x[1] - dht_x[0] - 5) / 4.4)]) box(dht_x[0] + 3 + i * 4.4, dht_x[0] + 5 + i * 4.4, depth - 0.5, depth + back_t + 1, dht_z[0] + 2, dht_z[1] - 2);
        // vents behind the electronics, in the gap between the posts
        for (i = [-3 : 3]) box(spk_x + i * 5.5 - 1.3, spk_x + i * 5.5 + 1.3, depth - 1, depth + back_t + 1, disp_z + 2, disp_z + 19);
        // hang it on a wall: two screws 32 mm apart
        for (s = [-1, 1]) keyhole(spk_x + s * 16, disp_z + 25);
        for (k = back_corners) {
            ycyl(boss_x(k), depth - 1, depth + back_t + 1, boss_z(k), screw);
            translate([boss_x(k), depth + back_t - 1.14, boss_z(k)]) rotate([-90, 0, 0]) cylinder(d1 = screw, d2 = cs_d, h = 1.15);
        }
        translate([spk_x, depth + back_t - 0.6, z_in + 5]) rotate([90, 0, 180])
            linear_extrude(1) text("DotGlow  5V", size = 6, halign = "center", font = "Arial:style=Bold");
    }
}

// ---------- push switch holder: glued under the top ----------
module switch_holder() {
    top = z_in + in_h;
    s = switch_body + 0.4;
    hw = 1.6;
    difference() {
        union() {
            box(sw_x - s / 2 - hw, sw_x + s / 2 + hw, sw_y - s / 2 - hw, sw_y + s / 2 + hw, top - drop - 1.2, top);
            box(sw_x - s / 2 - 6, sw_x + s / 2 + 6, sw_y - s / 2 - hw, sw_y + s / 2 + hw, top - 1.6, top);        // glue flanges
        }
        box(sw_x - s / 2, sw_x + s / 2, sw_y - s / 2, sw_y + s / 2, top - drop, top + 1);                        // the switch
        box(sw_x - s / 2 + 1, sw_x + s / 2 - 1, sw_y - s / 2 + 1, sw_y + s / 2 - 1, top - drop - 3, top);        // pins
        box(sw_x - s / 2 - hw - 1, sw_x - s / 2 + 2, sw_y - 2.5, sw_y + 2.5, top - drop - 3, top - drop + 1.2);  // wires
    }
}

// ---------- small helpers ----------
// the left end of the display pocket: print it first and try your display in it
module gauge() {
    intersection() {
        face();
        box(0, disp_x + 24, -1, face_t + rim_d, disp_z - shelf_t - 1, z_in + in_h);
    }
    difference() {
        box(x_in + tol, x_in + 20, 0, face_t, disp_z - 12, disp_z - shelf_t - 0.9);
        translate([x_in + 10, face_t - 0.6, disp_z - 10]) rotate([90, 0, 180])
            linear_extrude(1) text(str(c, " mm"), size = 4.5, halign = "center", font = "Arial:style=Bold");
    }
}

// strips to push between the display and the rim if it rattles
module shims() {
    for (i = [0 : 2], j = [0 : 1]) translate([j * 28, i * 8, 0]) cube([24, rim_d, 0.5 * (i + 1)]);
}

// ---------- reference shapes (not printed) ----------
module plank(name) {
    difference() {
        if (name == "bottom")     box(0, out_w, 0, plank_w, 0, wt);
        else if (name == "top")   box(0, out_w, 0, plank_w, z_in + in_h, out_h);
        else if (name == "left")  box(0, wt, 0, plank_w, z_in, z_in + in_h);
        else                      box(x_in + in_w, out_w, 0, plank_w, z_in, z_in + in_h);
        switch_hole();
    }
}
module wood() for (n = ["bottom", "top", "left", "right"]) plank(n);

module matrix() box(disp_x, disp_x + disp_w, y_matrix + 0.01, y_dpcb, disp_z, disp_z + disp_h);
module display_pcb() box(disp_x, disp_x + disp_w, y_dpcb, y_dpcb + pcb_t, pcb_z, pcb_z + pcb_h);
module display() { matrix(); display_pcb(); }
module board_pcb() {
    box(disp_x, disp_x + disp_w, y_board, y_solder, pcb_z, pcb_z + pcb_h);
}
module board_parts() {
    // pin header at the right end, long screws with spacers at the left end
    box(disp_x + 124, disp_x + 127, y_dpcb + pcb_t, y_board, pcb_z + 9, pcb_z + 22);
    for (z = [3, pcb_h - 3]) ycyl(disp_x + 3, y_dpcb + pcb_t, y_board, pcb_z + z, 5);
    box(disp_x + 8.4, disp_x + 34.6, y_solder, y_solder + 3.1, pcb_z + 5.8, pcb_z + 24.8);          // ESP32 module
    for (p = [[117.2, 17], [65.5, 12.5]]) ycyl(disp_x + p[0], y_solder, y_solder + 7.7, pcb_z + p[1], 6.4);  // capacitors
    box(disp_x + 53, disp_x + 63, y_solder, y_solder + 3.3, pcb_z + 23, pcb_z + 31);                // USB-C
}
module plugs() box(disp_x + 61, disp_x + 119, y_solder, y_matrix + plug_reach, pcb_z + 0.6, pcb_z + 7);   // JST sockets and plugs
// smoked acrylic strip, glued to the front of the face
module acrylic_strip() box(x_in + tol, x_in + in_w - tol, -acr_t, 0, acr_z[0], acr_z[1]);
module dotglow_board() { board_pcb(); board_parts(); plugs(); }
module speaker() {
    if (slim) translate([spk_x, spk_y, z_in + 0.01]) {
        cylinder(d = spk_d, h = 3);
        translate([0, 0, 2.9]) cylinder(d = spk_d * 0.62, h = spk_t - 2.9);
    }
    else {
        ycyl(spk_x, face_t + 0.02, face_t + 3, spk_z, spk_d);
        ycyl(spk_x, face_t + 2.9, face_t + spk_t, spk_z, spk_d * 0.62);
    }
}
module dc_jack() difference() {
    box(jack_x - 4.5, jack_x + 4.5, depth - 14.2, depth - 0.01, jack_z - 6.5, jack_z + 4.5);
    ycyl(jack_x, depth - 9, depth + 1, jack_z, 6.4);
}
module dht11() box(dht_x[0] + 1, dht_x[1] - 1, depth - 9, depth - 0.5, dht_z[0] + 2, dht_z[1] - 2);
module switch_base() box(sw_x - switch_body / 2, sw_x + switch_body / 2, sw_y - switch_body / 2, sw_y + switch_body / 2, z_in + in_h - drop + 0.01, z_in + in_h - 0.2);
module switch_top() translate([sw_x, sw_y, z_in + in_h - 0.2]) cylinder(d = switch_cap - 0.4, h = wt + switch_proud + 0.2);
module push_switch() { switch_base(); switch_top(); }
module ldr() ycyl(ldr_x, 0.4, 4.5, ldr_z, 5);
module components() { display(); dotglow_board(); speaker(); dc_jack(); dht11(); push_switch(); ldr(); }

module assembly() {
    color([0.12, 0.13, 0.15]) { face(); back(); }
    color([0.2, 0.22, 0.27]) { if (slim) { pod(); feet(); } else spk_lid(); switch_holder(); }
    if (design == "pine") { color([0.85, 0.68, 0.43]) wood(); color("dodgerblue") brackets(); }
    else color([0.17, 0.19, 0.22]) frame();
    color("white") matrix();
    if (acrylic) color([0.1, 0.02, 0.02, 0.6]) acrylic_strip();
    color("seagreen") { display_pcb(); board_pcb(); }
    color("dimgray") { board_parts(); speaker(); dc_jack(); }
    color("ivory") plugs();
    color("deepskyblue") dht11();
    color("red") push_switch();
}

// ---------- output ----------
// printable parts, lying the way they are printed
if (part == "face")               rotate([90, 0, 0]) face();                                   // front on the bed
else if (part == "back")          rotate([-90, 0, 0]) translate([0, -(depth + back_t), 0]) back();         // outside on the bed
else if (part == "bracket")       rotate([-90, 0, 0]) translate([0, -(plank_w - face_t), 0]) bracket();  // legs on the bed
else if (part == "spk_lid")       rotate([-90, 0, 0]) translate([0, -(chamber_y - 1.8), 0]) spk_lid();
else if (part == "switch_holder") rotate([180, 0, 0]) translate([0, 0, -(z_in + in_h)]) switch_holder();
else if (part == "frame")         rotate([-90, 0, 0]) translate([0, -depth, 0]) frame();       // back edge on the bed
else if (part == "pod")           rotate([180, 0, 0]) translate([-spk_x, -spk_y, -(z_in + bay - 0.5)]) pod();   // closed end on the bed
else if (part == "foot")          foot();
else if (part == "asm_pod")       pod();
else if (part == "asm_feet")      feet();
else if (part == "gauge")         rotate([90, 0, 0]) gauge();
else if (part == "shims")         shims();
// the same things where they sit in the case, for pictures and checks
else if (part == "asm_face")      face();
else if (part == "asm_back")      back();
else if (part == "asm_lid")       spk_lid();
else if (part == "asm_holder")    switch_holder();
else if (part == "asm_brackets")  brackets();
else if (part == "asm_frame")     frame();
else if (part == "asm_bottom" || part == "asm_top" || part == "asm_left" || part == "asm_right")
    plank(part == "asm_bottom" ? "bottom" : part == "asm_top" ? "top" : part == "asm_left" ? "left" : "right");
else if (part == "asm_matrix")    matrix();
else if (part == "asm_acrylic")   acrylic_strip();
else if (part == "asm_pcbs")      { display_pcb(); board_pcb(); }
else if (part == "asm_parts")     board_parts();
else if (part == "asm_plugs")     plugs();
else if (part == "asm_speaker")   speaker();
else if (part == "asm_jack")      dc_jack();
else if (part == "asm_dht")       dht11();
else if (part == "asm_swbase")    switch_base();
else if (part == "asm_swtop")     switch_top();
else if (part == "asm_ldr")       ldr();
else if (part == "assembly")      assembly();
