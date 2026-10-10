# IQBRICK ARM — Meccanica, materiali, manufacturing e montaggio
**Classificazione:** concept, non istruzioni per costruire o utilizzare un robot senza supervisione e certificazione tecnica.

## 1. Scelte di materiali
| Elemento | Materiale candidato | Tecnologia candidata | Limiti e prove richieste |
|---|---|---|---|
| Basamento e piastra appoggio | acciaio S235/S355 o Al 6082-T6 su progetto | CNC/saldatura qualificata | ribaltamento, bulloni, vibrazioni, corrosione |
| Braccio superiore | tubo/estruso 6082-T6 / 6061-T6 | estrusione + fresatura e giunti metallici | flessione, fatica, dinamica |
| Avanbraccio | Al 6082-T6 o composito dedicato | CNC/estrusione | rigidezza/peso, creep giunti |
| Modulo polso e supporto riduttore | alluminio lavorato | CNC | coassialità, cuscinetti e coppie |
| Alberi e perni caricati | acciaio con trattamento appropriato | tornitura CNC | torsione, usura, surface finish |
| Cuscinetti | acciaio bearing class commerciale | acquisto qualificato | vita a fatica, assiale/radiale e precarico |
| Riduttori | commerciali strain-wave/cycloidal/planetary | acquisto qualificato | backlash, coppia continuo/picco, efficienza, temperatura |
| Gusci/carene interni | PETG o PA12 | FFF/SLS | carico non critico, urto, temperature |
| Gusci outdoor | ASA stabilizzato | FFF | UV, anisotropia, emissioni, aging |
| Cover alta rigidità | PA-CF / PET-CF dopo prove | FFF | notch fatigue, layer adhesion, abrasione |
| Rivestimenti morbidi gripper | TPU idoneo a destinazione | FFF o stampaggio | presa, usura, igiene e pulibilità |
| Flangia toolchanger | alluminio/steel con chiave e battuta | CNC | taglio/vite, fatica, ripetibilità pose |
| Viti/dadi/spine | componenti di classe pertinente | acquisto qualificato | origine, locking, torque sheet per joint |
| Tubazione tool | PU/PA per fluidi approvati | OEM | rating, bend, leakage, contaminanti |
| Pannelli food-zone | superfici con requisiti igienici | OEM certificato | MOCA se contatto, sanitation e reazione al fuoco |

**Regola:** il composito stampato non è sostituto automatico dell'alluminio nei bracci caricati; né PA12, PETG o TPU stampati sono MOCA per definizione. Per componenti portanti, funzione e processo richiedono qualificazione e disegni approvati.

## 2. Scomposizione della joint cartridge
Per ogni asse J1–J6:
1. due metà di involucro accessorio facilmente rimovibili, più corpo strutturale lavorato;
2. riduttore con ingranaggi commerciali e housing di precisione;
3. rotore/stator motore BLDC industriale e harness di potenza;
4. encoder motore e sensore assoluto uscita lato carico;
5. cuscinetto portante e accoppiamento all'albero/telaio;
6. interfaccia connettori, guarnizioni, strain relief e fissaggi;
7. sensore temperatura e diagnostica, cover ispezione;
8. freno o contrappeso quando necessario per l'asse di gravità e funzione di sicurezza con progettazione separata.

Nessun housing stampato è trattato come cuscinetto portante senza proof-test. Ogni asse è un ricambio codificato, non un monolite sigillato.

## 3. BOM tecnica: passaggio da candidata ad approvata
La distinta [arm_candidates.csv](../bom/arm_candidates.csv) contiene 62 righe con selezione alternativa: VENDOR_DRIVE oppure CUSTOM_DRIVE, non entrambi. Per trasformarla in scheda di acquisto:
- selezionare vendor e codice esatto con datasheet/revisione;
- specificare ambiente, duty cycle, rigidezza, backlash, accuratezza e velocità;
- torque-speed curves for all joints, ratio & efficiency + service factors dinamici;
- costi unitari, tempistiche, ricambi e second source;
- dimensioni/massa realmente misurate con CAD e cavi;
- standard e test per safety device e tool changer;
- budget installato, tax/CE/conformità, commissioning e QA.
Una colonna vuota/TBD è un **blocco all'ordine**, non una stima implicita.

