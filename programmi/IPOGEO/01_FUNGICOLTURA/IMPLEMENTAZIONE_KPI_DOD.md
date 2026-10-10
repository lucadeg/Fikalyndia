# IPOGEO-P01 — Piano di implementazione, KPI e Definition of Done

**Versione:** 1.0 • **Data:** 10 ottobre 2026 • **Stato:** piano operativo non ancora avviato  
**Responsabilità:** assegnazioni per ruolo, non persone nominate; nessuna attività tecnica dichiarata eseguita.

## 1. Registro workstream

| ID | Workstream | Output obbligatorio | Gate |
|---|---|---|---|
| WS01 | Fattibilità sito | proprietà, rilievi, indagini strutturali e sottosuolo, idoneità uso | G0 |
| WS02 | Biologia | ricette, protocollo lotto, dati resa e contaminazione | G1 |
| WS03 | Go-to-market | prove cliente, prezzi netti, preordini/LOI | G2 |
| WS04 | Impianti | P&ID, layout, carichi HVAC e condizioni operative | G0/G5 |
| WS05 | Sicurezza/compliance | valutazione radon, antincendio, esodo, HACCP, autorizzazioni | G0/G5 |
| WS06 | Economia/finanza | computo, offerte, piano economico mensile, cash-flow e DSCR | G3 |
| WS07 | Incentivi agricoli | beneficiario, requisiti, documentazione domanda e cumulo | G4 |
| WS08 | Appalti/collaudo | requisiti contrattuali e protocolli FAT/SAT | G5 |
| WS09 | Data/IoT/QA | acquisizione telemetria reale e allarmi affidabili | G5/G6 |
| WS10 | Circolarità/R&D | studio idoneità residui e trattamenti autorizzabili | dopo G1 |

## 2. Scelta sito — check e punteggio comparativo

Comparare almeno **due alternative concrete** (fuori terra A e ipogea B), evitando di assumere che il locale sotterraneo sia automaticamente più economico.

Scheda per ogni immobile:
- identificazione catastale, superficie utile/lorda, altezza, accessi, vincoli e titolo di disponibilità;
- stato strutturale, drenaggi, impermeabilizzazione, rischio allagamento, qualità dell'aria, radon;
- accesso merci e mezzi, ingressi separati sporco/pulito, allacci energetici, potenza elettrica, acqua potabile e scarichi;
- compatibilità con destinazione agricola, limiti locali e fabbisogno spazi tecnici;
- costo energia su profilo termico stagionale misurato/simulato e costi di manutenzione;
- opere necessarie per antincendio, sicurezza, accessibilità e vie d'esodo;
- totale costi investimento e 10 anni di esercizio secondo scenari stress.

**DoD WS01:** schede immobili firmate da tecnico abilitato, stima investimenti A/B, matrice rischi e parere d'idoneità; se un requisito di sicurezza resta irrisolto → **NO GO**.

## 3. Protocolli pilota biologici (TDD agronomico)

Ogni specie/ceppo è gestito separatamente:
1. Selezionare un fornitore spawn e almeno due lotti indipendenti per ciascuna specie prioritaria.
2. Registrare peso umido e secco dei substrati campione, ricetta, trattamento termico, inoculo e umidità.
3. Definire durata incubazione/fruttificazione per lotto, posizione rack, CO₂/temperatura/umidità, acqua, potenza assorbita.
4. Pesare ogni raccolto e scarto, qualità, eventuali contaminazioni, date di vendita e tempo di conservazione.
5. Documentare BE su substrato secco e resa commerciale su substrato umido come KPI **distinti**.
6. Eseguire confronti tra ceppi e ricette con campionamento sufficiente a stimare dispersione, non sola media.
7. Rifare il modello flussi settimanali e volumi rack con i cicli misurati.

**DoD WS02:** dataset lotto-per-lotto completo, schema sperimentale, media e dispersione delle rese, tassi scarto, costi/kg e tempo per fase; una simulazione senza dati biologici non supera il gate.

## 4. Requisiti funzionali automazione e dati

### 4.1 Sensori minimi per camera

- Temperatura aria con range e calibrazione dichiarati; sonde di verifica indipendenti.
- Umidità relativa e gestione della condensa.
- CO₂ con soglie d'allarme per qualità produzione e per sicurezza dei lavoratori, secondo analisi rischio.
- Stato ventilatori, serrande, umidificatori, raffreddamento, deumidificazione.
- Assorbimento elettrico/consumo cumulato, presenza rete e allarmi.
- Eventuali pressione differenziale, qualità acqua e detection perdite/ristagni secondo risk assessment.
- Nessuna connessione cloud obbligatoria per funzioni di sicurezza critica.

