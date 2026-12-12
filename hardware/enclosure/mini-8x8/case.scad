// DotGlow 32x8 green case: MAX7219-1588 four-in-one module (1.5 inch matrices), two built-in feet, 9.5 degree lean.
// part = "body" | "cover" | "acrylic" | "fit" | "view"
part = "view";

/* [MEASURE your module first] */
MOD_L = 152;    // module length (without header pins)
MOD_H = 38.5;   // module height
MOD_T = 15;     // total thickness: matrix + board + parts on the back
D1_L = 34.2; D1_W = 25.6;   // D1 mini

/* [case] */
CLR = 0.4; WALL = 2.4; R = 7; DEPTH = 32; TILT = 9.5;
W = MOD_L + 18; H = 52;          // face size
ACR_T = 2; ACR_IN = 3;           // acrylic thickness and inset from the case edge
LIP = 1.2; COVER_T = 2;
SCREW_IN = 3.8; PILOT = 1.7; CLEAR = 2.4;
FRONT = ACR_T + LIP;
$fn = 60;
FOOT = 11;      // foot height under the front edge (it gets lower towards the back by the lean)
FOOT_W = 14.6; FILLET = 5;

c = cos(TILT); s = sin(TILT);

module rrect(w, h, r) { offset(r = r) square([w - 2 * r, h - 2 * r], center = true); }
// a rounded rectangle in the x-z plane, extruded from y0 to y1
module plate(w, h, r, y0, y1) { translate([0, y1, H / 2]) rotate([90, 0, 0]) linear_extrude(y1 - y0) rrect(w, h, r); }
module corners() { for (x = [-1, 1], z = [-1, 1]) translate([x * (W / 2 - SCREW_IN), 0, H / 2 + z * (H / 2 - SCREW_IN)]) children(); }
module along_y(d, y0, y1) { translate([0, y0, 0]) rotate([-90, 0, 0]) cylinder(d = d, h = y1 - y0); }
module tilted() { rotate([-TILT, 0, 0]) children(); }

// two feet at the ends, as part of the case: flush with the sides, open between them for the cable
module feet() {
    back = FOOT - DEPTH * s / c;
    for (m = [0, 1]) mirror([m, 0, 0]) {
        // wedge under the corner, also filling the rounded bottom corner of the box
        translate([W / 2 - FOOT_W, 0, 0]) rotate([90, 0, 90]) linear_extrude(FOOT_W)
            polygon([[0, -FOOT], [DEPTH, -back], [DEPTH, R], [0, R]]);
        // rounded inside corner
        difference() {
            translate([W / 2 - FOOT_W - FILLET, 0, -min(FILLET, back)]) cube([FILLET + 0.1, DEPTH, min(FILLET, back) + 0.1]);
            translate([W / 2 - FOOT_W - FILLET, -1, -min(FILLET, back)]) rotate([-90, 0, 0]) cylinder(r = min(FILLET, back), h = DEPTH + 2);
        }
    }
}

module cavity() {
    // room behind the front lip, open to the back
    difference() {
        plate(W - 2 * WALL, H - 2 * WALL, R - WALL, FRONT, DEPTH - COVER_T);
        corners() along_y(5.6, 0, DEPTH);                 // screw posts stay
    }
    plate(W - 2 * WALL + 0.3, H - 2 * WALL + 0.3, R - WALL, DEPTH - COVER_T, DEPTH + 30);   // cover seat
    translate([0, FRONT, H / 2]) cube([MOD_L + 2 * CLR, 2 * (MOD_T + 0.5), MOD_H + 2 * CLR], center = true);
}

// the D1 mini sits at the left end with its USB socket through the side wall (slot open to the back)
module usb_slot() { translate([-W / 2 - 1, DEPTH - COVER_T - 8.5, H / 2 - 6.5]) cube([WALL + 3, 40, 13]); }

