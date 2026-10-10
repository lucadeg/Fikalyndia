# IPOGEO-P02 — Programma di esecuzione, KPI, test, rischio e Definition of Done

**Revisione 1.0, 10/10/2026**  
**Stato:** master plan esecutivo-documentale, non istruzioni a operare un sito non autorizzato.  
**Responsabili:** ruoli da nominare formalmente; nessuna nomina o lavoro svolto dichiarati.

## 1. Work breakdown structure (WBS)

| ID | Workstream | Owner previsto | Input | Deliverable da produrre | Gate |
|---|---|---|---|---|---|
| W01 | Impresa, agricoltura e bandi | commercialista+CAA | profilo beneficiario e bando vigente | parere scritto, requisiti, calendario | G0/G4 |
| W02 | Sito, edilizia e studio ipogeo | ingegnere+geologo | locali candidati | due diligence A/B/C e report sicurezza | G0 |
| W03 | Agronomia per specie | agronomo+responsabile colturale | ricette, semi, pilota | protocollo, risultati replicati e rese | G1 |
| W04 | Domanda commerciale | commerciale | clienti reali | LOI/preordini, prezzi netti, resi | G2 |
| W05 | Layout rack e process engineering | progettista impianti | prove specie/area | disegni, flussi e capacità verificata | G0/G5 |
| W06 | Energia/acqua/clima | termotecnico+elettrico | BOD e profilo energetico | carichi, PPFD, metering, 10y TCO | G3/G5 |
| W07 | Igiene e tracciabilità | QA alimentare+laboratorio | classificazione e processo | procedure, analisi, recall test | G5 |
| W08 | CAPEX e business plan bancabile | CFO+fornitori | offerte, contratti e BOD | cashflow mensile, bilanci, DSCR | G3 |
| W09 | Procurement e commissioning | PM+tecnici | specifiche firmate e permessi | contratti, FAT/SAT, as-built | G5 |
| W10 | IoT/ERP e dati | software/automation lead | protocolli, apparati e credenziali | sensori con provenance e dashboard | G5/G6 |
| W11 | Circolarità e ricerca substrati | ricerca agronomica/QA | campioni biomasse | analisi, autorizzazioni e bilanci | dopo G1 |
| W12 | Performance management | operations+finance | vendite/misure | report settimanali e interventi | G6 |

**Ogni workstream parte in stato `NOT_STARTED`**; non equiparare questo piano a collaudo o approvazione del team.

## 2. Dipendenze bloccanti e ordine dei gate

### G0 — Identità azienda, sito e sicurezza preliminare

- disponibilità giuridica e compatibilità destinazione agricola per indoor;
- area realmente coltivabile e layout rack CAD con tutte le vie di accesso;
- confronto edificio fuori terra vs locale sotterraneo sul sito reale;
- radon, CO₂, ventilazione, infiltrazioni, strutture, accessi e soccorsi verificati ove richiesto;
- progetto edilizio e costo completo A/B.

**DoD:** relazione firmata dei professionisti pertinenti e assenza di rischi legali/sicurezza non risolti. **NO-GO** se l'area di rack richiesta non ci sta in sicurezza.

### G1 — Prova biologica e industrializzabilità

- test in almeno due lotti/varietà rappresentative, ripetizioni per stagione o condizione climatica;
- qualità semi, germinazione, resa vendibile, scarti, kg/m²/ciclo, kg/m²/giorno, kWh, L e lavoro;
- qualità del prodotto, analisi microbiologiche appropriate, shelf-life reale;
- simulazione 12 mesi del calendario di semina e delle superfici occupate per specie.

**DoD:** dataset riproducibile, ricette approvate, gestione contaminazione, unit economics per specie e confronto con media aggregata del P&L. Fermare se la media target €30/kg e la resa modellata non sono sostenibili insieme.

### G2 — Fattibilità commerciale

- selezione clienti; listino **netto** e margini per formato e canale;
- accordi per ≥65% volume programmato [target aziendale], con date/condizioni e mix coerenti;
- valutazione rischio credito, consegne, annullamenti, resi e stagionalità;
- prove pilota con ordini ripetuti e pagati.

**DoD:** dossier contratti/LOI firmati e ponderazione prezzi su volumi realistici, non screenshot di e-commerce.

### G3 — Fattibilità finanziaria

- budget per voci con almeno due offerte tecnicamente comparabili per macro categoria;
- bilancio prospettico mensile 36 mesi e annuale 5 anni, imposte e ammortamenti;
- CAPEX/working capital/IVA, grant, debito, mutui, tassi, DSCR, garanzie;
- shock scenario energia +50%, vendita −20%, resa −25%, sottoutilizzo rack, anticipo grant negato, ritardo 12 mesi;
- copertura degli EBITDA negativi del ramp-up e risk reserve.

**DoD:** revisione indipendente dei calcoli, cassa non negativa rispetto alla riserva, covenant e DSCR secondo condizioni finanziatore; nessuna sovvenzione non concessa usata come cassa.

