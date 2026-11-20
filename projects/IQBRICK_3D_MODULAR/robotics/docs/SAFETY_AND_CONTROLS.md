# IQBRICK ARM — Safety, firmware e software industriale
**Posizione:** nessuna prestazione di sicurezza certificata, robot non operativo. Gli esempi qui servono a progettazione e review tecnica, NON sono logiche sufficienti per attivare motori.

## 1. Interfacce tra livelli
| Livello | Esempi | Tipologia | Non deve fare |
|---|---|---|---|
| Safety indipendente | safety PLC, E-stop 2 canali, porte interbloccate, drive safety e freni | safety-related con progetto PLr/SIL | delegare stop alla rete ROS |
| Servo drive | ODrive S1 candidato o servodrive industriali qualificati | controllo real-time corrente/velocità/posizione | ignorare watchdog, encoder e fault |
| MCU assi custom | STM32G474 + DRV8353R + MOSFET a PCB progettato | azionamento e diagnostica NON safety | rivendicare STO certificato senza qualifica |
| Motion supervisor | ROS2/ros2_control, MoveIt2 | planner e dispatch non safety | protezione unica contro collisioni |
| MES / WMS | FarmOS, lotto, ricette, storici | applicazione business | scrivere direttamente i bit safety |
| Tools | manifest e ID tool | gestione funzioni e ricette | sbloccare latch se robot in moto |

**Safety hazard note:** una fermata STO rimuove coppia motrice, ma un asse verticale può cadere. Progettare funzioni distinte per arresto, mantenimento in posizione e trattenimento carico mediante appropriati freni/counterbalance/ritenzione verificati.

## 2. Safety function register
| SF | Hazard | Safety function to design | Evidence needed |
|---|---|---|---|
| 01 | accesso area moto | interlocked guarding, restart prevention | PLr, stop-time, proof test |
| 02 | emergency | E-stop dual-channel, diagnose faults | measured validation |
| 03 | caduta braccio senza corrente | brake/hold/counterbalance strategy | loss-of-power dynamic test |
| 04 | caduta utensile/merce | tool retention mechanical positive, monitored latch | drop/impact tests |
| 05 | fuori corsa / overtravel | limitazione meccanica + safety-rated monitoring dove richiesto | envelope tests |
| 06 | toolchanger non completamente inserito | no enable until coupled and verified | injected faults |
| 07 | sovracorrente / incendio | DC protection, fuses, earth bonding, cabinet EMC | short-circuit thermal tests |
| 08 | errore bus o encoder | stop policy independent of cloud | watchdog and encoder fault tests |
| 09 | pneumatic residual pressure | depressurization and protection | rupture/isolation tests |
| 10 | igiene alimentare | cleanability, contact compliance | MOCA/HACCP process dossier |
| 11 | umidità/radon/ipogeo | local emergency engineering and occupancy study | legally approved site study |

Non scegliere arbitrariamente PLd/PL e: il PLr è derivato da analisi del rischio della **funzione specifica**, poi validato. ISO 12100, ISO 13849-1, ISO 13849-2 / IEC 62061, IEC 60204-1 dove applicabili; sicurezza robot e integrazione ISO 10218-1/-2:2025, UE Reg. 2023/1230. ISO 10218-1/-2 non coprono ogni rischio di ambiente ipogeo o processo igienico: richiedono analisi supplementari.

## 3. Firmware/drive lifecycle
- Development bench isolate a single motor with constrained PSU, positive emergency isolation, transparent fixtures; no free suspended payload.
- Joint electronics monitor power bus V/I, motor phase, thermals, absolute joint encoder, motor encoder, faults and timestamp freshness.
- Config per motor/encoder immutable release version with CRC/hash; commissioning only after calibration.
- EtherCAT/CAN watchdog, stale sequence id rejection, acceptable jitter measured. Tracking error leads stop policy validated.
- Device firmware signed/reproducibly built where supported; secure update and rollback only with correct drive parameters and requalification.
- Process and motor safety must not be auto-enabled from LLM, dashboard or generic API.

## 4. URDF and ROS2 integration
- Robot model source of truth must eventually be CAD with real geometry and mass/inertia. Included URDF generator is **GEOMETRY-ONLY PREVIEW** with placeholder inertias; simulations cannot be used for torque/production.
- ROS2 control interface: joint state feedback, commands through verified hardware driver, joint limits and fault integration. Model xacro joints, tool0 and calibration; collision geometry separate from visual.
- Tool manifest: whitelist, revision, TCP, mass/CoG, connector budget, allowed application, calibration state, date, signed release.
- Motion planner: MoveIt2 can compute paths and collision checks, but cannot replace physical protective devices.
- Live safety signals are read-only in ROS/dashboard; reset and enable require correct validated operations.
- Telemetry with immutable job IDs, calibration version, param hash, actual joint trends, QA evidence, incidents.

## 5. Suggested integration tests (all unexecuted physical)
I1: E-stop press; I2: door opens; I3: broken E-stop input; I4: lost encoder; I5: CAN frame flood/disconnect; I6: braking on loss of 24/48V; I7: overheated driver; I8: wrong tool ID; I9: tool latch open under load; I10: vacuum loss; I11: TCP mismatch; I12: invalid joint limit; I13: bus brownout; I14: restart prevents unexpected motion; I15: cable snag; I16: panel/rack collision; I17: radon/ventilation interlock in underground environment.
Each requires dated evidence, measurement and approved expected behavior, not just test name.

## 6. Industrialization gate
F0 requirements and finite model; F1 benchtop axis with no dangerous load; F2 six-axis mock cell and trajectory simulation; F3 mechanical component tests and assembly; F4 safety integration validated; F5 operation on enclosed pilot cell; F6 food/outdoor/underground adaptation separately. No F>0 currently closed by these docs alone.
