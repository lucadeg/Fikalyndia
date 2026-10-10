# IPOGEO-P02 — Progetto preliminare impianti, vertical farming e opzione ipogea

**Stato:** concept ingegneristico non esecutivo, nessun locale rilevato; 10/10/2026.  
**Obiettivo:** rendere falsificabile e verificabile il business case del piano industriale.

## 1. Basis of Design (BOD) [A]

| Parametro | Valore di progetto | Fattore da verificare |
|---|---:|---|
| Edificio necessario | 250 m² lordi utili ipotizzati | quote, murature, vie fuga, accessi |
| Impronta produttiva rack | 100 m² netti | passaggi, numero rack, moduli commerciali |
| Livelli LED | 4 | altezze libere, manutenzione, portate, vie di accesso |
| Superficie attiva illuminata | 400 m² nominali | ingombri e superfici davvero coltivabili |
| Cicli medi equivalenti | 24/anno | tempi di sanificazione e mix specie |
| Utilizzazione produttiva | 85% | occupazione per varietà, stagionalità |
| Area vassoio | 0,125 m² [A] | formato reale e volume drenaggi |
| Posizioni teoriche | 3.200 | densità rack e ventilazione |
| Posizioni usate per anno | 65.280 | sovrapposizione dei cicli |
| Resa gross | 1,30 kg/m²/ciclo [A] | prove sperimentali varietali |
| Vendibilità | 90% del raccolto [A] | rifili, scarti, qualità e resi |
| Vendite modello | 9.500 kg/anno | domanda commerciale e minimi consegna |

**Requisito prima di qualsiasi preventivo definitivo:** schema CAD con ingombro modulo rack, larghezza passaggi, altezza utile per livello, zona di raccolta e area tecnica reale. 100 m² di impronta rack all'interno di una sala di 100 m² potrebbero escludere tutti i corridoi: **il layout indicativo del piano industriale non è ancora fisicamente verificato**. Se lo spazio dei corridoi sottrae area, correggere immediatamente il business case, non forzare il dato.

## 2. Zoning igienico e movimentazione

Percorso desiderato: **ingresso semi e substrati → magazzino → preparazione/semina → germinazione → crescita → raccolta → raffreddamento/packing → uscita spedizioni**.

Selezionare separazione fisica o procedurale appropriata tra carrelli sporchi, pulizia, vassoi con substrati esausti e prodotto reciso. Lavanderia/secco, lavamani, dispositivi per igiene persone, sterilizzazione attrezzi dove applicabile, quarantena materiale sospetto. Drenaggio pavimenti e acque secondo permessi.

**Esclusioni:** nessuna attività di trasformazione complessa, essiccazione o vendita di sprouts interi è inclusa nell'impianto base. Nuovi processi richiedono uno studio HACCP specifico, una linea di costo, e verifica sanitaria.

## 3. Illuminazione LED — dimensionamento analitico

### 3.1 Parametri fisici di base [A]

- PPFD di studio alla chioma = **200 µmol m⁻² s⁻¹**;
- fotoperiodo = **16 h/giorno**;
- DLI = `PPFD×photoperiod_seconds/1e6` = **11,52 mol m⁻² giorno⁻¹**;
- efficacia di sistema LED = **2,8 µmol/J**;
- superficie illuminata = **400 m²**;
- potenza ottica-elettrica nominale stimata = `200×400/2.8 = 28.571 W` ≈ **28,6 kW**;
- energia LED teorica annua se **tutti** i livelli fossero illuminati 16 h ogni giorno = `28,571×16×365 = 166.857 kWh/anno`;
- a €0,20/kWh energia attiva omnicomprensiva modellata, sola luce ≈ **€33.371/anno**.

Calcolo idealizzato: efficienza reale di lampade/driver, deprezzamento, uniformità, calibrazione, differenze specie, fotoperiodi stagionali, tariffa reale e uso di rack vuoti cambiano i risultati. Per esempio, l'85% di area occupata **non significa automaticamente** 15% di kWh risparmiati se illuminazione/circolazione non sono zonizzate.

**Alcune varietà necessitano DLI diversi dal parametro 11,52; non acquistare lampade soltanto sulla base di questo esempio.** Occorrono mappa PPFD con lux/quantum sensor idoneo, prova agli angoli dei rack, dissipazione termica e programma di ricette per varietà.

