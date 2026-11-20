# IQBRICK ARM — Factory & Site Acceptance protocol v0.3

## Explicit status and use limits
No electrical cabinet, axis, physical toolchanger, emergency-stop subsystem or robot has been built or commissioned. **All 25 physical acceptance activities are NOT_RUN**, as recorded in bom/fat_sat_test_matrix.csv. This is a test plan, not a successful FAT or SAT certificate.

## Mandatory hold points
HP-0: task/application URS, known payload/tool geometry and load case, actual use environment, IEC/ISO safety needs and project funding. No hardware ordered under merely hypothetical loads.
HP-1: approved engineering package (geometric CAD, signed dynamic and strength analysis, selected servo curves and brake mechanism, electrical diagram, cable schedule, selected vendors with certificates and supporting quotes).
HP-2: fabrication/assembly inspection. Every load-bearing piece approved; supplier certificates, measurement reports, serials and configuration freeze.
HP-3: electrically safe one-axis test by qualified engineer, independently protected bench. No suspended loads. Motor phase/encoder polarity/drive operation and thermal tests.
HP-4: six-axis guarded test cell with independent safety/hold hardware; no operator access to running arm until integrated safety verification.
HP-5: FAT with all applicable tests signed, faults and unsatisfied conditions documented; tools may be restricted by recipe.
HP-6: SAT in actual Fikalyndia site with approved safety cell and relevant task; separate food/underground requirements when applicable.

## Acceptance logic
For a test to be PASS: documented scope and revision, method/instrument, actual raw measurements, quantitative limits derived from approved requirement, calibrated instrumentation ID, operator, witness and independent approval when needed. For electrical/safety items, signed competent specialist report required. An empty evidence cell or a theoretical simulation **never passes** a physical test.

Test states: NOT_RUN → SETUP_REVIEW → MEASURED → REVIEWED_PASS / REVIEWED_FAIL / BLOCKED. A design README or GitHub action cannot assign physical PASS automatically.

## Test phases
Phase A (design assurance): bill of materials with selected part numbers, datasheet revisions, compliance, load cases, joint mechanical fits and harness drawings. Track every part revision.
Phase B (bench): mechanical cartridge torque, loss-of-power holding mechanism if present, encoders, low-current drive motor torque/speed, regeneration, thermal, EMC pre-check. No uncontrolled motion and no payload suspended before brake evidence.
Phase C (integrated cell): stop categories, E-stop, guards, tool positive retention, wrong tool ID, encoder dropout and loss communication, axes collision limits, measured stop time and position repeatability.
Phase D (site): mounting/grounding, operator access, power system, emergency procedure, payload handling, lot/quality tracking. Food or underground tests only when those applications are authorized.

## Required evidence folder schema (future)
FAT-{id}_{date}_{robot-serial}_{revision}.json/md plus raw logs and signed PDF and SHA-256 manifest; file storage must remain in permitted .hermes workspace during development, backup and permissions per quality plan. Names are guidance only; **no evidence files are created or assumed present**.
Format for each record:
- robot serial and firmware/CAD/controller revision hashes;
- test ID and owner/witness;
- expected vs measured values and uncertainty;
- instrument serial and calibration expiry;
- photos/waveforms and raw measurement files;
- non-conformities, rework, root cause and retest;
- final approval signers and site restrictions.

## Safety strategy
The device shall have a defined risk-specific safety function architecture, independent of ROS2. Never attempt to test unintended mechanical release while personnel are exposed to a load. Use safe fixtures and appropriate independent retention during fault injection. STO itself is not a holding function; ensure gravity axes cannot fall in fault states. Only a competent functional-safety engineer may validate PLr and related calculations for the final assembly.

## Unit economics test
Measure actual throughput accepted units/hour, damage/contamination fraction, task uptime, number of changeovers, MTTR, electricity use and labor hours. Compare to human-assisted processing and standard industrial robotic alternatives. A six-axis machine is not assumed more economical for the first 1ha of Opuntia than a ready-made small robot or contract manufacturing.

## Closing criteria
Machine-ready only after physical FAT and SAT, risk/functional safety dossier, machine/drive certifications as applicable, signed installation, cleaning/hygiene approvals for food, site approvals for underground, operating instructions, maintenance and spare parts, vendor support and measured ROI. Software pipeline may evaluate formatting but **cannot close or bypass** these gates.
