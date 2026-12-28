# CRM lead FIKALYNDIA

Accesso privato: [CRM / Aziende](https://mini-pc1.tailae55c7.ts.net:10000/backend/customers/companies) (Tailscale e autenticazione staff).

## Schema operativo nativo

`lead-fields.json` registra le dieci definizioni native Open Mercato applicate al profilo azienda `customers:customer_company_profile`. Otto campi filtrabili e visibili; fonte documentale e pagina fonte restano consultabili nel profilo. Le selezioni territoriali e di categoria sono distinte e combinabili in AND. Ampliare le opzioni esistenti senza cancellare definizioni o valori storici quando si estende il territorio.

- `GET /api/entities/definitions.manage?entityId=customers%3Acustomer_company_profile`: readback scope; non sovrascrivere definizioni discordanti.
- `POST /api/entities/definitions.batch`: upsert additivo delle sole definizioni mancanti, previa verifica e gestione del version token quando applicabile.
- `POST /api/customers/companies`: usare il tenant e l'organizzazione autenticati, `lifecycleStage: lead`, campi `customFields`, recapiti aziendali solo se documentati. Identificativo fonte stabile (CUSR o dominio pubblico verificato); preflight di deduplicazione, ricevuta per ciascuna creazione e stop sulle risposte ambigue. Non ripetere una POST incerta senza readback.
- `GET /api/customers/companies?cf_fika_lead_category=...&cf_fika_province=...`: filtro composto, provato con controllo positivo e negativo sul record reale pilota.

## Dataset e governance

- 824 candidate da [registro Regione Campania, 30/09/2026](https://www.regione.campania.it/aree-tematiche/cultura-turismo/strutture-ricettive-locazioni-brevi/operatori-comunalisuap/elenco-strutture-ricettive-locazioni-turistiche-brevi), con codice regionale univoco. 6 ulteriori aziende da fonti aziendali ufficiali. Totale 830 anagrafiche confermate il 28/12/2026. Importazione: 829 creazioni nel lotto e un record pilota preesistente. Riconciliazione completa di tutti gli identificativi e campi verificati: 830 riconosciuti, 0 mancanti, 0 incongruenze.
- Nessun contatto, credenziale, dato personale o dataset operativo pubblicato nel repository. Record senza email/telefono rimangono prospect da qualificare; nessun consenso commerciale dedotto. Nessun invio di comunicazioni.
- Stato: 10 definizioni persistite, 8 filtrabili; filtro positivo/negativo PASS anche dopo il lotto. Browser reale: exit 0, pagina Aziende HTTP 200, colonne Categoria lead, Regione, Provincia, Comune e Qualificazione visibili; pannello Filtri avanzati aperto; zero pageerror.
- Distribuzione: Campania 824, Puglia 3, Sicilia 3. Con email: 6; con telefono: 4; con sito web: 29. Nessun dato di recapito inventato.
- Evidenza operativa: `IMPORT_PASS`, `CRM_FULL_EXIT=0` (PID 33944); `CRM_FINAL_RECONCILIATION_PASS`, `CRM_READBACK_EXIT=0`, `ERP_SMOKE_PASS`, `POST_IMPORT_HTTPS_EXIT=0` (PID 29684). Health HTTP 200; API CRM senza autenticazione 401; login nativo e API autenticata HTTP 200; cookie Secure/HttpOnly verificati; redirect anonimo al login. Il test di accesso non attesta la disponibilità continuativa né la connessione Tailscale dello smartphone.

## Collaudo esteso (28/12/2026)

- Matrice API in sola lettura (PID 22532): 33/33 PASS, 0 FAIL, exit 0. Nove categorie, tre regioni, dieci province, dieci combinazioni categoria/regione e un caso negativo. Verificati conteggio totale, paginazione, esatto insieme degli ID fonte e assenza di duplicati per ciascun filtro.
- Browser mobile (PID 19480): login e dashboard HTTP 200, nessun errore JavaScript, nessun overflow orizzontale, exit 0. Tre richieste GET interrotte con ERR_ABORTED (layout dashboard, stream eventi, navigazione admin); non classificate come risposte HTTP di errore.
- Sito pubblico (PID 26148): home, area riservata, contatti, prenotazioni e richiesta colture HTTP 200. I moduli pubblici rimangono generatori di bozze locali e non trasmettono al CRM; serve un canale di acquisizione separato, non l'esposizione del gestionale privato. Dati societari e recapiti ufficiali non verificati nelle note legali pubblicate.

## Estensione ristorazione premium (28/12/2026, in corso)

- Target: almeno 1.000 ristoranti distinti, con email aziendale pubblica e telefono. Quattro categorie native: Ristorante stellato, Ristorante gourmet, Ristorante fine dining, Ristorante premium. Le opzioni di filtro sono estese in modo additivo e con locking ottimistico; le definizioni ereditarie rimangono inalterate.
- Fonti: [Overture Maps Places, distribuzione 2026-12-16](https://stac.overturemaps.org/2026-12-16.0/places/place/collection.json), [licenze e attribuzione](https://docs.overturemaps.org/attribution/), [elenco Michelin Italia 2027](https://guide.michelin.com/it/it/notizia/michelin-guide-ceremony/tutte-le-stelle-della-guida-michelin-italia-2027), [comuni ISTAT](https://www.istat.it/storage/codici-unita-amministrative/Elenco-comuni-italiani.csv), siti ufficiali delle singole attività. Contatti estratti solo se pubblici; non attribuire stelle senza riscontro ufficiale o auto-dichiarazione esplicita, qualificare separatamente il posizionamento gourmet/fine dining/degustazione.
- Risultato dell'estrazione: 77.543 schede italiane con entrambi i tipi di recapito; 40.519 idonee per geografia, stato, confidenza ed email aziendale; 27.865 con sito. 380 dei 382 premiati Michelin 2027 individuati dalla lista ufficiale, 150 match univoci per nome e comune con recapiti documentati nel dataset aperto. Non confondere candidati con lead qualificati o importati.
- Gate import pilota: 7/7 persistiti, 7/7 con entrambi i recapiti, 0 mancanti, 0 incongruenze, CRM totale 837; exit 0. Primo snapshot qualificato: 178 record (incluso pilota), avviato tramite supervisore PID 38176. Ricerca progressiva PID 5748, target 1.150 per assorbire deduplicazioni; il dato finale resta pending. Il processo di estrazione ha persistito la tabella completa; una successiva interrogazione diagnostica del nome del campo taxonomy è risultata non conforme allo schema e si è conclusa con exit 1. Il qualificatore ha verificato autonomamente la tabella e il conteggio prima di procedere. Nessuna comunicazione commerciale inviata.
- I dati operativi e i recapiti restano nel database privato e sulla macchina autorizzata. Vietato pubblicare file di contatti o ricevute individuali. Il profilo JSON è un checkpoint, non un'attestazione di raggiungimento del target.


### Recovery checkpoint

- Prima scansione conclusa: 12.000 siti esaminati, 902 schede qualificate; exit 2 perché l'obiettivo di qualifica 1.150 non era ancora raggiunto (PID 5748). La ricerca riprende dai checkpoint esistenti, senza ripetere intenzionalmente i siti già esaminati (PID 10540); al nuovo checkpoint 905 schede con entrambi i recapiti.
- Nativi e riconciliati: 385 ristoranti, 1.215 aziende totali (830 anagrafiche preesistenti), zero record ristorante incompleti e zero duplicati; 385 ricevute di creazione e altrettanti ID univoci. Filtri categoria 4/4 PASS (PID 31676). Obiettivo 1.000 non ancora raggiunto, exit 2.
- Arresto del terzo lotto: HTTP 503 in GET /api/customers/companies prima di pianificare le nuove creazioni (PID 38176 exit 1); la catena successiva si è arrestata. Recupero avviato da snapshot di 905 schede, con deduplicazione nativa prima delle scritture, retry con backoff solo sulle letture transitorie e stop sulle POST ambigue (PID 24296). La seconda importazione e verifica conclusiva sono sequenziali e condizionate al completamento della prima.
- Il checkpoint non costituisce attestazione di completamento. Nessun dato individuale o credenziale pubblicati. Nessun invio commerciale.

- Controllo successivo: 425 ricevute di creazione, 425 ID univoci; 919 qualificati con email e telefono. L'ultimo totale riconciliato rimane 385 fino al collaudo finale. Predisposto audit geografico in sola lettura (PID 26320, sintassi verificata), in attesa della fine del processo importatore PID 24296. Verifica integrità contro fonti e ricevute, insiemi esatti e paginazione dei filtri per categorie, tutte le regioni rappresentate, combinazioni categoria/regione, province campione e combinazioni categoria/provincia. Nessuna attestazione anticipata di PASS.


## Estensione a 2.000 ristoranti e priorità Campania (29/12/2026)

- Obiettivo aggiornato: 2.000 ristoranti completi nel CRM, con soglia di ricerca 2.300 per assorbire deduplicazioni. Priorità: comuni della Costiera Amalfitana, Penisola Sorrentina e dintorni, Campania, restante Italia. Nessuna attribuzione di stella senza fonte adeguata.
- Ultimo conteggio: 751 ricevute di creazione/ID univoci; ultimo checkpoint deduplicato di ricerca 1.012 schede complete, di cui 101 campane (12 nei comuni costieri amalfitani e 27 nella Penisola Sorrentina, isole e comuni limitrofi). Lettura nazionale successiva 1.009 schede e 7 supplementari, da deduplicare; non confondere ricevute con riconciliazione DB finale.
- Sette schede aggiuntive costiere documentate tramite siti aziendali, [Visit Amalfi](https://www.visitamalfi.info/food/), [selezione gastronomica Michelin](https://guide.michelin.com/it/it/campania/amalfi/ristoranti/ristoranti-stellati/hotel-consigliato), [Distretto Turistico Costa d'Amalfi](https://distrettocostadamalfi.it/) e Accademia Italiana della Cucina. Recapiti e schede restano esclusivamente in area privata.
- Nuova estrazione Overture Maps: corpus non sovrapposto per ID al primo censimento (sito disponibile ma almeno un recapito assente, confidenza >=0,7); PID 30572 in esecuzione. Qualificatore PID 17468: ricava recapiti aziendali pubblici da pagine ufficiali, verifica identità e posizionamento gastronomico, rispetta robots, non presume consenso marketing e non inventa recapiti. Dati di ricerca separati dal primo qualificatore; unione deduplicata per ID, email, telefono, nome e comune.
- Supervisore PID 30068 predisposto: attende la fine del precedente import PID 24296 e del suo audit PID 26320; verifica integrità e ricevute prima di scrivere; importa lotti fino a 600 con priorità territoriale, senza ripetere automaticamente POST ambigue; gate finale >=2.000 e matrice geografica. Script Python e Node validati in sintassi, esecuzione finale ancora pending.