### 3.2 Interfaccia elettrica

- Alimentazione dimensionata sulla contemporaneità LED + ventilazione + HVAC + refrigerazione + pompe + movimentazione + sicurezza.
- Picco totale, spunto, armoniche, fattore potenza, selettività, protezioni da umidità e incendio da progettare da elettricista abilitato.
- Monitoraggio energia per circuito LED/HVAC/freddo e contatore generale.
- Protezione differenziale, terra, quadri protetti, gestione acqua e manutenzione.
- Sistema di allarme, illuminazione emergenza, accessi sicuri e backup energia per funzioni vitali; non assumere che una UPS domestica possa reggere l'HVAC completo.

## 4. HVAC, deumidificazione e acqua

### 4.1 Carichi termoigrometrici da calcolare

1. Calore LED nominale dissipato nell'ambiente e fuoriuscita eventuale.
2. Calore metabolico/transpirazione piantine, acqua evaporata dal substrato e pulizie.
3. Aria esterna per igiene/operazioni, infiltrazioni e aria di rinnovo.
4. Scambi con involucro, zone confinanti e terreno per opzione ipogea.
5. Carico frigorifero estivo Salento e carico invernale, con margini ambientali.
6. Raffreddamento seme/prodotto e cella con cicli ripetuti di carico.
7. Condensa, filtrazione, pressioni, contaminazione, umidità sulla chioma e in superficie.

**Il costo annuo €55.000 in energia+acqua del P&L è una stima aggregata [A].** Nella baseline il solo LED teorico può costare ~€33.371 lasciando ~€21.629 al clima/acqua/altri servizi: la compatibilità deve essere dimostrata con simulazione energetica, prezzi e misure. Se insufficiente, aggiornare costi unitari prima della richiesta di finanziamento.

### 4.2 Idrico

Sorgente idrica conforme e campionamento chimico-microbiologico; filtrazione/trattamento se richiesto. Valutare rete o ricircolo senza assumere che ogni sistema chiuso sia sicuro. Dosaggio nutrizionale solo dove necessario e controllato, tracciamento di EC/pH e residui. Materiali in contatto con acqua e prodotto da validare.

**Acqua di condensa HVAC:** non è automaticamente idonea ad irrigazione alimentare; eventuale recupero richiede trattamento, monitoraggio e autorizzazioni. Scarichi e drenaggi non vanno immessi nel sottosuolo senza idoneo inquadramento.

## 5. Opzione IPOGEO: confronto A/B/C

| Criterio | A — edificio agricolo riqualificato | B — sotterraneo preesistente | C — scavo nuovo |
|---|---|---|---|
| CAPEX base €300k | Solo A, stimato | NON applicabile senza computo B | NON applicabile |
| Inerzia termica | dipende isolamento | potenzialmente utile | potenzialmente utile |
| Ricambio e qualità aria | progettazione ordinaria HVAC | rischio radon/CO₂/umidità intensificato | idem più rischi strutturali |
| Sicurezza accessi e soccorso | da validare | complessità elevata | complessità elevata |
| Infiltrazioni e drenaggi | variabile | criticità maggiori | criticità geotecniche |
| Disponibilità luce naturale | non necessaria in LED farm | assente, non elimina costo LED | assente |
| Procedura urbanistica | da accertare | complessa, uso locale da verificare | potenzialmente molto complessa |
| Impatto sul progetto | ipotesi preferenziale di studio | decisione dopo misure/preventivi | fuori perimetro P02 v1 |

### 5.1 Gate per luogo sotterraneo [G]

