/*
 IQBRICK P25 — parametrical NON-LOAD-BEARING alignment demonstrations.
 Version 0.1.0; prototypes not mechanically qualified or suitable for safety.
 OpenSCAD preview: openscad -o panel_preview.stl -D 'part="panel"' iqbrick_interface.scad
 Requires OpenSCAD locally; STL is a geometric model, not a certified product.
*/
part = "assembly";     // "panel", "joiner", "coupon", "assembly"
P = 25;               // nominal alignment grid in mm
panel_cells = 4;      // 4*25 = 100 mm
panel_thickness = 4.0;
joiner_thickness = 5.0;
hole_diameter = 4.3;  // demo through-hole, NOT specified for bolting a structure
locator_diameter = 5.0;
locator_height = 2.0;
clearance = 0.30;     // provisional print-fit coupon test, NOT verified tolerance
$fn = 48;

assert(P >= 15 && P <= 100, "P grid value out of prototype envelope");
assert(panel_cells >= 2 && panel_cells <= 8, "panel size not suited to this demo");
assert(clearance > 0 && clearance < 1.2, "use fit coupon before any adjustment");

module four_holes(xc, yc, dx, dy, dia, high) {
    for(x=[-1,1], y=[-1,1])
        translate([xc + x*dx, yc + y*dy, -0.1])
            cylinder(d=dia, h=high+0.2);
}

module panel_100() {
    // Decorative panel coupon; rigidly fasten to approved independent frame.
    side = P * panel_cells;
    difference() {
        cube([side, side, panel_thickness], center=true);
        // center=true requires drill height symmetric about the origin
        for(x=[-side/2+P/2,side/2-P/2],
            y=[-side/2+P/2,side/2-P/2])
            translate([x,y,0])
                cylinder(d=hole_diameter,h=panel_thickness+0.4,center=true);
        // print-friendly inset label recess in panel center
        translate([0,0,panel_thickness/2-0.30])
            cube([side/2, P/2, 0.61], center=true);
    }
}

// Locator keys are NOT the primary fastening or restraint.
module joiner_50() {
    length = 2*P;
    width = P;
    difference() {
        union(){
            cube([length,width,joiner_thickness],center=true);
            for(x=[-P/2,P/2])
                translate([x,0,joiner_thickness/2])
                    cylinder(d=locator_diameter, h=locator_height);
        }
        // Demonstrative bolts: independent load path must be qualified for use
        for(x=[-P/2,P/2])
            translate([x,0,0])
                cylinder(d=hole_diameter, h=joiner_thickness+locator_height*2+0.5,center=true);
    }
}

// Single printable gauge to evaluate XY clearance across process/material lots.
module fit_coupon() {
    diameter=locator_diameter+clearance;
    difference(){
        cube([P,2*P,6],center=true);
        translate([0,-P/2,0]) cylinder(d=diameter,h=6.4,center=true);
        translate([0,P/2,0]) cylinder(d=locator_diameter+2*clearance,h=6.4,center=true);
    }
}

if (part == "panel") {
    panel_100();
} else if (part == "joiner") {
    joiner_50();
} else if (part == "coupon") {
    fit_coupon();
} else if (part == "assembly") {
    // Deliberately EXPLODED demo, not a mating geometry or technical assembly.
    color([0.35,0.60,0.76]) panel_100();
    translate([0,0,15]) color([0.78,0.65,0.18]) joiner_50();
    translate([P*3,0,0]) color([0.65,0.75,0.55]) fit_coupon();
} else {
    assert(false,"Valid parts: panel, joiner, coupon, assembly");
}
