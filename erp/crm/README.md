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