**Nessuna autorizzazione a eseguire lavori o a impegnare acquisti prima di:**
1. Titolo di proprietà/disponibilità, destinazione, pratiche SUAP, eventuali vincoli geologici/ambientali/paesaggistici.
2. Rilievo geologico-strutturale, portanza, cavità, criticità statiche e vulnerabilità ad allagamento.
3. Verifica esposizione a radon secondo **D.Lgs. 101/2020** e successive modifiche, con esperto e misurazioni pertinenti; risposta mitigativa e monitoraggio dove necessari.
4. Progetto di ventilazione delle aree occupate che gestisca CO₂, emergenze, aria respirabile, agenti biologici e contaminazione.
5. Vie di esodo, antincendio, illuminazione di emergenza, accessibilità e soccorso, condizioni di lavoro in ambienti sotterranei secondo **D.Lgs. 81/2008**.
6. Impermeabilizzazione, drenaggio e continuità termica compatibili con superfici lavabili, acqua di irrigazione e lavaggi.
7. Simulazione termotecnica annuale A e B con scenari calore del LED e carichi di deumidificazione.
8. CAPEX B completo (adeguamento sicurezza compreso), OPEX B, fermate prevedibili, assicurazione e rischio residuo.
9. Confronto NPV/TCO almeno 10 anni con tassi e rischi esplicitati; **NO-GO** se sicurezza o autorizzazione non dimostrate, anche in caso di risparmio energetico teorico.

**Errore da evitare:** dire “sotto terra è fresco, dunque consuma meno” senza bilancio di calore, ventilazione e umidità; l'ambiente interrato può ridurre un carico ma aumentare gli altri.

## 6. Automazione e tracciabilità

### 6.1 Minimi per zona di coltivazione

- Sensori aria temperatura/UR, CO₂ ove richiesta da sicurezza/ricetta, controlli fan/valvole/rack.
- PPFD su campionatura, tempo lampada per lotto e livello, corrente/consumo LED.
- Contatori elettrici per circuiti, contatore acqua, eventuale pH/EC/temperatura acqua.
- Allarme perdite, temperatura celle, porte e anomalie ventilazione.
- Stato `connected / stale / degraded / error` per ogni origine dato; timestamp misurato e ricevuto.
- Registro calibrazioni, soglie, anomalie, manutenzioni, credenziali e backup immutabile o verificabile.
- Nessuna telemetria o raccolto fittizio; in assenza di dati reali segnalare `NOT_MEASURED`.

### 6.2 Schema dati raccomandato

```text
sensor_reading(sensor_id, zone_id, timestamp_utc, received_at_utc,
  metric, value, unit, quality, source, calibration_id, request_id)
crop_lot(crop_lot_id, species, variety, seed_lot, media_lot, tray_ids,
  sowing_date, rack_id, level_id, recipe_version, QC_state)
harvest(crop_lot_id, harvested_at, gross_kg, saleable_kg, rejected_kg,
  reason_codes, operator_id, pack_lot_id)
shipment(pack_lot_id, customer_id, invoice_ref, dispatch_temp_log,
  delivery_timestamp, returns_kg, rejection_reason)
```

Firma/autorizzazione dell'operatore per cambiare valori critici; separare setpoint e misura; versionare ricette, conservare i dati grezzi.

## 7. Prove commissioning e criteri SAT

- **Sicurezza edificio**: nessuna non conformità critica strutturale, esodo, radon e accesso.
- **LED**: potenza, uniformità PPFD/DLI e derating verificati a quote minime/medie/massime.
- **Clima**: prove estive/invernali e a carico nominale, mantenimento condizioni in tutti i livelli rack.
- **Condensa**: assenza di ristagni in condizioni critiche, vie di drenaggio testate.
- **Acqua**: pH/EC/portate e qualità idonea al protocollo; fail-closed in caso di contaminazione.
- **Contatori**: riconciliazione dei circuiti con energia totale entro tolleranze stabilite.
- **Sensori**: taratura, time sync, scarto dati fuori range, stale alarms e rilevazione perdita rete.
- **Cold chain**: hold test con carico, apertura porte e registrazione; prova procedure failure.
- **Tracciabilità**: simulazione reale recall a partire da un seme e da una confezione.
- **Turnover**: tempo e consumi sanificazione/semine per lotto, compreso il lavoro reale.
- **KPI**: un intero ciclo ripetuto con impianto e strumenti reali, soglie accettazione concordate e data logger conservati.

Tutte le verifiche sono **NON ESEGUITE**. Senza documento di collaudo e dati misurati, la struttura non è `PRODUCTION_READY`.

## 8. Conseguenze CAPEX

Nessuno dei costi ulteriori necessari a un sito ipogeo B o C è incorporato nella stima €300k. Applicare un **change control**: ogni misura o requisito tecnico che genera costo varia un budget versionato, con revisione ricavi/cassa/finanziabilità. Se il modello perde sostenibilità, impedire l'avvio di nuovo CAPEX.
