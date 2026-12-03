# IPOGEO-P03 — Piano di esecuzione, indicatori, TDD agronomico e Definition of Done

**Versione:** 1.0 • **10/10/2026**  
**Stato:** progettazione documentale completata, nessun programma operativo messo in esercizio.

## 1. Governance e responsabilità

Definire un PM responsabile integrità scope/budget, un agronomo/botanico responsabile delle colture e identificazione specie, un tecnico edilizio/impiantista per le condizioni ipogee, un responsabile QA/OSA per sicurezza alimento, un CFO per beneficiario e finanza, un responsabile commerciale/supply, un lead automazione e uno specialista finanziamenti.

Le responsabilità sono **ruoli da nominare**, non incarichi attivi.

## 2. Work Breakdown Structure

| WBS | Workstream | Artefatto richiesto | Gate |
|---|---|---|---|
| W01 | titolo immobile e sito ipogeo | due diligence proprietà, geologia, radon, uso edilizio e piano alternativo A/B | G0 |
| W02 | scoping settoriale e attività agricola | parere su D.Lgs 75/2018, 2135 c.c., prevalenza, coltivazione vs acquisti | G0/G4 |
| W03 | fitofarmaci e biomassa esterna | anagrafica specie/parti, partner, schede agronomiche, contratti 28t | G1/G2 |
| W04 | coltura LED | studio varietale PPFD/DLI, rack, acqua, resa/taglio, costi | G1 |
| W05 | drying | test tempo/temperatura/acqua, microbiologia e processo in batch | G1/G5 |
| W06 | mercato | LOI/campioni e prezzi veri fresco/secco, buyer QC | G2 |
| W07 | impiantistica sito | CAD, dryer/HVAC/LED, elettrico, movimentazioni e utilities separate | G0/G5 |
| W08 | sicurezza e compliance | SUAP, ASL, food law, safety lavoro, classificazione prodotto | G4/G5 |
| W09 | economia | offerte, CAPEX/OPEX/EBITDA, tesoreria, prestiti, DSCR, IVA, grants | G3/G4 |
| W10 | contratti e acquisti | procurement comparabile, cronoprogramma cantiere e contratti | G5 |
| W11 | software/IoT | provider sensors autenticati, lot traceability, QA, cost centers | G5/G6 |
| W12 | sostenibilità | indicatori veri di acqua/energia/scarti e filiera materiali recuperati | G6 |
| W13 | esercizio | manutenzione, registri, controlli di processo e marginalità per prodotto | G6 |

## 3. Condizioni di accettazione per fase

### G0 — Sito e perimetro

- livello fisico o volume ipogeo identificato con titolo e rilievo;
- alternativa fuori terra valutata con medesime prestazioni richieste;
- verifica compatibilità agricoltura + centro lavorazione;
- radon, ventilazione, infiltrazioni, evacuazione, antincendio e portate di macchina verificati;
- calcolo superifici utili, percorsi, ingresso merci, trasporto e vie d'esodo.

**Fail-closed:** nessun capitolato lavori né spesa irrevocabile se un obbligo o rischio critico resta irrisolto.

### G1 — Controlli botanici e resa

- almeno due cicli indipendenti e replicati sulle specie principali;
- misure `fresh_gross`, `fresh_saleable`, `dry_mass` per specie e lotto;
- umidità iniziale e finale, attività acqua e rapporto reale fresco/secco;
- tempi labor/operator per kg e per tray, rese su stagioni/lotti;
- analisi microbiologia e contaminanti in base alla destinazione;
- qualificazione materie prime esterne e condizioni raccolta/consegna.

**Fail:** se il fattore 5:1 e tasso vendibilità 90% non riflettono il mix reale, rigenerare tutti i CSV e KPI economici, non manipolare le percentuali per centrare €333k.

### G2 — Mercato/supply

- buyer qualificati per **fresco** e **essiccato** distintamente;
- prezzo netto effettivo e condizioni di incasso, sconti, resi, MOQ;
- accordi su almeno il 60% di quantità della rispettiva linea, con calendario di consegna;
- proof-of-demand, ordini pagati pilota e valori per anno;
- contratto e capacità per almeno 28t annue di biomassa partner o mix alternativo calcolato.

**Fail:** vendite a €55/kg per 3,6t essiccate solo come listino non superano G2; profili botanici e prestazioni buyer obbligatori.

### G3 — Finanzia­bilità reale