### 4.2 Schema dati per ogni misura

`sample_id, sensor_id, chamber_id, measurement, unit, measured_at_utc, received_at_utc, value, quality, calibration_id, source, status`

`quality` distingue valid, uncalibrated, stale, out_of_range, missing; `source` conserva l'identità del dispositivo. In caso di sensore offline non si inventano letture né si riempiono buchi silenziosamente.

### 4.3 Lot traceability

`lot_id, species, strain, spawn_supplier, spawn_batch, substrate_recipe, substrate_batch, initial_mass_wet, dry_matter_fraction, inoculated_at, incubator_room, fruiting_room, harvest_mass_gross, harvest_mass_sellable, rejects, client_batches, recalled_at`

Un lotto non conforme entra in quarantena o viene scartato; la chiusura richiede evidenza firmata.

### 4.4 Test di accettazione

| Test | Expected |
|---|---|
| Sensore perde connettività | dashboard mostra qualità STALE; operatore allertato, nessuna interpolazione spacciata per reale |
| CO₂ oltre soglia definita nel piano sicurezza | allarme e sequenza fail-safe verificata in commissioning |
| Manomissione timestamp | campione respinto o marcato invalid |
| Interruzione elettrica | piano continuità sicurezza eseguito, protezione operatori e registri |
| Mancanza di audit calibrazione | dato non idoneo a chiudere DoD scientifico |
| Lotto con contaminazione documentata | blocco raccolta commercializzabile e tracciamento causa |
| Escursione termica cella frigorifera | evento registrato e decisione QA, non vendita silente |
| Simulazione richiamo cliente | completa identificazione fornitori e destinatari per lotto |
| Perdita cloud/remoto | controllo locale e sicurezza operativi |
| Rete ripristinata | sincronizzazione idempotente e senza duplicati di eventi |

**DoD WS09:** test automatici/sistemi e prove FAT/SAT documentate, allarmi fisici collaudati, controlli accesso e backup, registrazioni complete per almeno un ciclo biologico reale.

## 5. Dimensionamento impiantistico — controlli quantitativi

Per la capacità [A] 300.000 kg/anno substrato e 60.000 kg/anno vendibili:
- carico settimanale nominale = 300000/52 ≈ 5.769 kg substrato;
- dimensionare lotti sovrapposti in incubazione e fruttificazione per ogni specie, giorno di ingresso/uscita e ciclo reale;
- definire rack utili, peso per livello, accessi, portata pavimento, altezze, capacità porta/carrello;
- ricavare CO₂ e calore di respirazione, scambio termico struttura e reintegro aria in fase critica;
- dimensionare evaporazione/umidificazione, condensa, acqua processo e scarichi;
- sviluppare BOP (balance of plant): vapore/calore, sterilizzazione, refrigerazione, quadri elettrici, allarmi e manutenzione;
- verificare picchi di raccolta, kg/ora addetto e capacità celle frigo;
- stimare vettori energetici e costi annuali in almeno 3 condizioni climatiche/di carico.

**DoD WS04:** memoria di calcolo firmata, schema impianti, piano quote, potenze, consumi, portate e tolleranze; prova che il layout proposto sostiene davvero 60 t/anno, altrimenti rimodulare la produzione e il P&L.

## 6. Finanza — test di sostenibilità e fabbisogno

Implementare workbook economico mensile con separazione:
- CAPEX per cespite e categoria ammissibile;
- scadenzario pagamenti e rendicontazione contributi;
- 4 canali vendita e 4 specie con prezzo netto, resi e incassi;
- 6 categorie di costo variabile e 4 categorie di costi fissi;
- retribuzioni lorde, contributi e sostituzioni;
- ammortamenti, imposte, interessi, rate e interventi di manutenzione capitalizzabili;
- IVA pagata e recuperata, scorte, crediti/debiti commerciali;
- cash minimum e linee ponte, DSCR, VAN/TIR e stress test.

**Scenari obbligatori:** ricavi −20%; volume −25%; energia +50%; margine prodotto premium −30%; contributo azzerato; contributo differito 12 mesi; capacità impianto −25%; chiusura temporanea camera; aumento CAPEX ipogeo +30%.

**DoD WS06:** workbook verificato con bilancio e flussi riconciliati, stress negativo esplicitato, copertura finanziaria documentata, risultati non dipendenti da sovvenzioni non concesse.

## 7. HACCP, conformità, sicurezza

