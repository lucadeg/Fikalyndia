# IQBRICK — Work Breakdown Structure (WBS) degli assemblaggi IQube / Fikalyndia
**Scopo:** fare una scomposizione tecnologica top-down. I part numbers iniziali non sono una BOM completa di acquisto: mancano CAD esecutivi, marchi/macchine scelti, carichi e specifiche reali. Ogni voce deve essere espansa fino alla singola vite, guarnizione, cavo e ancoraggio SOLO a valle di URS e procurement.

## WBS 00 — Core platform e interfacce
- 00.01 Griglia P25: datum, giochi, gauge, asole, marcatura revisione (IQB-GEN-001/002/003).
- 00.02 Backbone: profili standard, raccordi, fissaggi, cerniere, mezzi di ancoraggio e proof-load (H/X).
- 00.03 Printed skins: gusci, pannelli, guide, accessi non safety (P).
- 00.04 Kit di montaggio: QR, istruzioni sequenziali, part marking, revision control, fasteners qualification.
- 00.05 Shop traveler: filamento/lotto, macchina, parametrizzazione e analisi difetti.

## WBS 10 — Container/struttura fuori terra
**10.00 Struttura primaria (X/H)**: traverse, colonne, telai porte, fondazioni/ancoraggi, controventi, giunti acciaio-alluminio, resistenza vento e sisma da ingegnerizzare; mai solo brick plastici.
**10.10 Facciate removibili (H/P)**: subpanel portati su frame, bordi, clip, locator, giunto per dilatazione, elementi di tenuta verificati, copriprofili, drip edge e cornici finestra; evitare pareti con troppi giunti inutili.
**10.20 Pavimento e copertura (H/X)**: pannello idoneo per carico, isolamento, barriera vapore, drenaggio, sigillatura verificata; un pannello stampato può essere un guscio/rivestimento, non la soletta tecnica da certificare.
**10.30 Impianti a servizio (P/H/X)**: portacavi, clips e etichette P; canaline fire-rated H/X; quadri e protezioni X.
**10.40 Montaggio (H/X)**: piastre di fissaggio, bulloneria con specifiche, serraggio, controllo carichi, test trasporto; installazione per kit.

## WBS 20 — Spazio ipogeo modulare
**20.00 Opere di sostegno (X)**: diaframmi, pareti controterra, soletta sotto terreno vegetale, radon barrier, impermeabilizzazione, geotecnica, sistema sismico, esodo, pompaggio e antincendio sono opere civili con progettazione autonoma.
**20.10 Fit-out reversibile (P/H)**: controsoffitti non critical, rivestimenti non fire-rated, colonna utensili, portaetichette, protezioni cavi e sensori, staffe con ancoraggi progettati.
**20.20 Reti sotterranee (P/H/X)**: separazione drenaggi, pressioni, materiali idrici e fognari idonei; P solo marcatori/supporti non pressurizzati.
**20.30 Rischi specifici**: non programmare stoccaggio o sala robotica fino a verifica radon, esodo, idrologia, accessi e oneri HVAC.

## WBS 30 — Irrigazione e agritech Opuntia
**30.00 Irrigazione (X)**: tubi, linee in pressione, raccordi e pompe certificati per servizio; misura e perdite.
**30.10 Montaggio P:** IQB-AGR-001/002/003 per sensori, clip, guida non pressure, etichettatura filare.
**30.20 Piccoli attrezzi H:** impugnature, cover, supporti sensori e accessori di raccolta solo dopo valutazione ergonomica e contatto frutto.
**30.30 Opuntia:** compatibilità con spine e glochidi, pulibilità, ingombri agronomici e non danneggiamento pianta.
**30.40 Percorsi/staccionate:** ancoraggi e rete strutturali conformi; accessori IQB-FEN-001/002 non di contenimento.

## WBS 40 — Processing alimentare
**40.00 Macchine certificate X:** lavatrice, selezionatrice, depolpatrice, vasche inox, pastorizzatore, dosatrice, nastri a contatto food.
**40.10 Enclosures P/H:** carter non safety, cover a bassa esposizione, targhe, passacavi, supporti QR; accesso per sanificazione.
**40.20 Parti bagnate X:** tenute, pompe, raccordi, serbatoi, tubazioni e superfici prodotto: oggetti certificati MOCA e compatibili con pulizia.
**40.30 Celle frigo X/H:** frigoriferi, guarnizioni idonee, panelli isolati, porte e sistemi di allarme; P solo per accessori fuori contatto/celle sicure.
**40.40 Reparti QC:** supporti campioni e strumenti; non sostituire strumenti tarati con stampe.
**40.50 Ricambi:** identificare pezzi pronti da stampare solo dopo verifica equivalenza ricambio OEM, rischio e garanzia.

## WBS 50 — WaterHub
**50.00 Trattamento X:** membrane RO/UF, pompe, valvole, sonde, filtri, sanitizzazione e serbatoi idonei.
**50.10 Mounting H/P:** guide sensori, identificatori circuiti IQB-WAT-001, supporti IQB-WAT-002, staffe e carpenteria. Attacchi bagnati X.
**50.20 Distribuzione X:** pressione nominale, backflow, potabilità, pulibilità e conformità; non usare incastro stampato per giunto critico.
**50.30 Accumulo:** cisterne progetto dedicato e compatibilità con falda/ipogeo; nessun modulo «Lego» come vasca da 45 t.
**50.40 Recovery:** controllo flussi e qualità; eventuali cassette portasonde stampabili.

