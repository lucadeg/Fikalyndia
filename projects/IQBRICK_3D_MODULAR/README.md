# IQBRICK — Modular Additive Construction System
## Progetto industriale indipendente, integrabile con IQube × Fikalyndia

**Versione:** 0.1.0 · **Data:** 10 ottobre 2026 · **Stato:** architettura e prototipi digitali di prefattibilità, non componenti qualificati.

### Missione
Trasformare container, laboratori agroalimentari, impianti idrici/energetici, attrezzi agricoli, robot, recinzioni, magazzini e infrastrutture ausiliarie in una biblioteca di **pezzi interoperabili stampabili in 3D o costruiti in modo ibrido**, montabili, smontabili, riparabili, riconfigurabili e trasportabili in kit. Il principio «tipo LEGO» riguarda **interfacce comuni e reversibilità**, NON la capacità statica degli incastri plastici né l'uso di brevetti/marchi di terzi.

### Vincoli assoluti
1. Mai presentare un prototipo stampato FFF/FDM come strutturalmente qualificato senza verifiche, prove, controlli di produzione e accettazione.
2. La stampa 3D non sostituisce per impostazione predefinita travi, pilastri, fondazioni, muri controterra, ancoraggi primari, serbatoi in pressione, sollevatori, giunti di sicurezza, assi portanti e protezioni machine-safety.
3. Per moduli ipogei di Fikalyndia, la struttura resistente e la tenuta al terreno/acqua sono progettate indipendentemente; IQBRICK può fornire **interni/removable fit-out e utility skids**, non un interrato in pezzi di plastica.
4. Ogni soluzione entra in campo soltanto attraverso dossier materiale + CAD + analisi rischi + qualifica per applicazione + verbale test e, quando necessario, certificazioni.
5. Compatibilità con la priorità primaria Fikalyndia: produzione e trasformazione del fico d'India; nuova coltura soltanto con approvazione incrementale.
6. Distinguere prototipo da prodotto vendibile: i file CAD dimostrativi non autorizzano sollevamento, contatto alimentare, enclosure elettrici, impiego all'aperto, montaggio su robot o protezione persone.
7. I file non certificano marchi, sistemi di costruzione, proprietà intellettuale o conformità.

### Struttura della repository
- [Master blueprint](docs/MASTER_BLUEPRINT.md): architettura prodotto, famiglie di moduli, interface contract e configurazioni.
- [Engineering & qualification](docs/ENGINEERING_STANDARD.md): progettazione, scelta processi, prove, release gates e sistemi di qualità.
- [Industrial plan & unit economics](docs/INDUSTRIAL_ROADMAP.md): roadmap, costi per pezzo, strategia di produzione e vendita.
- [Risk register](docs/RISK_REGISTER.md): rischi tecnici, industriali, legali, governance e mitigazioni.
- [Catalogo parti](catalog/parts.csv): componenti iniziali classificati P stampabili non critici, H ibridi, X esclusi da sostituzione plastica.
- [Catalogo materiali](catalog/materials.csv): opzioni tecniche da qualificare per lotto/processo, non schede certificate.
- [OpenSCAD parametrico](cad/iqbrick_interface.scad): provini visuali non portanti, link a interfacce ed elementi di allineamento.
- [BOM calculator](tools/quote.py): stima puramente parametrica di costo e tempi, senza prezzi reali.
- [Test automatici](tests/test_iqbrick.py): validazione catalogo e safety defaults.

### Regole di governance
- SKU univoco formato `IQB-<DOMAIN>-<SEQ>`; revisione `Rnn`; stato immutabile dei lotti emessi.
- Ogni parte registra: funzione, carichi d'uso, classe, materiale/procedimento, licenze, prove, revisioni, ferramenta standard, condizioni ambientali, piano di sostituzione, fine vita.
- Nessuna parte `X` può essere convertita in `P` senza nuova revisione, hazard analysis, owner approvatore e qualifica del processo.
- La gamma è progettata per massimizzare **componenti standard riutilizzabili**, non il numero assoluto di pezzi stampati.
- Produzione locale soltanto con tracciabilità di filamento/pellet, macchina, orientamento, slicer, parametri, operatori, controlli e misure.

### Verifiche di riferimento da sviluppare
| Classe | Cosa è stampabile | Cosa serve prima dell'uso |
|---|---|---|
| P = printed non-critical | accessori, dima, contenitore non-food, clip di organizzazione | verifica fit, orientamento, creep, temperatura, UV se outdoor |
| H = hybrid / qualified | telaio metallico + rivestimenti stampati, supporto stampa + tiranti, recinzione, tool EOAT | resistenza componenti metallici, giunti, FEA/test, rischi macchina, commissioning |
| X = replace only with engineered/certified | telai primari, frenatura robot, recipienti in pressione, opere ipogee | soluzione industriale tradizionale oppure riprogettazione certificata come NUOVO prodotto |