### G4 — Incentivi e ammissibilità

- requisito per produzione agricola su rack indoor/soilless, particelle e fascicolo;
- spese e massimali ammissibili, regime aiuto, documentazione tracciabile;
- controllo termini in particolar modo deleghe SRD01.05 scadute l'8/10/2026;
- controllo aiuti ricevuti dal medesimo beneficiario e spese condivise FIKALYNDIA/P01.

**DoD:** parere ammissibilità firmato e domanda presentabile formalmente nei termini applicabili; nessun “contributo ottenuto” senza atto amministrativo.

### G5 — Conformità e collaudi

- procedure sanitarie, sicurezza persone, antincendio, acque/radon se applicabili;
- accettazione FAT/SAT per tutti i principali apparati;
- elettrico e HVAC a carico pieno, margini e uniformità illuminazione;
- effettivo recall test prodotto;
- allarmi, fail-safe, cold chain e backup verificati in evento simulato.

**DoD:** verbali collaudo, permessi, as-built, manuali, piano manutenzione, formazione e responsabilità.

### G6 — Esercizio a regime

- vendite misurate 9,5 t/anno annualizzate, non solo capacità teorica;
- prezzi e costo variabile su fatture reali, personale pagato, resi e scarti tracciati;
- rispetto qualità e sicurezza alimentare;
- minimizzazione fermo impianti e contaminazione;
- cash flow netto e piani di ripagamento debito sostenibili;
- dati sensori genuine e revisione QA periodica.

**DoD:** almeno una finestra sufficientemente rappresentativa di cicli e consegne reali, con contabilità, audit e risultati verificati. Un KPI non misurato non passa come `PASS`.

## 3. Schema dati di qualità e controllo

### 3.1 Entità

```text
seed_supplier(id, legal_name, qualified_at, qualification_state)
seed_lot(id, supplier_id, species, variety, lot_code, received_at,
         safety_documents, germination_test_ref, release_state)
media_lot(id, supplier_id, material, food_safety_ref, release_state)
recipe(id, version, species, sowing_density_g_m2, media_ref, photoperiod_h,
       PPFD_umol_m2_s, water_strategy, climate_limits, validation_state)
tray_lot(id, recipe_id, seed_lot_id, media_lot_id, trays, area_m2,
         sowed_at, rack_id, level, release_state)
reading(id, source_device, sensor_id, metric, units, value, recorded_at,
        received_at, quality, calibrated_at, calibration_ref)
harvest(id, tray_lot_id, harvested_at, gross_kg, saleable_kg, rejects_kg,
        labor_minutes, reject_reason)
pack_lot(id, harvest_id, sku, count, net_weight_kg, packed_at,
         chilled_at, shelf_life_test_ref, QA_release)
dispatch(id, pack_lot_id, client_id, vehicle_id, dispatch_at,
         temperature_log_ref, invoice_ref, returned_kg)
```

### 3.2 Garanzie

- `timestamp` del sensore e `received` separati; NTP/RTC accurati.
- `stale`, `degraded`, `disconnected`, `error` distinti e visibili.
- Calibrazione per misura/sonda con scadenza.
- Audit append-only di cambi setpoint, override, registri di raccolto e azioni QA.
- Recovery locale da caduta rete, upload idempotente, checksum e readback dopo upload.
- Sicurezza e ventilazione non affidate solo ad automazioni cloud.
- Archivio costi/ricavi riconciliato con contabilità, non con sensori.
- Esclusione esplicita di dati simulati o seed demo da dashboard produttiva.

## 4. KPI definizioni, source of truth e frequenza

| Indicatore | Formula | Evidenza | Frequenza |
|---|---|---|---|
| Occupazione rack | m²×giorni effettivamente occupati / m²×giorni disponibili | registro tray-lot | giornaliera |
| Cicli medi | lotti finalizzati e m²×giorni per specie | calendario colturale | settimanale |
| Kg freschi lordi/m² | kg raccolti lordi / m² effettivamente raccolti | bilance e superfici | per lotto |
| Vendibilità | kg QA accettati / kg lordi | harvest+QC | per lotto |
| Sell-through | kg fatturati netti resi / kg vendibili | ERP+fatture | settimanale |
| Prezzo medio incassato | ricavi netti effettivi / kg netti venduti | contabilità+fatture | mensile |
| Energia specifica | kWh misurati nel periodo / kg venduti | contatore+ERP | settimanale |
| Energia LED | kWh circuiti LED / kg venduti | sottomisuratori | settimanale |
| Acqua specifica | litri verificati / kg venduti | flowmeter | settimanale |
| Costo semi unitario | € semi consumati / kg venduti | acquisti+magazzino | mensile |
| Costo variabile | OPEX variabili effettivi / kg netti venduti | contabilità | mensile |
| FTE e lavoro | ore operative / vassoio e per kg | presenze/log lavorazioni | settimanale |
| EBITDA | ricavi−costi operativi prima ammort. e interessi | contabilità | mensile |
| DSO | giorni medi incasso su crediti commerciali | scadenzario | mensile |
| DSCR | CFADS / servizio debito dovuto | finanza | mensile/trimestrale |
| Recall completeness | lotti con rintracciabilità bidirezionale completa | test QA | periodica |
| Sensori validi | campioni verificati, non stale / campioni attesi | SCADA | giornaliera |

