/*
 IQBRICK TC-01 Demonstration of alignment key and protective interface cover
 VERSION 0.2 — NON LOAD-BEARING, NON OPERATIVE TOOLCHANGER.
 This is a prototype coupon for checking geometry/printing clearance.
 NOT a valid ISO 9409-1 flange drawing, do not fasten a tool to a robot with it.
*/
part = "display"; // display, cover, locator, dock
pitch=25;
cover_diameter=68;
cover_thickness=6;
locator_diameter=8;
locator_height=3;
clearance=0.3;
$fn=80;
assert(clearance>0 && clearance<1,"Fit clearance must be tested");
assert(cover_diameter>4*pitch/2,"Positive cover size");
module cover(){
  difference(){
    cylinder(d=cover_diameter,h=cover_thickness,center=true);
    cylinder(d=locator_diameter+2*clearance,h=cover_thickness+0.2,center=true);
    // visual asymmetric locating slot for wrong-orientation prevention
    translate([cover_diameter*0.30,0,0])
      cube([pitch*0.6,pitch*0.20,cover_thickness+0.4],center=true);
  }
}
module locator(){
  // visual stub for bench coupon. Not a safety latch.
  union(){
    cylinder(d=locator_diameter,h=locator_height);
    translate([0,0,locator_height])
      cylinder(d=locator_diameter*1.2,h=1);
  }
}
module dock_coupon(){
  difference(){
    cube([2*pitch,2*pitch,cover_thickness],center=true);
    cylinder(d=locator_diameter+2*clearance,h=cover_thickness+0.5,center=true);
  }
}
if(part=="cover") cover();
else if(part=="locator") locator();
else if(part=="dock") dock_coupon();
else if(part=="display") {
  color([0.50,0.55,0.61]) cover();
  color([0.9,0.7,0.2]) translate([0,0,14]) locator();
  color([0.25,0.5,0.7]) translate([95,0,0]) dock_coupon();
} else assert(false,"Unknown demo part");
