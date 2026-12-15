// DotGlow big display case: 32x8 green MAX7219-1588 module on top, the DotGlow V1 board and a flat speaker below,
// acrylic front over the display, screwed back cover with a DC jack, two built-in feet, 9.5 degree lean.
// part = "body" | "cover" | "acrylic" | "fit" | "view"
part = "view";

/* [MEASURE these first] */
MOD_L = 152; MOD_H = 38.5; MOD_T = 15;      // 1588 four-in-one module (without pins)
SPK_D = 45; SPK_T = 10;                     // round speaker
BRD_L = 128; BRD_H = 31.1;                  // DotGlow V1 board (component side faces the back, rotated 180 degrees)

/* [case] */
CLR = 0.4; WALL = 2.4; R = 7; TILT = 9.5; DEPTH = 54;
W = 198;
BAY = 34.5; DIV = 3; ACR_T = 2; LIP = 1.2; COVER_T = 2;
Z0 = WALL; Z1 = Z0 + BAY; Z2 = Z1 + DIV; Z3 = Z2 + MOD_H + 2 * CLR;    // lower bay, divider, display bay
H = Z3 + WALL;
FRONT = ACR_T + LIP;
FOOT = 16; FOOT_W = 14.6; FILLET = 5;
PILOT = 1.7; CLEAR = 2.4; SCREW_IN = 3.8; $fn = 60;

c = cos(TILT); s = sin(TILT);
BX0 = -W / 2 + WALL + 3;                    // board left edge (case x, seen from the front)
BX1 = BX0 + BRD_L; BZT = Z0 + 1.5 + BRD_H;  // board right edge, top edge (the socket edge)
SPX = BX1 + 4 + SPK_D / 2 + 0.8; SPY = FRONT + SPK_D / 2 + 1.5;   // speaker centre
function bx(xc) = BX1 - xc;                  // component view x (mm from the display-header end) -> case x
function bz(yc) = BZT - yc;                  // component view y (from the USB edge) -> case z
BOARD_Y = 7;                                 // front face of the board (on four little blocks)
SW_X = 60; SW_Y = 24;

module rrect(w, h, r) { offset(r = r) square([w - 2 * r, h - 2 * r], center = true); }
module plate(w, h, r, y0, y1) { translate([0, y1, H / 2]) rotate([90, 0, 0]) linear_extrude(y1 - y0) rrect(w, h, r); }
module box(x0, x1, y0, y1, z0, z1) translate([x0, y0, z0]) cube([x1 - x0, y1 - y0, z1 - z0]);
module along_y(x, z, d, y0, y1) translate([x, y0, z]) rotate([-90, 0, 0]) cylinder(d = d, h = y1 - y0);
module tilted() { rotate([-TILT, 0, 0]) children(); }
BOSS = [for (x = [-1, 1], z = [Z2 + 2, Z3 - 1]) [x * (W / 2 - SCREW_IN), z]];   // acrylic and back-cover screws share them
module bosses() for (b = BOSS) along_y(b[0], b[1], 5.6, FRONT - 0.5, DEPTH - COVER_T);

module feet() {
    back = FOOT - DEPTH * s / c;
    for (m = [0, 1]) mirror([m, 0, 0]) {
        translate([W / 2 - FOOT_W, 0, 0]) rotate([90, 0, 90]) linear_extrude(FOOT_W) polygon([[0, -FOOT], [DEPTH, -back], [DEPTH, R], [0, R]]);
        difference() {
            translate([W / 2 - FOOT_W - FILLET, 0, -min(FILLET, back)]) cube([FILLET + 0.1, DEPTH, min(FILLET, back) + 0.1]);
            translate([W / 2 - FOOT_W - FILLET, -1, -min(FILLET, back)]) rotate([-90, 0, 0]) cylinder(r = min(FILLET, back), h = DEPTH + 2);
        }
    }
}