## 4. Condizioni di fabbricazione additiva
Scelta processo per ciascun lotto, temperatura camera, umidità filamento, stato essiccazione, supporti, orientazione, numero pareti, compensazione ritiro, postprocessing e tracciabilità. Ogni pezzo prodotto contiene part_id, rev, macchina, lotto, data, G-code hash, peso e controllo dimensionale.
- Stampabili in prima fase: gusci, coperture, guide cavi, adattatori sensori, etichette, dita gripper da banco.
- Ibridi: pinze con dita sostituibili e alloggi metallico, cerniere con perno metallico, profili Al con rivestimenti, supporti sensore con attacchi metallizzati.
- Esclusi: flange di trattenimento utensili in moto senza prova, alberi, riduttori, freni, motori, archi strutturali, basamenti, sicurezza.
Non fare affidamento su file STL come fonte unica: i CAD parametrici e i disegni 2D quotati/STEP saranno fonte revisionata da approvare.

## 5. Fabbricazione e montaggio nell'ordine corretto
1. Component selection, URS/fault analysis, CAD reale, planimetria e base fixing.
2. Prove su singola joint cartridge **non sospesa**, con torque test e protezione fisica.
3. Verifica di cuscinetti, tolleranze, gear fitting e posizione encoder; misura magneti e zero calibrazione.
4. Assembly J1–J3 su fixture, frenatura e prova statica, poi J4–J6 con mass loading progressivo.
5. Harness separati U/V/W, encoder, safety, tool, PE e tool pneumatics, bend cycle check, etichette individuali.
6. Control cabinet (PSU, protection, drive, safety PLC) costruito e cablato da qualificato, misure PE e isolamento idonee.
7. Avvio a potenza/corrente ridotta dentro ripari, test ogni drive senza moto a carico.
8. Zeroing, torque limit, tracking, watchdog, break-away test, perdita power e fallimento encoder.
9. Attacco TOOL-GRIP2 prototipo in cella, tool retention e perdita alimentazione.
10. FAT, safety validation, SAT e rilascio specifico su un use case di Fikalyndia.

**Istruzioni di installazione reali** e coppie di serraggio richiedono disegni e specifiche componenti. Non definire valori arbitrari di torque bolt, lunghezza viti, fori ISO, corrente drive o payload.

## 6. Manutenibilità e ricambi
- Esplosi assiemi per ogni cartridge e cover, senza bisogno di smontare tutto per cambiare encoder.
- QR seriale e revisione collegati a calibrazioni e ore ciclo.
- Cambi firmware, motor driver, gearbox, tool flange o cavi ricalibrano parametri prima di riarmare.
- Migliorare sostenibilità contabilizzando sostituzione del singolo guscio o dito senza sostituire l'intero braccio; misurare costo e riduzione rifiuti con LCA rispetto a ricambi commerciali.
- Magazzino ricambi per 2–3 componenti con maggior rischio di fermo calcolato da MTBF misurato; mai ipotizzare MTBF senza test.

## 7. Specifica ambientale per Fikalyndia
- Frutteto esterno: raggi UV, umidità, polvere, temperature, spine, insetti; priorità al box sensori stampato, non al robot antropomorfo outdoor, finché il ROI non viene verificato.
- Laboratorio alimentare: igiene/corrosione/sanificazione; preferire celle e robot già idonei all'uso food dove è necessario contatto.
- Magazzino: safety guarding, confezionati, sensoristica, scansione e tool grip come pilota.
- Ipogeo: suolo/falda/radon/infiltrazioni, sicurezza del sito e movimentazione; non introdurre robot prima che il sito sia autorizzato e funzionale.

## 8. Failure modes da registrare
RoR-01 braccio si affloscia: braking/counterbalance; RoR-02 tool distacca: mechanical retain; RoR-03 encoder disagrees: stop and locked fault; RoR-04 cable snag at wrist: cable management; RoR-05 overheating motor: thermal cut; RoR-06 water ingress: environmental enclosure; RoR-07 emergency access: safety function; RoR-08 printed cover fatigue: material qualification; RoR-09 food contamination: sanitize and materials; RoR-10 vendor discontinuation: second source/interface docs.
