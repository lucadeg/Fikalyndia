# IQBRICK ARM — RFQ / vendor comparison / assembly procurement

## Procurement remains blocked
No motor, reduction gearbox, safety device, connector, custom PCB or brake can be approved for purchasing from this repository alone. Current BOM is a candidate list with unknown exact SKU, lead time, order quantities, costs and real load performance. The linked vendor references substantiate specific published facts but do not constitute quotations.

### Minimum RFQ package for every J1–J6
Robot variant, axis name and design envelope; axis effective torque vs q/qd and transient spectrum; rotational speed profile; gearbox reduction, backlash, lifetime, peak impact; allowable output radial/axial moment; motor continuous/peak current at supply extremes; encoder absolute resolution and feedback bus; brake normally-held rating and response; thermal environment; mass/COM/inertias from CAD; flange/shaft OEM STEP; harness flex requirements; EMC; regulatory file; supply and accessories; warranty, spare parts and lead time.

### Safety component RFQ
- Certified safety drive inputs where required with exact safety manual/revision and certificates (PLr derived by engineer).
- Door guards, dual-channel E-stop, safety PLC/relay, interlocks, safe brake control, overload protection, separated wiring and safety validation support.
- Toolchanger mechanical retention and two independent status measurements with validated failure modes; tool rack positive support.
- Robot enclosure with rated guarding where exposure risks require it. Never replace safety guard with printed casing without appropriate product qualification.

### Evaluation matrix — metrics not invented
| Decision category | Evidence | Gate |
|---|---|---|
| Torque & speed | vendor curves across actual temperature, voltage and velocity | all axes compatible at full tool + payload |
| Lifetime & precision | reducers, joint bearings, fatigue and thermal growth | document tolerance and repeatability |
| Safety capability | exact product/option safety certificate and architecture | competent safety engineer accepted |
| Backdrive / power loss | brake and mechanical retention test plan | no uncontrolled fall risk |
| Supply/headroom | published max/ripple, regen, braking resistor | no nominal regime at/over limit |
| Full installation cost | units, modules, cabling, commissioning, technical support, tax | comparable 3 RFQs when available |
| Repairability | replaceable cartridge, lead time spare/repair | maintainability KPI measurable |
| Security | firmware/signing, supported lifecycle, vulnerability policies | IT/OT risk acceptable |
| Traceability | serial, CAD source, manufacturing lot and revision | no untraceable parts |
| Environmental | coating, ingress, washdown, corrosion, radon/site | use-case compliance signed |

Weights and scores **remain TBD** until stakeholder input on real use case. Do not fabricate "winning part" or pricing.

### Suggested supply chain strategy
P0: use commercial components, qualified motor controller and supplier-provided STEP data. P1: design one joint as a bench fixture and measure curves before ordering six full assemblies. P2: buy six axes only after verification of gearbox, safety and continuity. P3: commission protective cell with one light payload and measure throughput. P4: cost reduction via qualified machined + printed noncritical components, custom electronics only where lifecycle volume justifies engineering costs.

### Printed-vs-commercial break-even
Unit printed cost = material + failure/reprint + time machine + operator + inspection + insert hardware + finishing + test + packaging + warranty; cost of downtime and change control additional. Compare to CNC, injection molding or purchased assembly. For a one-hectare agricultural site, the first ROI objective is practical handling of manufactured goods and lot scanning — not building six-axis robots before a profitable use case exists.

### Open engineering questions
Exact end-effector SKU and mass, product dimensions, payload grasp types, cycles/hr and duty, workcell footprints, operator interactions, power connection, service environment, factory compliance and budget. Without these constraints, **final** motor/gear/cable sizing is an unsupported claim.