## WBS 60 — PowerHub
**60.00 Generazione X:** pannelli FV certificati, inverter, sistemi antincendio e accumuli, convertitori e protezioni.
**60.10 Supporti H/X:** staffe e sistemi di fissaggio FV dimensionati per vento, fatica e incendio; printed-only non sostituisce staffe portanti.
**60.20 Cablaggi:** cavi certificati, quadri e protezioni; P può fornire passacavi non safety e marker IQB-ENE-001/002.
**60.30 Termica:** tubi, scambiatori e circuiti idonei per calore/pressione, cover e guide stampate dove consentito.
**60.40 H2/biogas:** nessun componente P a tenuta gas o pressione; pericoloso e fuori perimetro MVP.

## WBS 70 — Magazzino / WMS / robot warehouse
**70.00 Racks X:** scaffalature e mensole portanti dimensionate/certificate; ancoraggi, controventi, protezioni anticollisione.
**70.10 Kit non strutturali P:** IQB-LOG-001/002/004, separatori, portetichette e coperchi, supporti RF non safety.
**70.20 AS/RS & AGV X/H:** carrelli, guide, riduttori, freni e safety certificati; custom shell printed in zone protette.
**70.30 Picking tools P/H:** supporti palmari, clip, piccole dime e gripper come prototipi solo dopo rischio.
**70.40 Transport packing:** nested bins, ridurre air shipment volume, test caduta e traceability.

## WBS 80 — Robot arms e tool end effectors
**80.00 Cinematica e carichi:** workspace, payload, momenti, ciclo, precisione, velocità, emergency stop, fail-safe.
**80.10 Actuation X:** servomotori, riduttori, freni, encoder, cuscinetti portanti, alberi.
**80.20 Link H:** estruso metallico o carbon tubing qualificato + cover P (IQB-ROB-001), costruito/assemblato su disegno verificato.
**80.30 EOAT H:** adattatori IQB-ROB-002, dita/gripper stampate candidate ma non abilitate a movimentare merci prima di prova di ritenzione, fatica e fail-safe.
**80.40 Cable management P:** IQB-ROB-005, guide anti-abrasione, distanze di curvatura e accessibilità.
**80.50 Safety X:** interblocchi, emergency stop, controllo robot certificato e verifica integratore; non stampare un componente che trattiene il carico sospeso come unico fissaggio.
**80.60 Special case ipogeo:** robot in spazio chiuso e per alimenti richiede valutazioni ulteriori, non ricoperte automaticamente da una singola norma.

## WBS 90 — Recinzioni e separazioni
**90.00 Perimetro e sicurezza X:** pali, fondazioni, rete, cancello, cerniere di contenimento e serrature con specifiche; verificare vento, intrusione, carichi d'uso.
**90.10 Cover e decori P:** copripali IQB-FEN-001, supporti cartellonistica IQB-FEN-002; stampa ASA come materiale candidato da qualificare.
**90.20 Pareti interne di separazione H:** pannelli removibili su telai verificati, non barriere anticaduta/evacuazione.
**90.30 Manutenzione:** sostituire solo cover senza smontare palo e rete, identificazione versione.

## WBS 100 — Nuove colture (bloccate fino a validazione del core Opuntia)
**100.00 Microgreens/idroponica:** cassette/rack non portanti e sensori in studio; nessun investimento se kWh/kg, acqua e margine netto non sono verificati.
**100.10 Coltivazioni indoor:** lampade e impianti elettrici certificati; supporti H; contenitori MOCA se applicabile.
**100.20 Spazi:** l'eventuale impianto ipogeo deve già essere legale e favorevole rispetto a serra e coltura outdoor, altrimenti NON costruire.
**100.30 Gate commerciale:** domanda pagante e capacità inutilizzata del campus core. Nessuna resa o ROI attribuiti d'ufficio.

## WBS 110 — Produzione additiva
**110.00 Stampanti:** FFF sperimentale, in seguito SLS/MJF o pellet large-format in outsourcing prima dell'acquisto.
**110.10 Materiali:** filamento o pellet tracciati per composizione, batch, umidità e condizioni di stoccaggio.
**110.20 Slicing:** rev e checksum dei modelli, setup controllato, orientamento controllato, coupon di ogni variante critica.
**110.30 Postprocess:** rimozione supporti, fori a misura, finitura, inserti e controllo.
**110.40 Qualifica:** CTQ, tolleranze, prove, no-go in caso di deviazione.
**110.50 Rework & circularity:** tag e flussi riciclo, analisi post-consumo, nessuna rivendicazione di totale riciclabilità senza audit.
**110.60 Service:** spare parts repository, field inspection/return log e recall.

## Clausola di completezza
Questa è una **WBS sistemistica di livello 2–4**. Non esiste base per produrre una distinta esplosa fino a "ogni vite" senza specifiche di ogni macchina/container, CAD originali e verifiche dei carichi. Il passaggio successivo è prendere ciascun componente reale installato o acquistato, importarne i disegni e costruirne una configurazione tecnica con distinta completa, senza alterare la safety del sistema originario.
