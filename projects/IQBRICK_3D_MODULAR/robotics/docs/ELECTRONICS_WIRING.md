# IQBRICK ARM — ELECTRICAL, ELECTRONICS, CABLES & CONNECTORS v0.2
**Scope:** component selection options and integration contracts. **NO electrical installation authorization.** Schematics, PCB, fuse coordination, EMC, BMS, safety validation, current limits and harness drawings require design release. Quantities in [candidate BOM](../bom/arm_candidates.csv) are **per 1 robot** unless otherwise noted.

## 1. Functional topology
\`\`\`text
        SUPPLY AC / 24VDC or 48VDC isolated PSU  [CERTIFIED]
             |
  branch disconnect / protective earth / EMI / fuses / DC bus monitoring
             |               independent Safety Controller
  +- isolated 24V logic --> (E-stop x2, door switches, enabling, STO)
  +- dc bus PDU (segmented fused branches) ----> six servo drives/actuators
                  |   |  |  |  |  |
                  J1 J2 J3 J4 J5 J6  <---- local motor & output encoder feedback
                      |
     24V tool power (current limited, interlocked at TC)
     controlled air/vacuum (pressure switches + safe disposal)
                      |
      edge IPC ROS2 (non safety)  <--> CAN FD / EtherCAT control gateway
                      |
       PLC/control/sensors + HMI + IT/OT segmented network
\`\`\`
Safety stop category and retention must follow hazard analysis. **STO prevents torque generation but does not guarantee that the arm stays suspended.** Brakes/mechanical counterbalance and retained loads require a distinct safety analysis and safe holding solution. Faults in a 48V power stage may have lethal or high-energy consequences even when bus nominal voltage is below commonly cited touch-voltage thresholds.

## 2. Candidate controller architecture
### Option A — fastest engineering path (preferred first)
- Certified/traceable motion hardware from an established motion vendor, with documented drive specifications; candidate **ODrive S1** for single-axis BLDC drives, supply typically 12–48 Vdc, within datasheet voltage ceiling, CAN-FD availability by firmware, encoder interfaces. Confirm actual model, brake resistor/regeneration scheme, current rating, firmware version, control mode and available diagnostics before buying.
- 6 drive channels **not automatically 6 independent S1 boards in final product**: can be multi-axis industrial drive or integrated actuator where qualified.
- Edge compute: x86 small industrial PC for Linux/ROS 2 and vision. Low-level motor loops remain in drive controllers; OS/process scheduler is not a safety layer.
- Dedicated safety PLC/relay with dual-channel E-stops, cell door switches, reset logic and motor drives with suitable documented safety inputs/architecture. **Do not treat CAN messages, Linux GPIO or generic ODrive fault flag as certified STO.** Select safe-rated drive or add independent mechanical/energy isolation with expert validation.

### Option B — custom joint controller (only after bench success)
- **STM32G474RE** (ST): 170 MHz M4 MCU, motor-control timers, 3 FDCAN controllers; runs deterministic non-safety commutation control. Candidate MCU, not a safety PLC.
- **TI DRV8353R/DRV8353RS** smart three-phase gate driver with current-shunt amps and SPI; **this is a MOSFET driver, not a ready-to-use motor controller**. Must design power MOSFETs, shunts, protections, thermals, gate and DC bus, PCB layout and EMI for the motor current.
- Other boards: isolated CAN-FD transceiver (example TI ISO1042 family to confirm variant), 24→5V isolated/nonisolated converter as appropriate, 5→3.3V regulator, power isolation, ESD and surge, watchdog and precision ADC front-end.
- Encoders: output joint absolute multi-turn (where power-loss pose needed) + motor-side high-resolution encoder/Hall; confirm SSI/BiSS-C/ABI interfaces supported by drive/controller, DC UPS/back-up where required. No reliance on incremental encoder alone for power-up joint absolute state.
- Input/output: distributed isolated 24V industrial digital I/O, separate safety I/O, extra ADC for load cells or F/T transducer after signal conditioning, limit switches/end stops and motor temperature.

**Target frequencies for consideration, NOT validated control design:** servo current loop on drive at 10–30 kHz; servo velocity loop 0.5–2 kHz; position/joint coordinated trajectory 100–500 Hz. Determinism, load and network latency must be measured with the selected vendor controller. ROS 2 is for supervisory trajectory and integration, not replacement for inner-loop current regulation.

### Option C — industrial servo stack for production
Servo motors with integrated absolute encoders and documented brake options, industrial servo drives supporting verified safety functions, industrial Ethernet EtherCAT for motion, 24V I/O, industrial IPC, safety PLC, and vendor-certified toolchanger. Stronger up-front cost, generally shorter path to production reliability; run RFQ across multiple vendors.

**Bus decision gate:** select ONE primary motion bus per product variant. CAN FD with documented heartbeat/watchdog and termination for pilot; EtherCAT + CoE for industrial multi-axis if measured requirements justify it. Do not claim CANSimple is a certified safety protocol or that an arbitrary CAN network is deterministic for all configurations.

## 3. Functional PCB block (candidate, not schematic)
| PCB/component | Candidate or class | Qty concept | Required verification |
|---|---|---:|---|
| Joint MCU | ST STM32G474RE, or integrated in vendor drive | up to 6 | PCB power, timers, ADC, FDCAN, firmware |
| Power gate driver | TI DRV8353R series | up to 6 in custom design | MOSFET compatibility, sensing and EMC |
| BLDC 3-phase MOSFET stage | vendor-rated current/voltage hardware | 6 channels | thermal, surge, reverse polarity, current protection |
| Absolute output encoder | SSI/BiSS-C/compatible; vendor choice TBD | 6 | reference, CPR, ingress and supply |
| Motor encoder / Hall | motor package | 6 | coupling, speed, phase synchronization |
| Encoder reference/calibration | hard-stop/home measurement | 6 | redundancy if needed by risk assessment |
| 24V digital I/O | industrial remote I/O | 1–3 islands | short-circuit, input levels, failsafe |
| Tool ID | I2C EEPROM/1-wire industrial ID transponder | tool-specific | electrical interface, traceability, tool whitelist |
| Optional F/T | 6-axis force/torque sensor | 1 | calibration, protection, bandwidth |
| Optional vision | industrial camera + lens + light | 1–2 | shutter, mounting, calibration and IP |
| Safety | safety PLC/relay and qualified safety devices | 1 | SISTEMA PLr/SIL assessment and validation |
| Controller | industrial x86 IPC for ROS2 | 1 | RAM, fanless IP/EMC, latency, support |
| Power | isolated AC/DC, 24 V and/or 48 V | 1 system | fault current, inrush, regen and cable drop |
| Protection | e-fuses, contactors, surge + earth bonding | per branch | selectivity and fault clearing |
| Brakes | appropriate brake on gravity-loaded joints | as required | loss of supply, test and torque holding |

**Example verified product-class references:**
- ST STM32G474RE: https://www.st.com/en/microcontrollers-microprocessors/stm32g474re.html
- TI DRV8353R: https://www.ti.com/product/DRV8353R
- ODrive S1 datasheet: https://docs.odriverobotics.com/v/latest/hardware/s1-datasheet.html
- ODrive CAN documentation: https://docs.odriverobotics.com/v/latest/manual/can-protocol.html
Datasheets must be controlled by exact revision at purchase. Listing vendor part numbers is not design verification.

## 4. Electrical wiring architecture
Use independent bundles and paths:
1. **PWR-48 / PWR-24 MOTOR**: branch-fused DC bus to drives, color, separation, insulation rating, protection against abrasion and heat. Do not run supply loop directly through toolchanger without tool power isolation.
2. **MOTOR-3PH**: U/V/W leads shielded as required by vendor, selected for RMS current, PWM harmonics, cable length, ambient, movement and EMI; shield termination according to drive manual.
3. **ENCODER/IO**: differential shielded twisted-pair for encoders/RS-485/BiSS/SSI, separate from motor power and DC switching noise.
4. **CAN-FD**: impedance-controlled twisted differential pair, only terminated at physical bus ends (nominal 120 Ω per end for appropriate network), twisted and shielded per EMC design, physically short stubs, reference and galvanic isolation where needed.
5. **SAFETY**: independently routed dual-channel wiring, approved connectors, cable fault diagnostics, separate from generic telemetry; system safety validation for e-stop/guard lock and dual-channel behavior.
6. **TOOL-24V**: detachable keyed M8/M12 multi-pin industrial connectors or high-cycle industrial toolchanger contacts, fuse/current limit per tool with latch and safe-voltage tests; pressure air/vacuum via industrial quick fittings rated per application.
7. **ETH**: industrial EtherCAT/Ethernet cable only if adopted, shield drain/grounding and separation suitable to motion chain.
8. **CHASSIS/PE**: protective earth bonding across metallic frames and exposed conductive surfaces; continuity verification, corrosion and moving joints.

### Preliminary cables (NOT purchase specification)
| Segment | Example conductor class for discussion | Other constraints |
|---|---|---|
| 48V high-current bus | 2.5–4 mm² flexible copper, 2 conductors plus appropriately designed PE | cable sizing requires rated current, duty, route, derating, length, installation standard |
| 24V small tool power | 0.5–1.0 mm² flexible copper | max 2 A nominal example, branch fault protection |
| motor phase U/V/W | 0.75–2.5 mm² flexible shielded | matched actual phase current, continuous flex, shielding |
| encoder | 2–4 twisted pairs 0.14–0.25 mm² | differential signal, bend radius, EMI |
| CAN FD | 1 shielded twisted pair appropriate characteristic impedance | end termination, proper common mode and isolation |
| safety | dual-channel rated flexible cable + separate PE as required | PLr design, diagnostic coverage, segregation |
| pneumatics | OD 4/6 mm candidate polyurethane tubing | pressure, bend, oil/food use, leak and break |
| suction | vacuum rated hose | collapse, static, bacterial contamination where relevant |

**Numbers above are candidates only**: do not order without calculating max short-circuit, ampacity, copper temperature, voltage drop, cable chain bending cycles, egress, radius and fault clearing. DC bus should include regeneration energy handling and controlled discharge after stop. Verify total bus current with worst-case simultaneous joint acceleration rather than adding nameplate powers blindly.

## 5. Standard pinout — conceptual tool edge, NOT connector termination drawing
Propose one **24V low-voltage tool connector** with keyed contact assembly, no exposed live pins when docked/undocked:
| Logical net | Purpose | Engineering condition |
|---|---|---|
| TOOL_PWR+24 | controlled switched 24V to tool | fused, bounded tool current, interlock and power-off before mating |
| TOOL_0V | tool power reference | ground architecture checked with isolation |
| TOOL_CAN_H / CAN_L | differential non safety tool telemetry | bus topology and termination validated |
| TOOL_ID/DATA | EEPROM/ID channel or dedicated tool bus | tool not assumed safe due to digital ID alone |
| TOOL_PRESENT_A/B | independent indication of retention | functional feedback; safety rating only if certified |
| TOOL_IO_1 / _2 | tool status/contact | debounce/industrial input protection |
| CHASSIS/SHIELD | EMC and protective reference | grounding plan controls |

The table **does not imply these signals share a single physical 8-pin connector**. PE, shield and latch channels may require multiple contact groups; connector ratings, spacing, IP and safety architecture determine actual wiring.

## 6. Reliability, security, commissioning
- Per-axis thermal probes, current limit, over/undervoltage, following error, encoder plausibility and watchdog; data logging synchronized to timestamps.
- No wireless motion control as safety measure. Loss communication leads to pre-defined safety response with safe state and gravity management.
- OT cybersecurity: network segmentation, signed firmware, restricted maintenance role, configuration hashes, inventory, recovery image.
- Control cabinet: cooling, EMC, separation mains/DC, cable glands, DIN rails, labels, short-circuit protection.
- Functional acceptance: earth continuity, insulation test appropriate to equipment, ground faults, E-stop, door interlocks, bus watchdog, loss encoder, overcurrent, temperature, brake loss/power loss, UPS discharge, tool retention, overtravel, protective stops and recovery logs.
- Never put protection functions solely inside Python, ROS2, generic Linux or microcontroller firmware.

## 7. Open decisions
Before engineering release: actual load/cycle/time, motor peak+continuous torque speed curves, reduction efficiency/backlash/life, mechanism friction, robot joint CAD, regenerator braking, power duty, actual connector catalog, wiring harness 3D routing, machinery risk PLr/SIL, environmental ingress/temp. No BOM line is marked 'APPROVED'.