module cavity() {
    plate(W - 2 * WALL, H - 2 * WALL, R - WALL, FRONT, DEPTH - COVER_T);
    plate(W - 2 * WALL + 0.3, H - 2 * WALL + 0.3, R - WALL, DEPTH - COVER_T, DEPTH + 30);   // cover seat
}
module solids() {            // added back inside the shell
    bosses();
    difference() {           // divider between display bay and board bay
        box(-W / 2 + WALL - 0.1, W / 2 - WALL + 0.1, FRONT - 0.1, DEPTH - COVER_T, Z1, Z2);
        box(bx(0) - 22, bx(0) + 2, FRONT + 4, FRONT + 32, Z1 - 1, Z2 + 1);       // slot for the five display wires
    }
    difference() {           // speaker ring (glue the speaker inside it)
        translate([SPX, SPY, Z0 - 0.1]) cylinder(d = SPK_D + 5, h = 5);
        translate([SPX, SPY, Z0 - 1]) cylinder(d = SPK_D + 0.8, h = 8);
    }
    for (x = [BX0 + 4, BX1 - 4], z = [Z0 + 1.5 + 4, BZT - 4])      // four blocks the board rests on
        box(x - 2.5, x + 2.5, FRONT - 0.1, BOARD_Y, z - 2.5, z + 2.5);
}
module cuts() {
    translate([0, ACR_T + 0.01, 0]) rotate([90, 0, 0]) translate([0, 0, 0]) linear_extrude(ACR_T + 1) translate([0, (Z2 - 2 + H - 3) / 2 - 0]) rrect(W - 6, H - 3 - (Z2 - 2), R - 3);   // acrylic recess
    box(-MOD_L / 2 + 0.5, MOD_L / 2 - 0.5, -1, FRONT + 0.1, (Z2 + Z3) / 2 - (MOD_H - 1) / 2, (Z2 + Z3) / 2 + (MOD_H - 1) / 2);   // display window
    for (b = BOSS) { along_y(b[0], b[1], PILOT, -1, 11); along_y(b[0], b[1], PILOT, DEPTH - COVER_T - 10, DEPTH + 1); }
    // speaker grille in the bottom wall, sound leaves between the feet
    for (r = [0, 6, 12, 17], n = [1, 6, 12, 16], i = [0 : 15]) if (n > 1 && ((r == 6 && n == 6) || (r == 12 && n == 12) || (r == 17 && n == 16)) && i < n)
        translate([SPX + r * cos(i * 360 / n), SPY + r * sin(i * 360 / n), -1]) cylinder(d = 3.2, h = WALL + 2);
    translate([SPX, SPY, -1]) cylinder(d = 3.2, h = WALL + 2);
    box(bx(78), bx(40), BOARD_Y - 2, BOARD_Y + 18, -1, Z0 + 1);                // USB-C and reset / boot, from below
    translate([SW_X, SW_Y, H - WALL - 1]) cylinder(d = 13, h = WALL + 2);      // push switch on the top
}
module body() {
    difference() {
        union() {
            difference() { tilted() plate(W, H, R, 0, DEPTH); tilted() cavity(); }
            tilted() solids();
            tilted() feet();
        }
        tilted() cuts();
    }
}

