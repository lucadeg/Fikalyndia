# IPOGEO P02 — Microgreens | Piano di progetto

**Revisione:** 1.0 / 2026-10-10  
**Repository:** `lucadeg/Fikalyndia`  
**Branch:** `ipogeo/02-microgreens`  
**Stato:** prefattibilità documentale; impianto non realizzato, finanziamento non concesso, dati di campo non misurati.

## Scopo
Secondo progetto di IPOGEO: impresa agricola specializzata in microortaggi commestibili (microgreens) prodotti su scaffalature verticali con controllo del clima, del fotoperiodo, della qualità dell'acqua e dell'igiene.

### Collegamento con FIKALYNDIA e IPOGEO P01

- FIKALYNDIA `main`: Master v2.0 del 6 ottobre 2026, fase iniziale **€50.000** per trasformazione e commercializzazione del fico d'India. Nessuna spesa P02 vi è imputata.
- `ipogeo/01-fungicoltura`: P01 funghi, dossier e PR indipendenti. Non si modificano i file né si sommano automaticamente le entrate/capacità.
- `ipogeo/02-microgreens`: P02 microgreens, oggi **solo documentazione**. Eventuali impianti comuni, sottoservizi, staff e incentivi devono avere quote documentate, senza doppio finanziamento o doppia contabilizzazione.

L'etichetta **IPOGEO** identifica un programma di ricerca e di eventuale insediamento sotterraneo: **non implica che un sito ipogeo sia già disponibile o conveniente**. Il modello di base P02 è una struttura indoor riqualificata, fuori terra; la soluzione interrata è un'opzione con due diligence dedicata.

## Indice del dossier

1. [Piano industriale e commerciale](PIANO_INDUSTRIALE_v1.0.md) — mercato, resa, massa, investimenti, OPEX, scenari, rischi, organizzazione, roadmap e soglie decisionali.
2. [Agronomia, colture e SOP](AGRONOMIA_E_SOP.md) — protocolli varietali, igiene del seme, fertilità, irrigazione, raccolta e prove sperimentali.
3. [Infrastruttura indoor / ipogea ed energia](IMPIANTO_E_IPOGEO.md) — schema spaziale, illuminazione LED, HVAC, sicurezza, domanda energetica, alternativa ipogea.
4. [Finanziamenti e compliance](FINANZIAMENTI_E_COMPLIANCE.md) — incentivi, ammissibilità e operatività, distinzione microgreens/germogli, tracciabilità, cassa.
5. [Esecuzione, KPI, controlli e DoD](IMPLEMENTAZIONE_KPI_DOD.md) — deliverable, milestone, test, rischi, prove necessarie per un GO.
6. [Scenari finanziari CSV](SCENARI_ECONOMICI.csv) — parametri e ricavi/costi/EBITDA ricalcolabili.
7. [Mix varietale CSV](MIX_COLTURE.csv) — quantità, prezzi e ricavi per linea di produzione.
8. [Fonti e verifica](FONTI_E_ASSUNZIONI.md) — letteratura scientifica, fonti pubbliche, limiti dell'evidenza.
9. [Tesoreria mensile CSV](TESORERIA_36_MESI.csv) — 36 mesi di incassi, esborsi e saldo operativo.
10. [Metodologia tesoreria](TESORERIA_METODOLOGIA.md) — fabbisogno di liquidità e criticità del working capital.

## Business case, in sintesi — tutte assunzioni [A]

| KPI | Base P02 [A] |
|---|---:|
| Fabbricato | 250 m² esistenti da riqualificare |
| Area netta di impronta scaffalature | 100 m² |
| Livelli produttivi LED | 4 |
| Superficie di coltivazione | 400 m² |
| Cicli teorici | 24/anno |
| Occupazione media area produttiva | 85% |
| Raccolta lorda | 1,30 kg/m² per ciclo |
| Resa vendibile | 90% del raccolto lordo |
| Vendite annuali target | 9.500 kg, arrotondamento conservativo di 9.547 kg teorici |
| Prezzo medio aziendale netto | €30/kg (non confermato da contratti) |
| Ricavi annuali | €285.000 |
| Costi variabili annuali | €114.000 |
| Costi fissi annuali | €140.000 |
| EBITDA annuale | €31.000 (10,88%) |
| CAPEX fisso | €300.000 |
| Working capital iniziale | €30.000 |
| Fabbisogno base | €330.000 |

**Questo modello è economicamente fragile senza pre-vendita a prezzi sufficienti; EBITDA ≠ utile/cassa e l'investimento non è bancabile.** In assenza di contratti e test produttivi, la strategia consigliata nei documenti è un *pilot-first* capace di bloccare l'investimento principale.

## Stato realizzativo

- [x] Dossier documentale e modello preliminare pubblicati in branch.
- [ ] Sito e titolo di disponibilità.
- [ ] Studio tecnico e preventivi.
- [ ] Prove di resa con varietà, lotti semi e stagioni.
- [ ] Contratti e prezzi B2B verificati.
- [ ] Valutazione sicurezza alimentare per attività specifica.
- [ ] Ammissibilità del beneficiario a incentivi.
- [ ] Piano finanziario mensile e copertura dell'anticipo.
- [ ] Autorizzazioni e collaudi.

## Gate

G0 — sito e uso agricolo; G1 — prove agronomiche; G2 — prova domanda commerciale; G3 — sostenibilità di cassa e investimento; G4 — eligibilità bandi; G5 — sicurezza e collaudo; G6 — stabilità produzione. **Nessun gate è chiuso** da una stima su carta.

## Definizioni

`[D]` fonte esterna identificata; `[A]` ipotesi; `[T]` target; `[G]` requisito di superamento; `[N]` dato non disponibile. I dati assunti non diventano effettivi in dashboard o relazioni finanziarie.

## Vincolo operativo di repository

Tutte le pubblicazioni eseguite direttamente via GitHub. Non creare file locali in cartelle esterne alla `.hermes` del dispositivo corrente e non aprire cloni o worktree inutili.
