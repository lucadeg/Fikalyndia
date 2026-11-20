# IQBRICK ARM — CAD release and drawing requirements v0.3

## Existing deliverables
- cad/iqbrick_arm6_concept.scad: visual schematic six joint cartridges/links, intentionally *not manufacturable*.
- cad/toolchanger_alignment_coupon.scad: print-fit interface geometry only, no safety or bearing capacity.
- examples/arm_lite6_preview.urdf and arm_work6_preview.urdf: valid XML for geometry visualization, 6 revolute + 1 fixed joint, but inertias/masses of illustrative elements are placeholders.
- examples/tool_fit_annular_coupon_unrated.stl: actual ASCII STL annular **unrated dimensional print coupon** (not functional quick-change flange).
- tools/mesh_coupler_coupon.py: reproducible geometry generator, watertight mesh verified by automated edge counts and signed volume. Does not establish material/mechanical qualification.

## Missing manufacturing source
No real purchased motor, reducer, encoder, bearing, brake, toolchanger, power electronics, connector or structural metal component has yet been selected at exact orderable-part level. Therefore STEP assemblies, bolt circles, fit classes, metal tolerances, exact working envelopes, collision and cable route geometry **cannot be finalized truthfully**.

### CAD deliverable map
| Assembly | Drawing package to produce | Data prerequisites |
|---|---|---|
| CAD-01 J1 base | machinable datum A/B/C, anchor bolt plate, section views, PE location | site foundation loads, chosen turntable bearing |
| CAD-02 J2 shoulder | coupling, precision gearbox seat, encoder datum and brake | gearbox STEP + motors, radial moments |
| CAD-03 J3 elbow | casting/profile transition, concentric bore, wiring route | gear bearings, load spectrum |
| CAD-04 J4 roll | shaft bearing/rotation limit, wire twist scheme | selected wrist drive and harness |
| CAD-05 J5 pitch | motor/bracket/wrist link, end stops | actual motors, torque and CAD |
| CAD-06 J6 tool axis | flange, fitted dowels/bolt pattern, hard stop/slip-ring decision | OEM flanges and toolchanger |
| CAD-07 link sets | alloy, geometry, wall thickness, local features, inspections | structural beam and finite element results |
| CAD-08 harness route | segmented cable chain per joint, minimum bend radius, strain relief | actual wire/catalog/connector sizes |
| CAD-09 protective cell | layout, guard rating, operator access, stop distance | risk analysis and integration |
| CAD-10 toolrack | tool docking support and positive capture, service positions | tool mass and CG, latch forces |
| CAD-11 service enclosure | electrical panel, cooling, DIN rails, PE/EMC shield terminations | actual power stage and applicable standards |
| CAD-12 prototype 3D print parts | 3MF/STEP/STL, ID, tolerances, material/process | machine/printer qualification and functional spec |

For each drawing: BOM and revision, part number, material standard, surface treatment, critical-to-quality features, thread/insert callouts, torque source, datum and tolerance scheme, QC method, handling, storage and packaging. Use one native parametric assembly as source; STL is output, not sole model.

## Interface architecture
- Base/end-effector flange: ISO 9409-1-compatible only if actual flange dimension and vendor part match; no fabricated bolt-circle sizes.
- Electrical harness: no guessed pin numbers. Assign industrial keyed connector part and drawing *after* selecting current, voltage, mating cycles, ingress and flex life.
- Tool data: 24V power and digital I/O ID, different from motor bus. Hardware interlocks required for a load-retaining latch.
- SW: URDF joints J1–J6 and tool0 frame; MoveIt2/ros2_control models derived from actual released geometry.
- Qualification: first verify 1 joint + 1 tool coupler on bench before industrializing a full cell.

## Mesh quality limitations
The annular STL is a physically triangulated model, not a ready-to-market component. Software checks verify closed edge topology, winding/volume, dimensions and facet normals. 3D printing it will still require a calibrated printer, material/process and measured print specimens before any functional fit statement is valid.

## No unauthorized assumptions
Any drawing claiming load rating, certified material, bolt torque, IP class, food-contact suitability or a manufactured part number **without supplier/physical evidence is not a release document**. These are the exit criteria, not hidden tasks marked completed.