module body() {
    difference() {
        union() {
            tilted() plate(W, H, R, 0, DEPTH);
            tilted() feet();
        }
        tilted() {
            cavity();
            plate(W - 2 * ACR_IN + 0.3, H - 2 * ACR_IN + 0.3, R - ACR_IN, -1, ACR_T);      // acrylic recess
            plate(MOD_L - 1, MOD_H - 1, 1.5, -1, FRONT + 0.1);                              // display window
            corners() { along_y(PILOT, -1, 11); along_y(PILOT, DEPTH - COVER_T - 10, DEPTH + 1); }
            usb_slot();
        }
    }
}

module cover() {
    difference() {
        union() {
            plate(W - 2 * WALL, H - 2 * WALL, R - WALL, DEPTH - COVER_T, DEPTH);
            // pads that hold the display module against the front lip
            for (x = [-1, -0.33, 0.33, 1]) for (z = [-1, 1])
                translate([x * (MOD_L / 2 - 12), DEPTH - COVER_T, H / 2 + z * (MOD_H / 2 - 2.5)])
                    translate([-4, -(DEPTH - COVER_T - FRONT - MOD_T), -1.5]) cube([8, DEPTH - COVER_T - FRONT - MOD_T, 3]);
            // ledges around the D1 mini (fix it with double-sided foam tape)
            for (z = [-1, 1]) translate([-W / 2 + WALL + 1.2, DEPTH - COVER_T - 3, H / 2 + z * (D1_W / 2 + 0.9) - 0.6]) cube([D1_L, 3, 1.2]);
            translate([-W / 2 + WALL + 1.2 + D1_L + 0.3, DEPTH - COVER_T - 3, H / 2 - 6]) cube([1.2, 3, 12]);
        }
        corners() { along_y(CLEAR, 0, DEPTH + 1); along_y(4.2, DEPTH - 1.2, DEPTH + 1); }
        for (i = [-5 : 5]) translate([i * 7, DEPTH - COVER_T - 1, H / 2 - 11]) cube([2.4, 6, 22]);   // vents
    }
}

module acrylic2d() {
    difference() {
        rrect(W - 2 * ACR_IN, H - 2 * ACR_IN, R - ACR_IN);
        for (x = [-1, 1], z = [-1, 1]) translate([x * (W / 2 - SCREW_IN), z * (H / 2 - SCREW_IN)]) circle(d = CLEAR);
    }
}

if (part == "body") rotate([90, 0, 0]) tilted_back() body();          // printed face down
if (part == "cover") translate([0, 0, DEPTH]) rotate([-90, 0, 0]) cover();   // printed outside down
if (part == "fit") rotate([90, 0, 0]) intersection() { tilted_back() body(); translate([-W, -1, -H]) cube([2 * W, 9, 3 * H]); }
if (part == "acrylic") acrylic2d();
module tilted_back() { rotate([TILT, 0, 0]) children(); }
if (part == "view") {
    color("#1f8fa6") body();
    tilted() {
        color("#27a3bb") cover();
        color("#14170f") translate([-MOD_L / 2, FRONT, H / 2 - MOD_H / 2]) cube([MOD_L, MOD_T, MOD_H]);
        for (i = [0 : 31], j = [0 : 7]) color((i % 8 == 1 || i % 8 == 6 || j == 0 || j == 7) && i % 8 > 0 && i % 8 < 7 ? "#b6ff3d" : "#3a4a22")
            translate([-MOD_L / 2 + (i + 0.5) * MOD_L / 32, FRONT - 0.3, H / 2 - MOD_H / 2 + (j + 0.5) * MOD_H / 8]) rotate([90, 0, 0]) cylinder(d = 3.4, h = 0.4, $fn = 20);
        color("#c9ced6") corners() along_y(4, -0.8, 0.2);
        color("#cfeef5", 0.18) translate([0, ACR_T, H / 2]) rotate([90, 0, 0]) linear_extrude(ACR_T) acrylic2d();
    }
}
