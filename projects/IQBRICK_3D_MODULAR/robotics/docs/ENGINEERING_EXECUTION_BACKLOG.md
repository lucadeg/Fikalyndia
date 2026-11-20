# IQBRICK ARM — Work packages to full validated industrial prototype
Status per 10 ottobre 2026. Scope: robotics under IQBRICK within Fikalyndia.

| WP | Work package | Delivered now | Remaining proof to close | Severity |
|---|---|---|---|---|
| WP00 | Application URS Fikalyndia | 10 use-case hypotheses and two product variants | physical process cycle, operator access, business demand | P0 OPEN |
| WP01 | Mathematical 3D kinematics | initial geometry, scene frames and URDF | CAD coordinate frames and measured tool TCP | P0 OPEN |
| WP02 | Approximate inverse dynamics | M(q), gravity and Coriolis finite-difference implementation, regression tests | complete joint masses/rotor inertia, FEA correlations, bench torque measurements | P0 OPEN |
| WP03 | Motor and gearbox vendor comparison | exact source-linked drive/microcontroller reference, reduced G2/G3 preview | actual six axis motor-reducer part numbers, curves, product certificates and quotes | P0 OPEN |
| WP04 | Drive power and DC bus safety | headroom and illustrative bus capacitance regeneration screen | final power supply design, energy dump sizing, measured overshoot, power failure behavior | P0 OPEN |
| WP05 | Toolchanger standard | concept tool list, alignment CAD/STL coupon, offline prerequisite checks | positive load latch, retention tests, connector layout and certified integration | P0 OPEN |
| WP06 | CAD and structural drawing | OpenSCAD visual source, two URDF and STL fit coupon | STEP/2D/CNC drawings from exact vendor components, alloy/fastener and production drawing signoff | P0 OPEN |
| WP07 | Electrical/electronics | BOM 62 items, 20 harness groups, chip candidates and diagrams | schematic/PCB, actual connector pinout, cable lengths/flex/EMC, circuit test | P0 OPEN |
| WP08 | Machine safety | hazard and safety-functional architecture requirements documented | risk-specific PLr/SIL, independent safety device selection and physical validation | P0 OPEN |
| WP09 | Quality/prototyping | catalog 56 SKUs, traceable state, STL geometry tests | calibrate 3D printers, prototypes, material tests and QA controls | P0 OPEN |
| WP10 | ROS2 integration | software subsystem boundaries, URDF and offline models | real ROS2 drivers, MoveIt planning scene, deterministic comms and hardware integration | P1 OPEN |
| WP11 | FAT/SAT program | 25 planned procedures, competence roles and evidence requirements | every physical test performed, results measured and signed | P0 OPEN |
| WP12 | Site Opuntia/underground | application roadmap tied to master Fikalyndia | geotechnics, food hygiene, fire/egress and commercial readiness | P0 OPEN |
| WP13 | Financial ROI/vendor quotations | RFQ comparison spec and unit-cost models | vendor prices and verified throughput + ROI under downside | P1 OPEN |
| WP14 | CI quality gates | versioned GitHub Actions template, scoped tests and blocked-release validation | install to .github/workflows only with workflow-scope permission, then confirm runner executes successfully | P1 OPEN |

**Execution order:** WP00 → WP01/02/03 → WP04/05/06/07 → WP08/09 → WP10 → WP11 → WP12/13; no parallel release from one discipline while critical dependencies are unvalidated. Scope for first physical pilot: one axis and tool coupling non-dangerous, not six-axis live motion.

The qualification register is config/qualification_register.json. The audit refuses to approve motion even if document fields are manually edited. Actual equipment acceptance remains an offline, independent competent-person decision, not a GitHub or AI button.
