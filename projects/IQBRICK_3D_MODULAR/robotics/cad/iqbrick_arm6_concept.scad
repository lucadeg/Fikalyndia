/*
 IQBRICK ARM — CONCEPT GEOMETRY v0.2
 Visualization only: this script does NOT define load-rated joints, manufacture
 drawings, machined interfaces, or safe industrial robot.
 OpenSCAD is required for render/export; not verified installed on mini-pc1.
*/
part="assembly";       // assembly, joint_cartridge, arm_link, tool_face
variant="WORK6";       // WORK6, LITE6
u= variant=="WORK6" ? 300 : 200;
f= variant=="WORK6" ? 250 : 170;
w= variant=="WORK6" ? 100 : 80;
base_d=variant=="WORK6"?155:125;
shoulder_d=variant=="WORK6"?110:85;
elbow_d=variant=="WORK6"?85:70;
wrist_d=variant=="WORK6"?65:50;
$fn=64;

assert(variant=="WORK6" || variant=="LITE6","Unsupported variant");
assert(u+f+w>0,"Positive reach required");

module mock_joint(d,h) {
    // Solid bearing-like placeholder: no real clearance, bearings or actuator
    color([0.24,0.28,0.31]) cylinder(d=d,h=h,center=true);
    color([0.75,0.75,0.77]) cylinder(d=d*0.60,h=h*1.05,center=true);
}
module mock_arm_link(len,diam) {
    // NOT printable as a rated robotic link; only visualization.
    color([0.78,0.83,0.84])
        translate([len/2,0,0]) rotate([0,90,0])
           cylinder(d=diam,h=len-4,center=true);
}
module mock_tool_face(d=60) {
    // Bolt pattern intentionally OMITTED: must be selected from OEM/ISO drawing
    color([0.82,0.62,0.19]) difference(){
       cylinder(d=d,h=8,center=true);
       cylinder(d=d/4,h=8.2,center=true);
    }
}
module mock_robot(){
    // Schematic 6-DOF arm at zero-angle pose, all links in +X.
    color([0.2,0.28,0.33]) cylinder(d=base_d,h=55);
    translate([0,0,76]) mock_joint(base_d*0.8,25); // J1 yaw
    translate([0,0,120]) rotate([90,0,0]) mock_joint(shoulder_d,42); // J2 pitch
    translate([0,0,120]) mock_arm_link(u,50);
    translate([u,0,120]) rotate([90,0,0]) mock_joint(elbow_d,34); // J3 pitch
    translate([u,0,120]) mock_arm_link(f,36);
    translate([u+f,0,120]) rotate([0,90,0]) mock_joint(wrist_d,30); // J4 roll
    translate([u+f,0,120]) mock_arm_link(w/2,27);
    translate([u+f+w/2,0,120]) rotate([90,0,0]) mock_joint(wrist_d*.85,28); // J5 pitch
    translate([u+f+w/2,0,120]) mock_arm_link(w/2,26);
    translate([u+f+w,0,120]) rotate([0,90,0]) mock_joint(wrist_d*.65,24); // J6 roll
    translate([u+f+w+22,0,120]) rotate([0,90,0]) mock_tool_face();
}
if(part=="assembly") mock_robot();
else if(part=="joint_cartridge") mock_joint(shoulder_d,42);
else if(part=="arm_link") mock_arm_link(u,50);
else if(part=="tool_face") mock_tool_face();
else assert(false,"Invalid part");