- almeno due offerte per ogni macrofornitura, cost allocation per P03;
- CAPEX completo per alternativa ipogea/outdoor e fisso/working capital separati;
- mensilizzazione ≥36 mesi ricavi/merce/lavoro/clima/credito clienti;
- finanziamenti e incentivi **solo se concessi** nelle entrate certe;
- scenario no-grant e delayed-grant, tassi/interessi/rate/covenant;
- DSCR e cash minimum mensile, variabili stagionali e shock;
- prove di cassa per coprire **−€97.450 di drawdown operativo modellato**, più capex, IVA e buffer.

**Fail:** budget nominale €295k non dimostra cassa sufficiente. Nessun piano detto “bancabile” senza DSCR/CFADS verificabili e copertura dei negativi.

### G4 — Leggi, bandi e classificazione

- autorizzazioni a coltivazione/centro lavorazione e art. 2135 c.c. rispetto agli acquisti esterni;
- distinzione alimenti, integratori, cosmetici, farmaci ed erbe ad altri usi;
- calendario bando, agricoltore beneficiario, spese ammissibili, limiti cumulabilità;
- pratiche SUAP/ASL, registrazione attività, HACCP appropriato, documentazione tecnici;
- nessun claim sanitario o biologico senza base e prove.

### G5 — Realizzazione/collaudo

- requisiti procurement; as-built, manuali, certificati materiali quando necessari;
- FAT/SAT luci, reti, HVAC e dryer a carico di picco;
- tracciabilità simulazione ritiro/richiamo e classificazione specie;
- fail-safe locale in caso di mancata rete o ventilazione, allarmi sicurezza indipendenti da internet;
- registri di temperatura/UR/water activity calibrati e QA firmati;
- pulizia cross-species e segregazione lotti testate;
- procedure emergenze, esodo e soccorso verificati in modo documentale e pratico appropriato.

### G6 — Regime e reporting

- produzione reale, partner e kg venduti riconciliati;
- EBITDA positivo e cassa netta sostenibile con debito e scorte reali;
- report per SKU botanico, canale, lot batch e costo €/kg fresco/essiccato;
- procedura reclami, ritiri e incident response;
- refresh prezzi, tariffe, monitoraggi e compliance.

## 4. Sistema informazioni e audit

### 4.1 Schemi dati

```text
botanical_species(id, scientific_name, plant_part, cultivar, intended_use, legal_check_ref)
source_lot(id, supplier_id, field_or_room, harvest_date, gross_kg,
  chemotype, plant_protection_log_ref, QC_certificate_ref, released_state)
cultivation_batch(id, species_id, sow_or_cut_date, rack_id, recipe_version,
  area_m2, PPFD_log_ref, climate_log_ref, harvest_gross_kg, rejects_kg)
dryer_batch(id, input_lot_ids, species_id, input_kg, moisture_input_pct,
  dryer_id, recipe_revision, time_profile_ref, output_dry_kg,
  moisture_final_pct, aw_ref, quality_state)
packing_batch(id, dryer_batch_id, sku, pack_unit_kg, packed_kg,
  label_version, shelf_life_ref, dispatch_refs)
transaction(id, customer_id, lot_ids, delivered_kg, returned_kg,
  unit_price, currency, invoiced_at, collected_at)
reading(id, source_device_id, metric, value, unit, measured_at_utc,
  received_at_utc, quality, calibration_id)
```

Collegare un batch derivato a **tutti** i lotti input in proporzioni misurate, con prove di separazione/reconciliazione. No auto-correction nascosta sul peso.

### 4.2 Vincoli tecnici TDD

- Identità botanica e parte vegetale richieste per `QA_release`.
- `fresh_mass` input >= somma output grezzi destinati + perdite documentate.
- Rapporto essiccazione derivato da misure, non campo fissato a 5 in produzione.
- Eventi sensori con provenance, timestamp sorgente, qualità; mai creare valori sintetici per periodi offline.
- `STALE`, `OUT_OF_RANGE`, `UNCALIBRATED` visibili e collegati ad allarmi.
- `DRYER_OVERHEAT`, `VENTILATION_FAILURE`, `LEAK`, `RADON_THRESHOLD` (ove definito da tecnico competente) generano procedure safety locali; non affidarsi solo al software.
- Contabilità separata P01/P02/P03 e dati costo center con riconciliazione fattura/rack/servizio.
- Undo/replay idempotente e backup/readback dei report archiviati su infrastrutture autorizzate.

## 5. KPI e metriche