module cover() {
    jx = -W / 2 + WALL + 12; jz = Z0 + 18;     // DC-005 jack: body 9 x 11 x 14.2, plug axis 6.5 above the pin side
    difference() {
        union() {
            plate(W - 2 * WALL, H - 2 * WALL, R - WALL, DEPTH - COVER_T, DEPTH);
            // pads that press the display module against its front lip
            for (x = [-1, -0.33, 0.33, 1], z = [-1, 1]) box(x * (MOD_L / 2 - 12) - 4, x * (MOD_L / 2 - 12) + 4, FRONT + MOD_T, DEPTH - COVER_T + 0.1, (Z2 + Z3) / 2 + z * (MOD_H / 2 - 2.5) - 1.5, (Z2 + Z3) / 2 + z * (MOD_H / 2 - 2.5) + 1.5);
            // posts that press the board onto its blocks (tips on the three spots with no parts)
            for (p = [[28, 10, 0], [41, 16, 0], [102, 20, 3.1]]) {
                along_y(bx(p[0]), bz(p[1]), 7, BOARD_Y + 1.6 + 1 + p[2], DEPTH - COVER_T + 0.1);
            }
            // DC jack cradle
            difference() {
                box(jx - 5.9, jx + 5.9, DEPTH - 14.2 + 5, DEPTH - COVER_T + 0.1, jz - 7.9, jz + 1);
                box(jx - 4.7, jx + 4.7, DEPTH - 15.2, DEPTH - COVER_T, jz - 6.7, jz + 8);
            }
        }
        for (b = BOSS) { along_y(b[0], b[1], CLEAR, DEPTH - COVER_T - 1, DEPTH + 1); along_y(b[0], b[1], 4.2, DEPTH - 1.2, DEPTH + 1); }
        along_y(jx, jz, 6.6, DEPTH - COVER_T - 3, DEPTH + 1); along_y(jx, jz, 11.5, DEPTH - 1.2, DEPTH + 1);   // plug, counterbore
        for (i = [-7 : 7]) box(i * 8 - 1.2, i * 8 + 1.2, DEPTH - COVER_T - 1, DEPTH + 1, Z2 + 8, Z2 + 26);     // vents behind the display
    }
}
module acrylic2d() {
    zc = (Z2 - 2 + H - 3) / 2; hh = H - 3 - (Z2 - 2);
    difference() {
        translate([0, zc]) rrect(W - 6, hh, R - 3);
        for (b = BOSS) translate([b[0], b[1]]) circle(d = CLEAR);
    }
}
module tb() rotate([TILT, 0, 0]) children();
if (part == "body") rotate([90, 0, 0]) tb() body();
if (part == "cover") translate([0, 0, DEPTH]) rotate([-90, 0, 0]) cover();
if (part == "fit") rotate([90, 0, 0]) intersection() { tb() body(); translate([-W, -1, -H]) cube([2 * W, 9, 3 * H]); }
if (part == "acrylic") acrylic2d();
module assembly() {
    color("#1f8fa6") body();
    tilted() {
        color("#27a3bb") cover();
        color("#14170f") translate([-MOD_L / 2, FRONT, (Z2 + Z3) / 2 - MOD_H / 2]) cube([MOD_L, MOD_T, MOD_H]);
        for (i = [0 : 31], j = [0 : 7]) color((i % 8 == 1 || i % 8 == 6 || j == 0 || j == 7) && i % 8 > 0 && i % 8 < 7 ? "#b6ff3d" : "#3a4a22")
            translate([-MOD_L / 2 + (i + 0.5) * MOD_L / 32, FRONT - 0.3, (Z2 + Z3) / 2 - MOD_H / 2 + (j + 0.5) * MOD_H / 8]) rotate([90, 0, 0]) cylinder(d = 3.4, h = 0.4, $fn = 20);
        color("#1b2f6b") box(BX0, BX1, BOARD_Y, BOARD_Y + 1.6, Z0 + 1.5, BZT);                  // the DotGlow board
        color("#222") translate([SPX, SPY, Z0 + 0.5]) cylinder(d = SPK_D, h = SPK_T);           // the speaker
        color("#cfeef5", 0.18) translate([0, ACR_T, (Z2 - 2 + H - 3) / 2]) rotate([90, 0, 0]) linear_extrude(ACR_T) acrylic2d_view();
    }
}
if (part == "view") assembly();
if (part == "section_x") difference() { assembly(); translate([SPX, -300, -300]) cube([600, 600, 900]); }
if (part == "section_z") difference() { assembly(); translate([-400, -300, Z0 + 12]) cube([800, 600, 300]); }
module acrylic2d_view() translate([0, -((Z2 - 2 + H - 3) / 2)]) acrylic2d();
