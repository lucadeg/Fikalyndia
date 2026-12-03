# IPOGEO-P03 — Tesoreria 36 mesi, fabbisogno finanziario e limiti del modello

**Versione:** 1.0 — 10 ottobre 2026.  
**Fonte interna:** [TESORERIA_36_MESI.csv](TESORERIA_36_MESI.csv), derivato da [SCENARI_ECONOMICI.csv](SCENARI_ECONOMICI.csv) e ramp-up del piano industriale.

## 1. Metodo e perimetro

La tesoreria è un esperimento **illustrativo** per rilevare le tensioni di cassa, non una simulazione bancaria validata. Ogni anno è diviso per 12 mesi e assume un incasso a 30 giorni rispetto alla fatturazione: 
- 2027 9.000 kg input grezzo, €85.500 ricavi, €55.800 variabili e €85.000 fissi;
- 2028 20.000 kg input grezzo, €200.000 ricavi, €116.000 variabili e €100.000 fissi;
- 2029 30.764,8 kg input grezzo, €333.644,256 ricavi, €165.800 variabili e €148.000 fissi.

**Formule per mese**:
`net_operating = revenue_previous_month - variable_current_month - fixed_current_month`.
`ebitda = revenue_current_month - variable_current_month - fixed_current_month`.
`cash_cumulative_t = cash_cumulative_(t-1)+net_operating_t`.
Al gennaio 2027 i crediti iniziali sono zero. È un modello senza scorte/fornitori a credito e con spese nello stesso mese.

## 2. Riconciliazione dei tre anni

| Anno | EBITDA | Cassa operativa annua | Saldo cumulato operativo |
|---|---:|---:|---:|
| 2027 | −€55.300 | −€62.425 | −€62.425 |
| 2028 | −€16.000 | −€25.542 | −€87.967 |
| 2029 | +€19.844 | +€8.707 | −€79.259 |

Saldo più basso della cumulata operativa nel periodo: **−€97.450 a gennaio 2029**. Poiché il capitale circolante iniziale previsto nel budget era **€50.000**, il difetto minimo di copertura di questo solo scenario è almeno **€47.450**.

**CAPEX + solo cash peak**: €245.000 + €97.450 = **€342.450** ipotetici. Non equivale a un prezzo di mercato, a una stima esecutiva o alla somma che la Regione finanzierebbe. Deve essere aumentato di:
- IVA recuperabile temporaneamente assorbita e indetraibile definitiva;
- cronoprogramma pagamenti CAPEX, depositi e garanzie;
- interessi, preammortamenti, rate e covenant;
- tasse, eventuali contributi e trattamento contabile/fiscale del grant;
- scorte, crediti clienti più lunghi di 30 giorni, insoluti, resi, svalutazioni;
- stagionalità di raccolta, picchi drying ed energia, ore extra e fermate;
- costo eventuale scavo, consolidamento e impianti di sicurezza ipogea;
- buffer operativo per rischio idoneità sanitaria del lotto o revoca incentivo.

## 3. La stagionalità reale rende il modello potenzialmente ottimistico

28 tonnellate di conferimenti dai partner potrebbero concentrarsi in poche settimane. La tesoreria su flusso uniforme sottostima **magazzino, anticipo ai fornitori, costo dryer e sprechi in punta**.

Richiedere un piano settimana-per-settimana:
- quantità disponibili per specie;
- prezzi in ingresso e acconti richiesti;
- capacità essiccatore kg freschi/batch, ore reali, acqua evaporata e kWh;
- ordini clienti per tipologia fresco/secco e tempi incasso;
- scarti, resi, sconti e dry yield effettivi.

Senza tali dati nessun budget da €295k può essere chiamato “capitalizzazione sufficiente”.

## 4. Finanziamento e dimensionamento del rischio

La concessione di un contributo non coincide con il cash receipt. Il piano mensile futuro dovrà combinare cinque scenari:
1. zero contributi e capitale privato;
2. contributo condizionale ammesso e erogato nei tempi e SAL reali;
3. contributo ritardato 12 mesi;
4. grant revocato o parzialmente riconosciuto dopo gli impegni;
5. incremento CAPEX ipogeo del 25–50% rispetto alle offerte iniziali, oltre a inflazione energetica.

Costruire rendiconto 36–60 mesi con:
- mutuo, interessi, rata, grace period, garanzie;
- crediti/debiti, IVA, imposte, cash minimum e DSCR;
- trattamento corretto del capitale proprio, non conteggiato come ricavo;
- VAN e TIR dopo aver stabilito investimenti e flussi reali;
- piano fermo impianti e fornitore o buyer primario indisponibile.

## 5. Gate finanziario

**NO-GO** prima di investimenti definitivi qualora:
- l'operatore non disponga di liquidità sufficiente a coprire la massima esposizione operativa e capex;
- il progetto dipenda da un incentivo non formalmente concesso per pagare fatture già impegnate;
- la configurazione ipogea non abbia un costo totale e un piano cassa propri;
- il recupero del capitale non sia documentato con contratti, conto economico e CFADS realistici.

Il dato **€19.844 di EBITDA a regime** non è proxy di cassa disponibile per rimborsare automaticamente l'investimento.
