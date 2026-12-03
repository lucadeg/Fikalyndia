# IPOGEO-P02 — Prospetto mensile di cassa 2027–2029 e metodologia

**Versione:** 1.0 • **Stato:** stress di liquidità illustrativo, non budget di tesoreria bancabile.  
**Dati di calcolo:** [TESORERIA_36_MESI.csv](TESORERIA_36_MESI.csv), 36 record da gennaio 2027 a dicembre 2029.

## 1. Metodo

A ogni mese dell'anno si assegna `venduto annuo / 12`, con identica ripartizione di prezzo, costi variabili e fissi. Si ipotizza:
- vendita nel mese **m** incassata nel mese **m+1**: DSO semplificato ≈30 giorni, nessun anticipo da clienti;
- costo variabile e fisso pagati nello stesso mese in cui maturano;
- nessuna variabilità stagionale, nessuna insolvenza, nessun reso extra o aumento di stock;
- **esclusi**: acquisizione impianto, contributi regionali, equity, prestiti, interessi e rimborsi, IVA, imposte, capex sostitutivo, deposito cauzionale, fornitori con pagamento differito.

Formule:
- `ricavi_competenza_m = (kg_anno/12) * prezzo_kg`;
- `EBITDA_m = ricavi_m - (kg_anno/12 * cv_kg) - cf_anno/12`;
- `incassi_m = ricavi_(m-1)`, con incasso iniziale gennaio 2027 pari a zero;
- `cassa_operativa_m = incassi_m - variabili_m - fissi_m`;
- `cassa_cumulata_m = somma cassa_operativa da gennaio 2027`.

## 2. Riconciliazione annua

| Anno | Ricavi competenza | EBITDA | Cassa operativa netto nel periodo | Cassa cumulata di progetto* |
|---|---:|---:|---:|---:|
| 2027 | €126.000 | −€51.600 | −€62.100 | −€62.100 |
| 2028 | €203.000 | −€16.800 | −€23.217 | −€85.317 |
| 2029 | €285.000 | €31.000 | +€24.167 | −€61.150 |

*La colonna parte da **zero di cassa operativa iniziale** e non comprende CAPEX e fonti finanziarie. Gli importi sono arrotondati dalla tabella CSV.*

La differenza EBITDA vs cassa è dovuta alla dilazione incasso: i crediti di fine anno modellati sono €10.500, €16.916,67 ed €23.750, rispettivamente. È un modello intenzionalmente **ottimistico** quanto a stagionalità, assenza morosità e pagamento fatture esattamente a trenta giorni.

### 2.1 Drawdown massimo

**Circa −€89.566,67** è il minimo della cumulata operativa nel periodo modellato (gennaio 2029), prima delle esclusioni. L'assetto CAPEX €300.000 + circolante €30.000 = **€330.000** pertanto **non copre lo stress operativo**: la sola differenza aritmetica minima, prima di ulteriore riserva e costi esclusi, è **€59.566,67** di disponibilità addizionale rispetto al circolante base, se tutte le ipotesi di questo CSV si realizzano.

Il fabbisogno lordo **illustrativo** di CAPEX più copertura del drawdown operativo salirebbe quindi da €330.000 a **circa €389.567**, PRIMA di IVA netta, interessi, garanzie, cauzioni, debito, ritardi clienti e imprevisti. Non è un nuovo budget approvato né una cifra da attribuire ai bandi: è la conseguenza documentata dello scenario di cash flow.

Non confondere questo valore con l'ammontare dei contributi ipotizzati né con la liquidità necessaria **nel momento di pagamento delle fatture dell'impianto**; la linea ponte può richiedere temporaneamente fondi molto maggiori.

## 3. Limiti e azioni richieste per un modello bancabile

- Inserire calendario reale di installazione/avvio e **CAPEX mese per mese**, con pagamenti fornitori, depositi e fatture.
- Inserire curve domanda e ricavi con **stagionalità effettiva**, variazione prezzi per cliente e ore lavoro per ciclo.
- Modellare crediti clienti per canale, dilazioni e insoluti, resi e immobilizzo magazzino.
- Modellare debiti verso fornitori e contratti energetici, inclusi eventuali conguagli.
- Inserire IVA, imposte, ammortamenti e contributi con criteri contabili coerenti.
- Sovrapporre fonti di cassa verificate: equity, mutuo, garanzie, concessione e pagamenti contributi con relativa probabilità/stato.
- Calcolare cash minimum mese per mese, CFADS, DSCR, covenant, e piano alternativa senza sovvenzione.
- Non convalidare la bancabilità prima di cash flow finanziario riconciliato, offerte e contratti.

## 4. Condizione di stop

Con €30.000 di sola riserva iniziale e senza altra fonte, il modello indica una tensione di cassa già nel **primo anno di esercizio**. Non installare l'intero impianto confidando che €31.000 di EBITDA a regime risolvano automaticamente perdite e anticipi precedenti.

**DoD finanziario:** ogni mese mostra saldi effettivi non inferiori alla soglia minima di liquidità deliberata, anche quando la concessione non viene erogata nei tempi attesi.
