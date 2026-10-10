# IQBRICK ARM — Electrical power, drives and vendor decision

## Verified manufacturer facts (not endorsement)
- ODrive S1 manufacturer datasheet: operating bus typically 16–48V, DC voltage minimum 12V and **maximum 50.5V** (specified environment 0–40°C unless noted). This **does not establish certified Safe Torque Off**.
- ST STM32G474RE: Arm Cortex-M4 up to 170 MHz, with advanced PWM and motor-control peripherals. It is a microcontroller, not a ready servo drive, power PCB or safety PLC.
- TI DRV8353R: 9–100V operating triple-half-bridge gate-driver, not an integrated 6-axis servo drive; external MOSFETs, current sensing, protections and PCB needed.
- Kollmorgen AKD2G **specific functional safety option FS1** documents certified STO at SIL 2 / PLd Cat.3 according to manual. This is an example of a vendor qualified function, **not an electrically compatible selection for a nominal 48V robot without datasheet review**.
- maxon explicitly states EPOS4's STO feature is **not certified**. Do not infer an equivalent product's safety status from identical terminology.

Manufacturer references:
1. https://docs.odriverobotics.com/v/latest/hardware/s1-datasheet.html
2. https://www.st.com/en/microcontrollers-microprocessors/stm32g474re.html
3. https://www.ti.com/product/DRV8353R
4. https://webhelp.kollmorgen.com/akd2g/english/Content/AKD2G-S%20Install/e/fsm/fs1/AKD2S_install_21_04_00_STO.htm
5. https://support.maxongroup.com/hc/en-us/articles/4404651258898-What-is-the-meaning-of-STO

## 48V design risk
With an ODrive S1 published maximum of 50.5V, nominal 48V leaves **2.5V before the manufacturer's stated max**. Regeneration from braking, supply regulation error and switching can push above the limit. tools/power_regen_screen.py estimates an extreme simplified case: if all regenerated kinetic energy charges an ideal capacitor, V_new=sqrt(V0²+2E/C). For illustration WORK6 at 1rad/s both J2 and J3 and 2mF ideal capacitance, the tool calculates ~2.045J kinetic energy → ~65.9V. Neither the 2mF nor complete energy return is an actual design measurement. Actual drive and power supply details govern, and gravity/gear rotor inertia can substantially alter energy flow.

**Therefore** DRIVE_S1_48V = DESIGN-BLOCKED pending:
- real 48V supply regulation and upper tolerance;
- verified regen chopper/braking resistor strategy and worst-case voltage under 6-axis decelerations and vertical descent;
- max DC bus/ripple/overshoot transient capture on instrumented prototype;
- full motor current and EMI/thermal derating;
- independently engineered safety functions and gravity holding.

Alternative choices: vendor-certified industrial servo drives and mechanics meeting functional safety and voltage class OR lower-voltage qualified test system; no final decision without vendor RFQ and measurement. **Do not energize a 48V S1 until hardware review closes those risks**.

## Controller options and selection gate
**Architecture V (prototype):** ready servo drive, documented encoder interface, CAN FD/industrial bus, independent E-stop and safe holding, local power supplies, separate safety-rated architecture determined by PLr. Faster development but not an automatic CE route.
**Architecture C (custom):** STM32G474 + DRV8353R + MOSFET/shunts + isolated bus, control software, MOSFET gate and overcurrent/surge/EMC/PCB thermal validation; much more development. Do not assume DRV8353 provides six drives or certified STO.
**Architecture I (industrial):** drive family with suitable voltage, documented safe torque off/monitoring, OEM motion controller + safety PLC, exact safety certificate and installation conditions. It may use AC mains or higher DC voltage; dedicated enclosure/qualified electricians required.

Purchasing decision must compare CAPEX including motors, reducers, encoder, inverter, brake, cables, safety, programming, board qualification and support. See bom/verified_candidate_sources.csv and docs/PROCUREMENT_RFQ_PLAN.md.

## Cable/wiring release
Twenty conceptual bundles in bom/harness_netlist.csv with unknown final lengths. For each build assign actual exact route, conductor size, current per segment, protections, connector pin numbers, shield/earth scheme and bend-life class. A 2.5mm² wire is not acceptable just because a voltage-drop formula reports <2%: current derating, fault withstand, enclosure installation, fusing, EMI and flex life must pass.

## Electrical FAT gates
PWR-01 idle/transient DC bus across supply tolerance;
PWR-02 controlled regen at maximum duty with measured bus voltage and resistor temperature;
PWR-03 loss of supply at worst suspended payload, brake retaining without unintended motion;
PWR-04 short circuit/branch protection and selectivity;
PWR-05 PE bonding and suitable isolation;
PWR-06 EMI verification with encoders and CAN frame loss quantified;
PWR-07 temperature soak and start/cold;
PWR-08 service disconnect safe discharge and lockout;
PWR-09 disconnect motor, encoder, CAN, tool power one at a time while in protected bench setup.
Acceptance limits must derive from selected datasheets, legal standards and safety specification; no results are provided or assumed in this project.
