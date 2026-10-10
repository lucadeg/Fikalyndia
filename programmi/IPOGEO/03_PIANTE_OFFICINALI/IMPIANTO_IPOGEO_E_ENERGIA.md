# IPOGEO-P03 — Ingegneria preliminare del nuovo livello sotterraneo, impianti ed energia

**Versione 1.0 • 10/10/2026 • CONCEPT ONLY**  
**Vincolo di sicurezza:** nessun rilievo, progetto geotecnico, prova radon, certificazione di conformità o titolo edilizio disponibile. Nessuno scavo è autorizzato da questo documento.

## 1. Schema complesso IPOGEO e separazione dei progetti

La denominazione «livello» identifica la destinazione funzionale del nuovo reparto; non è una quota altimetrica di progetto.

```text
COMPLESSO IPOGEO — SCHEMA FUNZIONALE, NON SEZIONE EDILIZIA
  FIKALYNDIA — filiera fico d'India (entità economica indipendente)
        |
  accessi merci / utilities condivisibili SOLO se approvati e contabilizzati
        |
  P01 — camere funghi + incubazione (branch 01)
        |
  P02 — sale LED microgreens alimentari (branch 02)
        |
  P03 — officinali e botanicals (NUOVO livello progettuale)
          ingresso filiera -> quarantena -> selezione
                                    |--> coltura specializzata -> fresco
                                    |--> drying -> controllo umidità -> secco
                                    --> packing -> spedizione tracciata
```

Piani funzionali **non necessariamente sovrapposti in un unico edificio**. La sezione di un vero edificio multipiano sottosuolo dovrà verificare quota falda, scavi, solai, fondazioni, vie d'esodo, volumi per persone, aerazione, accesso soccorsi e mezzi di movimentazione.

La soluzione impiantistica sicura **non deve condividere indiscriminatamente aria di ricambio, estrazione polveri, condensa o acque** tra:
- funghi (spore, biomassa e livelli CO₂),
- microgreens (alimento fresco con elevati requisiti igienici),
- officinali (polveri ed erbe essiccate, composti aromatici, umidità e flussi sporchi esterni).
Una eventuale condivisione richiede analisi pericoli, separazione o filtrazione idonea, pressione e procedure, e responsabilità dei costi.

## 2. Programma superfici 260 m² [A]

| Area | Area (m²) | Funzione | Separazione minima |
|---|---:|---|---|
| C1 — sala indoor/propagazione con corridoi | 86 | 48 m² di impronta rack × 3 =144 m² coltivati | controlli climatici, raccolta pulita |
| D1 — essiccazione + predisposizione | 55 | drying e flussi aria con carico/scarico | separazione dal fresco e rischio polveri |
| P1 — selezione e packing | 40 | cernita, pesatura, confezioni | segmentazione secco/fresco, line clearance |
| F1 — cella/frigorifero | 18 | solo fresco o materiali che lo richiedono | monitoraggio temperature |
| M1 — ricevimento/deposito | 20 | ingresso materie prime esterne | quarantena e controllo |
| T1 — locali tecnici | 21 | quadri, acqua, ventilazione, IoT | accessibilità manutenzione |
| H1 — igiene/staff/quarantena | 20 | DPI, lavamani, servizi, materiali non conformi | separazione da prodotto rilasciato |
| **Totale [A]** | **260** | | |

Le aree riportate sono **programmazione funzionale**, non garantiscono che corridoi, vie d'esodo, spessori murari e bagni conformi rientrino davvero nei 260m². Se non risultano capienti, il fabbisogno immobiliare aumenta.

## 3. Coltura indoor LED

### 3.1 Basis of Design [A]

| Parametro | Valore indicativo |
|---|---:|
| Superficie fogliare esposta da rack | 144 m² |
| Livelli | 3 |
| PPFD di primo studio | 180 µmol·m⁻²·s⁻¹ |
| Fotoperiodo di studio | 16 ore |
| DLI conseguente | 10,368 mol·m⁻²·d⁻¹ |
| Efficacia LED di sistema di primo studio | 2,8 µmol/J |
| Potenza elettrica LED teorica | 9,257 kW |
| Energia LED a pieno servizio 365d | circa 54.069 kWh/anno |
| Solo costo luce a €0,20/kWh | circa €10.814/anno |
| Utilizzo raccolta [A] | 80% |
| Resa grezza media [A] | 2 kg/m²/taglio equivalente |
| Raccolti equivalenti [A] | 12/anno |

**La coesistenza di queste ipotesi non è stata dimostrata.** Energia pieno servizio non coincide con energia all'80% se il dimming è per zona; degradazione LED, driver, variazioni DLI per specie, permanenza vegetativa e necessità di luce di propagazione vanno misurate.

### 3.2 Ricette, nutrienti e acqua

Ricette per specie con dati tracciati su PPFD, DLI, temperatura, UR, ventilazione, bilancio idrico, pH/EC dove applicabile, frequenza irrigazione, substrato certificato e rinnovabilità. I parametri non sono obiettivi di qualità dell'aria respirata dagli operatori; i requisiti per persone e processo vanno progettati distintamente.

Condensa e acqua di riutilizzo non sono automaticamente idonee all'irrigazione; servono trattamento, controllo e pareri. Scarichi e contaminanti vanno gestiti in base ai permessi.

## 4. Dryer alimentare — capacità e controlli

**Il volume annuo da essiccare nominale è 19.997 kg freschi grezzi/anno**, non 30.765. La media su 300 giorni equivale a 66,66 kg freschi/giorno.