| KPI | Formula | Evidenza | Obiettivo preliminare |
|---|---|---|---|
| Ingresso raw annuo | kg freschi da coltura + terzi | bilancia, log fornitori | 30.764,8 kg [A] |
| Autoprodotto | kg interno / totale raw | peso lotto e raccolto | 9% circa [A] |
| Conversione drying | output secco / input fresco drying | bilancio batch | 20% prima scarto [A] |
| Vendibilità fresco | kg accettati / kg destinati a fresco | QA, bilancia | 90% [A] |
| Vendibilità essiccato | dry vendibile / dry prodotto | QA, umidità | 90% [A] |
| Prezzo fresco | fatture nette / kg accettati venduti | ERP | €14/kg [A] |
| Prezzo essiccato | fatture nette / kg secco netto | ERP | €55/kg [A] |
| Entrate per kg raw | ricavi / kg freschi grezzi | ERP + magazzino | €10,845/kg |
| Variabili per kg raw | totale costi variabili / kg raw | contabilità | €5,389/kg |
| EBITDA margin | EBITDA / vendite | contabilità | 5,95% [A] |
| Energia dryer | kWh dryer / kg acqua rimossa | submeter + weigh | misurare, non assumere |
| Energia LED | kWh LED / kg indoor | contatore + campioni | misurare |
| Acqua specifica | L totali / kg vendibili | flussometro | misurare |
| Incassi e cassa | incassi - esborsi effettivi | banca + scadenziario | riserva non negativa |
| Qualità lotto | lotti compliant / lotti processati | QA+laboratorio | 100% dei lotti rilasciati conformi |
| Traceability | lotti con back-/forward trace completo | registro incidenti | 100% |

Il KPI di origine **autoprodotto** del 9% segnala la dipendenza da terzi; il responsabile finanza deve valutare anche possibili limiti di prevalenza agricola.

## 6. Risk register e test negativi

| Test di incidente | Esito richiesto |
|---|---|
| lotto commerciale botanicamente non identificato | blocco QC e spedizione |
| supply contract 28t fallisce | downgrade ricavi, capacità e piano procurement, blocco nuovo CAPEX |
| dryer non raggiunge `aw`/umidità per buyer | fermo release, non vendita come compliant |
| guasto sensore UR | dato STALE, allarme, prova manuale documentata |
| segnalazione muffe/infestanti | quarantena e valutazione lotto |
| mancato radon eseguibile | NO-GO all'accesso produttivo sotterraneo |
| sovrapposizione aria P01/P02/P03 non autorizzata | blocco commissioning |
| fattura CAPEX imputata due volte | blocco rendicontazione e allarme amministrativo |
| scenario prezzo dry da 55 a 42 | ripetere EBITDA, freeze scale se perdita |
| rientro capitale ipogeo non sostenibile | NO-GO nuovo scavo e confronto esterno |
| media €/kg alta ma un prodotto perde | controllo contribution margin SKU, stop linea |

## 7. Sequenza milestone

- **M0 (0–2 mesi):** verifica società, scelta siti, raccolta disponibilità di terzi, schema catalogo, prove di mercato.
- **M1 (2–4 mesi):** lotti botanici pilota, umidità/essiccazione, costi reali e buyer acceptance.
- **M2 (4–7 mesi):** verifica ipogeo ed alternativa fuori terra, dimensionamento dryer picchi, offerte e copertura cassa.
- **M3 (7–10 mesi):** pratica bandi, autorizzazioni e struttura contabile, finanziamento confermato.
- **M4 (10–16 mesi):** realizzazione **solo se G0–G4 passati**, installazione e collaudo.
- **M5 (16–24 mesi):** produzione e vendite con registri reali, tuning.
- **M6 (24–36 mesi):** consolidamento margini e passaggio a capacità validata.

Tempistiche puramente descrittive, non impegni e non sincronizzate con avvisi finanziamenti.

## 8. Stato ad oggi

| Deliverable | Stato |
|---|---|
| dossier preliminare P03 in repo | COMPLETATO |
| livello fisico costruito | NON REALIZZATO |
| immobili disponibili e rilievi | NON ACCERTATI |
| lotti di prova e biomassa | NON PRODOTTI |
| accordi esterni 28t | NON ACQUISITI |
| buyer e contratti vendita | NON ACQUISITI |
| conformità normativa prodotto verificata | NON ACQUISITA |
| qualificazione beneficiario e bando | NON ACCERTATA |
| preventivi, autorizzazioni e collaudi | NON ESEGUITI |
| P&L / cashflow bancabile | NON COMPLETATI |
| grant, credito o garanzia concessi | NON VERIFICATI |

**Nessun gate G0–G6 superato per effetto della sola pubblicazione GitHub.**
