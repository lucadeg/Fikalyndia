# IQBRICK ARM — Moduli robotici multifunzione e multiutensile
**v0.2 — 10 ottobre 2026 — STATO: CONCEPT VALIDATION / SOFTWARE TESTED, HARDWARE NOT BUILT.**

Sottoprogetto di [IQBRICK](../README.md), all'interno di Fikalyndia. Prototipazione di bracci robotici a 6 DOF con cartridge per asse, backbone metallico, covers stampate in 3D, modularità manutentiva, controllo servo e cambio utensile in una cella industriale protetta. Progettazione per fabbricazione ibrida e sicurezza verificabile, senza sostituzione indiscriminata dei componenti strutturali con plastica FFF.

## Varianti
| Config | Geometria indicativa | Target payload | Power bus | Stato |
|---|---|---|---|---|
| ARM-LITE6 | 6DOF, reach concettuale 450 mm | 0,5 kg | 24 Vdc | banco, non qualificato |
| ARM-WORK6 | 6DOF, reach concettuale 650 mm | 2 kg | 48 Vdc | futuro industriale leggero, non qualificato |
| ARM-X | futura estensione industriale | non definito | da progettare | non sviluppata |

I valori di payload, coppia, velocità e precisione **NON SONO SPECIFICHE GARANTITE**. La massa dell'utensile va conteggiata separatamente e sottratta al carico disponibile, e i limiti effettivi variano lungo lo sbraccio.

## Pacchetto di progettazione
- [Master specifica 6DOF](docs/ARM_MASTER_SPEC.md) — sei assi, cinematica, casi d'uso, carichi, gearbox e decision gate.
- [Elettronica e cablaggi](docs/ELECTRONICS_WIRING.md) — STM32G474RE, TI DRV8353R, opzione ODrive S1, 24/48V, FDCAN/EtherCAT, safety, encoder, cavi e connettori.
- [Toolchanger e multiutensile](docs/TOOLING_AND_APPLICATIONS.md) — TOOL-GRIP2/SOFT/VAC/VIS/SCAN/PROBE/BRUSH/CUT.
- [Sicurezza e software](docs/SAFETY_AND_CONTROLS.md) — safety PLC/relay, stop, freni, ROS2 e scenari d'integrazione.
- [Materiali, montaggio e qualifica](docs/MATERIALS_ASSEMBLY_QA.md) — acciaio, alluminio, ASA, PA12, TPU, joint cartridges, prototipazione e QA.
- [BOM hardware/PCB/chip candidate](bom/arm_candidates.csv) — 62 righe esclusivamente UNAPPROVED.
- [Harness & netlist](bom/harness_netlist.csv) — 20 circuiti/categorie con costruzione, segregazione, test e dimensioni TBD.
- [Parametri modelli](config/arm_variants.json), [utensili](config/tools.json).
- [OpenSCAD concept 6DOF](cad/iqbrick_arm6_concept.scad), [URDF LITE6](examples/arm_lite6_preview.urdf), [URDF WORK6](examples/arm_work6_preview.urdf).
- [Pre-dimensionamento Python](tools/arm_design_checks.py) e [validatore offline prerequisiti cambio tool](tools/tool_change_precheck.py), [test](tests/test_arm_design.py).

## Come verificare sul dispositivo autorizzato
Da questa cartella:
```powershell
python -B -m unittest discover -s tests -p "test_arm_design.py" -v
python -B tools/arm_design_checks.py
python -B tools/arm_design_checks.py --variant WORK6 --urdf-stdout
python -B tools/tool_change_precheck.py
```
Il generatore offre anche --urdf-out **solo dentro .hermes** quando il runtime ha permessi di scrittura; il dispositivo remoto in questa sessione richiede scrittura tramite connettore e i modelli di esempio sono stati generati con output XML e salvati all'interno della stessa directory autorizzata.

### Nota sui calcoli e geometrie
- Screening WORK6 nel peggiore caso *statico orizzontale ipotetico*: J2 ≈27,625 Nm e J3 ≈13,351 Nm, **escludendo** dinamica, urti, masse joint-cartridge, frizione, efficienza gearbox, vincoli termici e fattori safety reali.
- Fattore numerico 2x nei file è soltanto moltiplicatore conservativo di screening, NON coefficiente di sicurezza sufficiente.
- URDF ha inerzie di placeholder e visual grossolani; non può produrre simulazione dinamica affidabile, collision model o dimensionamento reale.
- OpenSCAD concept non è un file per CNC/manifattura di assi in esercizio e l'STL non è stato esportato sul dispositivo in questa sessione perché OpenSCAD non risulta disponibile.
- Firmware servo, PCB, cablaggi fisici, toolchanger industriale e robot non sono stati costruiti né testati.
- Safety software e tool precheck **non sostituiscono** safety PLC certificato né analisi ISO 12100/10218.

