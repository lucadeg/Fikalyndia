# CRM lead FIKALYNDIA

Accesso privato: [CRM / Aziende](https://mini-pc1.tailae55c7.ts.net:10000/backend/customers/companies) (Tailscale e autenticazione staff).

## Schema operativo nativo

`lead-fields.json` registra le dieci definizioni native Open Mercato applicate al profilo azienda `customers:customer_company_profile`. Otto campi filtrabili e visibili; fonte documentale e pagina fonte restano consultabili nel profilo. Le selezioni territoriali e di categoria sono distinte e combinabili in AND. Ampliare le opzioni esistenti senza cancellare definizioni o valori storici quando si estende il territorio.

- `GET /api/entities/definitions.manage?entityId=customers%3Acustomer_company_profile`: readback scope; non sovrascrivere definizioni discordanti.
- `POST /api/entities/definitions.batch`: upsert additivo delle sole definizioni mancanti, previa verifica e gestione del version token quando applicabile.
- `POST /api/customers/companies`: usare il tenant e l'organizzazione autenticati, `lifecycleStage: lead`, campi `customFields`, recapiti aziendali solo se documentati. Identificativo fonte stabile (CUSR o dominio pubblico verificato); preflight di deduplicazione, ricevuta per ciascuna creazione e stop sulle risposte ambigue. Non ripetere una POST incerta senza readback.
- `GET /api/customers/companies?cf_fika_lead_category=...&cf_fika_province=...`: filtro composto, provato con controllo positivo e negativo sul record reale pilota.

## Dataset e governance

- 824 candidate da [registro Regione Campania, 30/09/2026](https://www.regione.campania.it/aree-tematiche/cultura-turismo/strutture-ricettive-locazioni-brevi/operatori-comunalisuap/elenco-strutture-ricettive-locazioni-turistiche-brevi), con codice regionale univoco. 6 ulteriori aziende da fonti aziendali ufficiali. Totale pianificato 830; il lotto è in corso al 28/12/2026. Non dichiarare completato senza rilettura di tutti gli identificativi e verifica dei filtri.
- Nessun contatto, credenziale, dato personale o dataset operativo pubblicato nel repository. Record senza email/telefono rimangono prospect da qualificare; nessun consenso commerciale dedotto. Nessun invio di comunicazioni.
- Stato: definizioni persistite, primo record pilota presente e filtro positivo/negativo PASS. Browser reale: exit 0, pagina Aziende HTTP 200, colonne Categoria lead, Regione, Provincia, Comune e Qualificazione visibili; pannello Filtri avanzati aperto; zero pageerror. Al checkpoint risultano 81 creazioni confermate (1 pilota + 80 successi nel lotto); non è il conteggio finale. Riconciliazione indipendente di ogni campo e smoke HTTPS sono accodati dopo il termine dell'importazione.
