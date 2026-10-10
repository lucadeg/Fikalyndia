# IQBRICK — Roadmap, modello economico e go-to-market v0.1
## Principio operativo
Prima sviluppare **10–20 pezzi semplici con domanda certa** all'interno dell'ecosistema Fikalyndia, poi standardizzare le interfacce e solo dopo investire in una farm industriale o perseguire componenti ibridi qualificati. Confrontare sempre la stampa con acquisto di componenti standard commerciali.

## 1. Fasi e investment gates
| Fase | Orizzonte indicativo | Output verificabile | Gate |
|---|---|---|---|
| P0: catalogo e standard | settimane 0–4 | interface P25, SKU, CAD parametrici, rischio e tests software | D0: dati coerenti |
| P1: prototipi da banco | mesi 1–2 | 3 kit stampati, provini, prime fixture | D1: fit e qualità fisica |
| P2: trial in laboratorio | mesi 2–4 | monitor sensor/cable holders, kit fence non portante | D2: misure UV, creep, costi e revisioni |
| P3: validazione applicativa | mesi 4–8 | prime integrazioni interne IQube/Fikalyndia con procedure | D3: user acceptance e hazard clearance |
| P4: produzione su richiesta | mesi 8–15 | workflow ERP/printing, seriali, SLA, stock minimizzato | D4: costi unitari e qualità misurati |
| P5: moduli grandi e robotica | 15–30 mesi | pannelli ibridi, prototipi robot e recinzioni testati | D5: qualifica, richiesta di acquisto e ROI |
| P6: scala commerciale | oltre 30 mesi | 2nd supplier, kit installabili, eventuali OEM licence | D6: clienti e conformità |
Queste non sono scadenze garantite. Nessun pezzo critico passa i gate solo perché una stampa funziona da banco.

## 2. Prime tre famiglie da industrializzare
**KIT-A Sensor & Irrigation:** custodie meteo, staffe non portanti, piastra d'interfaccia, supporti tubo senza pressione. Utile nel campo Opuntia e misurabile con manutenzione.
**KIT-B Laboratory Service:** supporti QR, cover, pannelli cosmetici non fire-rated, canaline di servizio non sostitutive di sistemi certificati; smontaggio rapido per manutenzione.
**KIT-C Fence Accessories:** pannelli estetici modulari, portacartelli e clip, sempre su pali/ancoraggi in acciaio/alluminio dimensionati.
Dopo questi, progettare **KIT-D Robotic Gripper**, soltanto come prototipo a basso rischio ed enclosure protetto.

## 3. Design-to-cost
Per una parte stampata:
`C = massa_finale_g/1000 × prezzo_materiale_kg / (1−scarto) + ore_macchina × tariffa_ora + ore_operatore × costo_ora + hardware + postprocessing + QA + imballo + ammortamento_attrezzature + trasporto + overhead`.
Il calcolo nel repository è un esempio **estendibile**: usa costi dichiarati in input e non rappresenta offerte correnti.

Per una struttura vendibile: sommare stampati, estrusi, ferramenta, lavorazioni e laboratori + installazione + permessi + manutenzione + garanzia e costo del capitale. Compare con (A) ricambio commerciale, (B) taglio CNC, (C) stampaggio, (D) componenti modulari di mercato. Misurare €/funzione e €/anno di vita utile, non soltanto €/kg di plastica.

## 4. Sensitivity analysis imprescindibile
Variabili: tempo macchina, OEE stampa, costo filament/pellet, rework e scarti, tempo di finitura, costo kit hardware, costo trasporto, domanda per anno, cambio materia prima, guasti, UV/temperatura, tempo montaggio, sostituzioni. Scenario downside: domanda dimezzata, fail rate raddoppiato, fermo stampanti, materiale raddoppiato, 10% parti respinte; usare come prove scenari, non predizione.

Per non stampare un particolare: se il costo pieno unitario da stampa supera quello dell'alternativa fornitrice a parità di qualifica e prestazione e non compensa con lead-time/customization/downtime evitati, adottare il componente esterno.

## 5. Pianificazione della produzione
- S0: produzione service bureau qualificata vs 1 stampante esistente. Acquisto farm solo dopo numero di parti/ore sufficienti, tasso di qualità e clienti paganti.
- S1: laboratorio controllato per materiali e parametri, inventario lotti e SOP sicurezza/ventilazione.
- S2: printer farm ridondante, supply di materiali, metrologia calibrata, release gates, gestione incidenti e recall.
- S3: stampa grande formato/pellet solo dopo validazione di pannelli e domanda annua; ipotizzare stampi per componenti di grande tiratura.

## 6. Strategia commerciale
1. Ricambi personalizzati e componenti di manutenzione per gli impianti IQube/Fikalyndia, con tracciabilità e niente parti critiche.
2. Libreria di kit universali ad alta riparabilità per sensori, agritech e magazzini.
3. Moduli per fabbricati prefabbricati, senza pretendere qualifica strutturale del «brick».
4. End effector e accessori per robot industriali sotto accordi con integratori e certificatori.
5. License della libreria parametric CAD e sistema di configurazione, con QA delle terze parti e controllo di revisioni.

Nessuna vendita o SLA promessi senza qualifica/costi misurati e supporto post-vendita.

## 7. KPI
| KPI | Formula | Soglia |
|---|---|---|
| First pass yield | pezzi accettati senza rilavorazione / pezzi stampati | definire per SKU dopo pilot |
| Material utilization | massa parti accettate / massa consumata | benchmark vs alternativa |
| Energy efficiency | kWh/(pezzo accettato) | confronto per lotto |
| Lead time | data accettazione ordine → rilascio | da misurare |
| Repairability | tempo medio sostituzione e % parti riutilizzate | confrontare baseline |
| Assembly complexity | operazioni critiche e utensili richiesti | minimizzare |
| Unit landed cost | costo pieno netto/pezzo accettato | inferiore a alternative o utilità aggiunta |
| Defects in service | non conformità per 1000 parti-mese | scala critica applicazione |
| Sustainability | kgCO₂eq/anno su vita utile e % materiale riciclato verificato | test LCA |
| Safety | near miss e richiamo parti unsafe | tolleranza zero per claim non supportati |

## 8. Team minimo e competenze
Product owner, CAD/DFAM, specialista stampa 3D, materiali/polimeri, ingegnere meccanico, responsabile sicurezza prodotto, tecnico QA, supply/finance. Per edilizia, alimentare, robotica e impianti: esperti abilitati dedicati alla relativa conformità. Nessuna «certificazione universale» affidata al solo team software.

## 9. Deliverable per passaggio a preproduzione
- CAD versionati e disegni quotati, qualificazione materiale, piano CTQ e risk assessment.
- Report prove meccaniche e ambientali con dati raw; metrologia e release.
- Istruzioni montaggio e limite d'uso con ID revisioni.
- BOM piena, costo reale, contratti fornitori, analisi vita utile e riparabilità.
- Prove funzionali on site e procedura di sostituzione con seriali.
- Firma safety/QA per impiego specifico e corretta valutazione normativa.