Le medie devono essere segmentate per specie, periodo, ricetta e cliente; la media generale non deve mascherare perdite sulle aromatiche.

## 5. Matrice test di accettazione

| Test | Input | Esito atteso |
|---|---|---|
| perdita connessione sensore UR | staccare sensore test | allarme `STALE`, nessun dato sintetico |
| divergenza misure PPFD | sensore di controllo indipendente | setpoint non validato, blocco promozione ricetta |
| supera temperatura cella | condizione prova sicura | incidente QA, lotto in verifica |
| guasto pompe irrigazione | simulazione sicura | arresto previsto e indicazione consumi |
| perdita alimentazione | UPS/impianti sicurezza | procedura documentata, nessun accesso pericoloso |
| prodotto contaminato | lotto di prova marcato non conforme | blocco spedizioni, recall simulato |
| dato raccolto anomalo | gross < saleable oppure kg negativi | validazione rifiuta e registra |
| duplicazione ingest | inviare stesso `reading_id` due volte | singolo record senza perdita |
| ingresso seme ignoto | seed-lot non approvato | semina inibita o blocco QA |
| audit cliente | cercare pack-lot in fattura | tracciabilità backward e forward completa |
| conflitto programmi finanziati | medesima fattura attribuita P01/P02 | segnalazione doppio finanziamento |

Tutti i test attualmente **NOT_RUN**.

## 6. Rischi misurabili e kill-switch

| Trigger | Condizione osservata | Decisione |
|---|---|---|
| assenza di luogo autorizzabile | sito A/B non compatibile | annullare investimento sito |
| PPFD/DLI non raggiungibili | progetto rack non supporta luce utile | correggere geometry/costo o NO-GO |
| costi €/kg superiori ricavo | margine contributivo negativo persistente | stop linea varietale |
| vendite < pareggio | volume annuo in proiezione < 7,78 t | congelare aumento CAPEX |
| prezzo medio < €30 con costi invariati | EBITDA inferiore al modello | ricalibrare prezzo/canale e capacità |
| energia oltre baseline | costo energia supera €55k | aggiornare P&L e potenza impianti |
| scarto > ipotesi 10% | dati multi-lotto | fermare scale-up e indagare cause |
| abnormi resi e perdita shelf life | reclama clienti e test microbiologici | blocco SKU, investigazione e richiamo dove dovuto |
| sensori safety inaffidabili | non disponibilità dato critico | controlli locali/fail-safe e stop accesso |
| incentivo inaccessibile | esito legale/CAA | bilancio senza grant o stop |
| DSCR sotto soglia lender | stress tesoreria | stop nuovo investimento e rinegoziazione |

Queste soglie sono **criteri interni di controllo**, non limiti legali universalmente applicabili.

## 7. Piano in milestone

| Milestone | Orizzonte indicative | Output atteso |
|---|---|---|
| M0 | 0–1 mese | scope, autorizzabilità preliminare, piano prove e preventivi pilota |
| M1 | 1–3 mesi | lotti pilota, dati qualità/energia, primi ordini pagati |
| M2 | 3–6 mesi | comparazione sito, contratto vendita, piano cassa 36 mesi |
| M3 | 6–9 mesi | eligibility incentivo, architettura, CAPEX e finanziamenti certi |
| M4 | 9–15 mesi | opere e attrezzature SOLO se autorizzate, collaudi |
| M5 | 15–24 mesi | ramp-up multivarietale e dashboard produttiva reale |
| M6 | 24–36 mesi | risultati industriali e criteri di espansione |

Calendario nominale: i tempi dipendono dai bandi e dalle autorizzazioni, non sono scadenze promesse.

## 8. Stato dei lavori al commit

Documentazione tecnica **completata in forma preliminare**. Nessun campo della tabella seguente può essere convertito in PASS senza evidenza:

| Campo | Stato |
|---|---|
| Sito disponibile e rilevato | `NOT_STARTED` |
| Valutazione sito ipogeo | `NOT_STARTED` |
| Prove semina/raccolto | `NOT_STARTED` |
| Analisi alimento e shelf-life | `NOT_STARTED` |
| Contratti clienti | `NOT_STARTED` |
| Preventivi vincolanti | `NOT_STARTED` |
| Eligibilità bando | `NOT_STARTED` |
| Finanziamento ottenuto | `NOT_STARTED` |
| Permessi edilizi/sanitari | `NOT_STARTED` |
| FAT/SAT impianto | `NOT_STARTED` |
| Dati/IoT reali | `NOT_STARTED` |
| Produzione commercializzata | `NOT_STARTED` |