Documento specifico dei pericoli e misure di controllo:
- igiene accettazione materie prime, acqua, locali e operatori;
- trattamento termico documentato di substrati e prevenzione ricontaminazione;
- gestione infestanti, bioaerosol, spore, reagenti e rifiuti;
- controllo del freddo, etichettatura, shelf-life, ritiro e richiamo;
- sicurezza del lavoro, rischi biologici/chimici/macchine;
- in ipogeo, radon, rischio anossia/CO₂, accesso in emergenza, radiazione naturale, evacuazione, infiltrazioni;
- autorizzazioni e impianti antincendio secondo valutazioni dei professionisti competenti;
- gestione dei residui e loro effettiva qualificazione.

**DoD WS05:** valutazioni e pratiche sottoscritte dai soggetti responsabili, autorizzazioni acquisite dove richieste; nessun “conforme” dichiarato senza documentazione.

## 8. Procurements e contratti

Ogni fornitura principale richiede:
- requisiti tecnici misurabili (capacità, tolleranze, consumi, materiali);
- prezzo, IVA, trasporto, installazione, tempi, garanzie e ricambi;
- criteri accettazione FAT/SAT e penali ove negoziate;
- distinta delle esclusioni e delle opere a carico del committente;
- clausole su sicurezza, fornitura di manuali e formazione;
- compatibilità con prezziari/massimali, tracciabilità e rendicontazione.

**DoD WS08:** confronto documentato preventivi, verbali collaudo, manuali, garanzie, as-built, registrazione matricole e piano manutenzione.

## 9. KPI — definizioni operative

| KPI | Calcolo | Fonte richiesta | Target preliminare |
|---|---|---|---|
| Tonnellate vendibili | somma kg per lotto accettato | pesatura e QA | 60 t/anno a regime |
| Resa netta | kg funghi commercializzabili / kg substrato umido | bilancia, registro substrati | ≥0,20 aggregato [A] |
| BE biologica | kg fungo fresco / kg sostanza secca substrato | analisi secco, raccolto | da tarare per specie |
| Contaminazione | lotti o kg esclusi per contaminazione / lotti o kg avviati | registro non conformità | soglia da pilota |
| Costo variabile unitario | costi variabili tracciati / kg venduto | contabilità, ERP | ≤€2,60/kg base |
| Prezzo netto | ricavo riconosciuto, netto sconti/resi / kg fatturati | fatture, resi | ≥€6/kg base |
| EBITDA | ricavi meno OPEX operativi | contabilità | ≥15% su ricavi base |
| Energia specifica | kWh misurati / kg vendibile | contatori reali | target dal pilota |
| Acqua specifica | litri consumati / kg vendibile | misuratore | target dal pilota |
| In-stock delivery | ordini evasi puntuali/completi / ordini confermati | ERP clienti | target da SLA |
| Provenance telemetria | campioni validi/calibrati / campioni ricevuti | gateway/audit | 100% dichiarazione qualità |
| Tracciabilità | lotti con input-processo-output-clienti / tot lotti | sistema lotti | 100% |
| Cassa | liquidità disponibile meno impegni esigibili | banca e scadenzario | sempre ≥ riserva definita |

## 10. Risk register e trigger

| Rischio | Trigger | Owner previsto | Azione |
|---|---|---|---|
| Blocco per radon o allagamento | non conformità misurata nel sito | ingegnere/sicurezza | NO-GO sito |
| Resa scarsa | lotto pilota sotto soglia economica | responsabile produzione | rivedere ricetta/prezzi/volumi |
| Spese non finanziabili | parere avviso negativo | consulente bandi | rivedere CAPEX o finanziamenti |
| Mercato non confermato | LOI insufficienti | commerciale | ridurre moduli e ordini spawn |
| EBITDA negativo | prezzo netto o costo fuori range | CFO | piano mitigazione, freeze espansione |
| Dati sensori non affidabili | stale/unverified | tecnico automazione | controllo manuale, intervento |
| Mancata rendicontazione | documenti spesa incongruenti | amministrazione | blocco ordini e correzioni |

## 11. Stato attuale della roadmap

Tutti i workstream risultano **NON AVVIATI** dal punto di vista esecutivo; è stata completata esclusivamente la creazione del dossier documentale. Nessun test di laboratorio, sopralluogo, colloquio cliente, acquisto, domanda di sostegno o rilascio di autorizzazione è stato effettuato attraverso questo branch.

**Definition of Done complessiva IPOGEO-P01:** il progetto potrà essere definito pronto per investimento soltanto quando G0–G4 sono documentati, con G5 prima dell'avvio fisico e G6 prima della dichiarazione di regime.