## Verifiche prima dell'acquisto di hardware
Inventario reale dei carichi e del ciclo, relazione meccanica e CAD quotato, parametri coppia/riduttore/motore per tutti sei assi, datasheet vendor, portata toolchanger, PCB e circuiti safety, selezione cavi con ampacity e tempi di flessione, analisi normativa, prove bench, budget e ritorno economico. Nessuna linea BOM è approvata per ordine.

## Fonti tecniche ufficiali
- ST STM32G474RE: https://www.st.com/en/microcontrollers-microprocessors/stm32g474re.html
- TI DRV8353R: https://www.ti.com/product/DRV8353R
- ODrive S1: https://docs.odriverobotics.com/v/latest/hardware/s1-datasheet.html
- ODrive CAN: https://docs.odriverobotics.com/v/latest/manual/can-protocol.html
- ROS2 Control: https://control.ros.org/jazzy/doc/ros2_control/doc/index.html
- ISO 9409-1 (flange): https://www.iso.org/standard/36578.html
- ISO 10218-1 e 10218-2 2025: https://www.iso.org/standard/73933.html e https://www.iso.org/standard/73934.html
- UE regolamento macchine: https://eur-lex.europa.eu/eli/reg/2023/1230/en


## Stage 2 — verifica preliminare motori/riduttori
- [Gearbox and servo sizing calculator](tools/actuator_sizing.py) con [rapporti/rendimenti assunti](examples/gear_scenarios.json): valore meramente **illustrativo**, non scelta hardware.
- [Provino OpenSCAD dell'accoppiamento utensile](cad/toolchanger_alignment_coupon.scad): cover, locator e dock per prove geometriche. Non è una flangia portante né una serratura.
- [Test supplementari](tests/test_actuator_sizing.py) su rendimenti, coppia al motore, giri/minuto, validazione degli input e blocco di approvazioni fittizie.

### WORK6: esempio J2/J3 con assunzioni non verificate
| Asse | Rapporto ipotetico | Efficienza ipotetica | Coppia motore di screening | Velocità motore a 0,6 rad/s uscita |
|---|---:|---:|---:|---:|
| J2 | 80:1 | 75% | 0,9208 Nm | 458,37 rpm |
| J3 | 60:1 | 75% | 0,5934 Nm | 343,77 rpm |

Questi numeri **non includono coppia/inertia dinamica, urti, curve del motore, riduttore effettivo, limiti termici o fattori safety** e non autorizzano acquisto/avvio. Aggiornare con CAD di massa verificata e duty cycle reale. I risultati aggiuntivi sono coperti da dieci nuovi test: **42 test robotici**, più 20 del nucleo IQBRICK.


## Stage 3 — evidence-driven technical gate
The robotics package also includes:
- [dynamics6.py](tools/dynamics6.py), an independent 3D 6-axis rigid-body screening engine with numerical Coriolis and testable energy identities;
- [power_regen_screen.py](tools/power_regen_screen.py), a nominal 48V/50.5V voltage-headroom and simplistic regenerative-capacitor risk example, not a power circuit design;
- [release_audit.py](tools/release_audit.py), with the 15 still-open gates in [qualification_register.json](config/qualification_register.json);
- [source-linked component candidates](bom/verified_candidate_sources.csv) and [25 unexecuted FAT/SAT procedures](bom/fat_sat_test_matrix.csv);
- [3D printable annular fit coupon](examples/tool_fit_annular_coupon_unrated.stl) plus [stdlib STL generator](tools/mesh_coupler_coupon.py). The artifact is a printable *geometric test coupon*, not a load-bearing toolchanger.
- [Engineering documents](docs/ENGINEERING_EXECUTION_BACKLOG.md) with detailed mechanical, electrical, CAD, RFQ and FAT/SAT requirements.

The CI template (ci/iqbrick-robotics-ci.template.yml) defines software checks and fail-closed gates, but is not yet installed under .github/workflows because the GitHub OAuth credential lacks workflow scope. Locally executed tests do not prove physical safety, manufacturer performance, dimensional accuracy after printing or certification. Robot motors and manipulator hardware have **not been ordered, fabricated or energized**.