La filiera esterna è però stagionale. Il fabbisogno dryer su picco va stabilito con contratti di consegna e calendario di raccolta:
- se l'intera quota annuale da essiccare arrivasse in 60 giorni, il fabbisogno medio dei giorni di conferimento sarebbe ~333 kg/giorno, **prima** dei margini per blocchi e delle fermate;
- se arrivasse in 30 giorni, ~667 kg/giorno;
- il dimensionamento reale si fa in **kg freschi/batch**, ore/batch, kg di acqua evaporata/ora, compatibilità specie/parti, tempi di carico/scarico e numero massimo di batch simultanei.

Bilancio acqua da calcolare per lotto:
\[
m_{dry} = m_{fresh} \times \frac{1-w_{fresh}}{1-w_{dry}}
\]
dove `w_fresh` e `w_dry` sono frazioni massiche di acqua misurate. La conversione commerciale 5:1 nel business plan è semplificazione iniziale: la formula fisica deve prevalere sui dati osservati. Aggiungere perdite di sostanza secca e impurità solo come voci separate.

### 4.1 Requisiti dryer

- apparecchiature per impiego previsto alimentare, superfici pulibili, gestione condensa/polveri;
- monitoraggio aria aspirata/espulsa, temperatura, UR, flow e profilo temporale, allarmi e interlock;
- separazione carichi botanici incompatibili e prevenzione trasferimento odori;
- strategia prevenzione incendio, guasti termici, dust handling e allarmi appropriati;
- campionamento QC a diverse altezze e posizioni, uniformità con carico nominale;
- criteri release: umidità o attività acqua approvate per specie e cliente, qualità microbiologica e colore/aroma;
- sistema di registrazione dei parametri senza interpolare guasti sensori.

## 5. HVAC, refrigerazione e domanda energetica

Il costo aggregato del modello **€48.000/anno** per elettricità, LED, HVAC, dryer, freddo e acqua è [A], non bolletta stimata su simulazione approvata.

La sola luce teorica assorbe ~54 MWh/anno (potenziale costo ~€10,8k a €0,20/kWh), lasciando ~€37,2k per dryer, ventilazione/radon, deumidificazione, freddo, pompe e altri usi. Confrontare su dati di progetto:
1. calore LED + ventilatori + carico di essiccazione;
2. temperatura terreno, carichi infiltrazione e ricambi esterni con stagionalità salentina;
3. evaporazione acqua vegetale e dryer, umidità di ambiente, condensa;
4. energia termica/elettrica per kg di acqua allontanata, COP, recupero di calore dove igienicamente possibile;
5. frigoriferi per il fresco e accessi frequenti dei pallet;
6. continuità ventilazione sicura in assenza rete;
7. tariffe e contratti elettrici reali inclusi oneri.

Non riconoscere automaticamente un risparmio perché il piano è ipogeo: l'inerzia termica può essere annullata da maggior deumidificazione e ventilazione.

## 6. Sicurezza sito sotterraneo

Un tecnico abilitato deve definire con evidenze:
- uso urbanistico del volume come area agricola/lavorativa e food-processing;
- geologia, roccia, falda, rischio idrogeologico, infiltra­zioni e drenaggio;
- verifica statica solai e supporti rack, carichi di materie prime, pallet e macchine;
- ingressi ed esodi alternativi, illuminazione di emergenza e accesso soccorritori;
- rischio incendio per apparecchi termici, imballi e polveri di prodotto;
- radon secondo D.Lgs. 101/2020 e normativa locale, con misure pertinenti e mitigazione;
- aria respirabile, CO₂, aerosol biologici, spore, polveri botaniche e ricambio aria;
- gestione perdita elettricità, interlock dryer e allarmi indipendenti dal cloud;
- separazioni igieniche obbligatorie e HACCP quando la lavorazione va oltre primaria;
- destinazione scarichi, filtrazioni, impianti e sicurezza manutentori.

**Il livello ipogeo è NO-GO** senza titolo e pareri di idoneità. Una possibile alternativa è un reparto dedicato fuori terra, da confrontare in TCO 10 anni.

## 7. Interfacce con IPOGEO P01 e P02

| Servizio | Rischio | Regola |
|---|---|---|
| elettricità | doppia attribuzione consumi | contatori e cost center per ciascun piano |
| acqua | rischio sanitario e contabilità | rete e controlli di qualità separabili |
| climatizzazione | odori e contaminazione crociata | evitare ricircolo comune se non validato |
| logistica | commistione materiali | ingressi, tempi e percorsi separati |
| essiccazione | contaminazione e stagionalità | uso P03 con tariffario interno e cost allocation |
| software/IoT | dati sintetici o fuori sorgente | namespace progetto, device provenance, stato valido |
| staff | doppi conteggi | ore per progetto/centro di costo |
| incentivi | doppio finanziamento | fattura/univocità cespite e regole di cumulo |

Non risultano strutture né servizi comuni realmente esistenti nei dossier: **nessuna sinergia viene monetizzata** prima di contratti e lavori.

## 8. Collaudi e DoD

- [ ] rilevazione plano-altimetrica e destinazione d'uso, firmata;
- [ ] layout con accessi e percorsi validi;
- [ ] prove PPFD/DLI su 3 livelli, sensori calibrati;
- [ ] simulazione HVAC/dryer con picchi di carico e performance stagionale;
- [ ] test radon, falda, spore/polveri, sicurezza e accesso;
- [ ] prove essiccatore carico minimo/medio/massimo e bilancio massico;
- [ ] validazione acqua, celle, efficienza energetica e circuiti separati;
- [ ] allarmi su stop ventilazione, temperatura dryer e condensazione;
- [ ] tracciabilità completa dalla materia prima all'invio ai clienti;
- [ ] piano TCO/TIR basato su offerte e cash flow certificati.

Fino a completamento **nessuna dichiarazione di «livello costruibile», «impianto pronto», «risparmio energetico» o «conformità ipogea»**.