### Integrazione
Riferimento funzionale: [Fikalyndia Master v2.2](../../docs/master/FIKALYNDIA_Master_Project_v2.2_2026-10-07_ESTRAZIONE_TESTUALE.md). La revisione IQube specifica per 1 ettaro è nella [PR #4](https://github.com/lucadeg/Fikalyndia/pull/4) e non è un prerequisito da fondere automaticamente.

### Avvertenza
Il software fornisce solo calcolo, catalogazione e geometrie sperimentali. La decisione di certificare, fabbricare e commercializzare sistemi edilizi, macchine, componenti food-contact o strutture di sicurezza necessita di tecnici competenti, prova di conformità e requisiti di destinazione specifici.


### Scomposizione dei componenti
- [WBS di ogni famiglia IQube/Fikalyndia](docs/ASSEMBLY_BREAKDOWN.md): struttura container, ipogeo, agricoltura, laboratorio food, WaterHub, PowerHub, magazzino, robotica e recinzioni.
- [Standard ingegneristico e test plan](docs/ENGINEERING_STANDARD.md): materiali, anisotropia, creep, tolleranze, sicurezza e qualifiche.
- [Riferimenti di conformità](docs/COMPLIANCE_REFERENCES.md) con riferimenti istituzionali.
- [Master blueprint](docs/MASTER_BLUEPRINT.md) e [roadmap](docs/INDUSTRIAL_ROADMAP.md).

### Esecuzione sul dispositivo con Python
Dalla cartella di questo sottoprogetto:

```powershell
python -B tools/validate_catalog.py
python -B -m unittest discover -s tests -p test_iqbrick.py -v
python -B tools/quote.py --inputs examples/illustrative_cost_inputs.json --kit IQB-KIT-A
```

La stima è una simulazione di costo dei **soli pezzi stampati**: esclude hardware esterno, certificazioni, overhead e installazione. Il file CAD OpenSCAD `cad/iqbrick_interface.scad` può essere esportato come STL da un'installazione OpenSCAD disponibile in un ambiente autorizzato; non è stato ancora renderizzato o fisicamente stampato/testato.

### Stato corrente
- 56 SKU catalogati come P (stampabile non critico), H (ibrido da qualificare) e X (non sostituibile con stampa plastica generica), inclusi 12 componenti aggiuntivi della famiglia robotica.
- Tre kit concettuali in `examples/pilot_kits.json`.
- Nessun pezzo approvato per impiego operativo, industriale, alimentare, strutturale o di sicurezza.
- I test automatici verificano coerenza catalogo e modello di stima, non proprietà materiali o sicurezza reale.


## IQBRICK ARM v0.2 — robotica a sei assi, multiutensile
[Accedi al progetto bracci robotici](robotics/README.md): varianti LITE6/WORK6 con sei joint cartridges, riduttori e motori BLDC, sensori assoluti, ODrive oppure MCU STM32G474 + TI DRV8353R come alternative da qualificare, cablaggio 24/48V, safety indipendente, 8 utensili concettuali, interfacce di tool-change, CAD OpenSCAD/URDF e modello di screening delle coppie. Contiene **62 voci BOM** e **20 circuiti cablaggio**, oltre ai test software. Non è un robot funzionante, certificato o autorizzato alla movimentazione.


## Stage 3 — 3D dynamics, DC regeneration, printable STL, evidence-based qualification

**Engineering code and source**
- [3D rigid-body dynamics](robotics/tools/dynamics6.py): transforms 6 DOF, centre-of-mass Jacobians, inertia matrix M(q), gravity, velocity and acceleration terms. Approximate model only: real joint cartridges, motor/gear rotor inertias, FEA and calibrated masses remain missing.
- [DC power / regenerative braking risk check](robotics/tools/power_regen_screen.py): manufacturer ODrive S1 50.5 V max vs 48 V nominal screening, assumed ideal capacitor and energy recovery. Not an electrical design.
- [Release evidence audit](robotics/tools/release_audit.py) with [15 open independent gates](robotics/config/qualification_register.json). This tool cannot authorize hardware motion.
- [Vendor-source candidate matrix](robotics/bom/verified_candidate_sources.csv): primary manufacturer URLs, mutually distinguish concept drive / MCU / gate driver / industrial safety reference / unsafe inference examples; all UNAPPROVED.
- [Reproducible ASCII STL geometry](robotics/tools/mesh_coupler_coupon.py) and [actual closed annular fit-test mesh](robotics/examples/tool_fit_annular_coupon_unrated.stl), NON LOAD BEARING and NOT a robot flange.
- [FAT/SAT physical test matrix](robotics/bom/fat_sat_test_matrix.csv) with **25 NOT_RUN physical tests**, evidence and responsible roles.

**Documentation**
- [Mechanical dynamics validation](robotics/docs/DYNAMICS_MECHANICAL_VALIDATION.md)
- [Drive and electrical safety review](robotics/docs/ELECTRICAL_DRIVE_REVIEW.md)
- [CAD drawing release plan](robotics/docs/CAD_RELEASE_AND_INTERFACE_DRAWINGS.md)
- [Procurement RFQ package](robotics/docs/PROCUREMENT_RFQ_PLAN.md)
- [FAT / SAT execution procedure](robotics/docs/FAT_SAT_EXECUTION_PROTOCOL.md)
- [Prioritized engineering backlog](robotics/docs/ENGINEERING_EXECUTION_BACKLOG.md)

**Automation:** [IQBRICK Robotics CI template](robotics/ci/iqbrick-robotics-ci.template.yml) defines Python unit tests, catalog rules, blocked qualification and URDF integrity. It is **NOT active** as a GitHub workflow because the connected GitHub OAuth token lacks the workflow scope; local tests run successfully.

**Verification:** run core and robotics unittests with standard library Python; python dependencies such as numpy, scipy or FreeCAD are not required for the mathematical model. This is a design deliverable and mathematical regression suite, not installed industrial hardware.
