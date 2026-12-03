# IPOGEO-P02 — Agronomia applicata, protocolli colturali e SOP operative

**Versione 1.0 — 10/10/2026**  
**Ambito:** microgreens **recisi** per consumo alimentare, raccolti sopra il substrato.  
**Stato delle ricette:** nessuna ricetta di produzione validata nel sito; i setpoint sono intervalli esplorativi da sperimentare, non certificazioni di sicurezza.

## A. Principi agronomici e impostazione di ricerca

Ogni specie presenta densità di semina, tempi di germinazione, sensibilità fungina, resa, granulometria, necessità idriche e domanda di luce differenti. Un calendario unificato di 15,2 giorni è una **media equivalente economica**, non il tempo fisiologico di tutte le colture.

La letteratura sperimentale su 17 specie indica raccolte fra 10 e 19 giorni dalla semina e rese fresche fra 0,409 e 2,259 kg/m². Riferimento: Frontiers in Plant Science 2023, DOI 10.3389/fpls.2023.1220691, https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2023.1220691/full.

### A1. Specie prioritarie

| Gruppo | Esempi | Funzione commerciale | Variabili critiche da validare |
|---|---|---|---|
| Brassicaceae standard | ravanello, broccolo | volumi e uniformità | densità, calore, deformazioni, intensità gusto |
| Large-seed shoots | pisello, girasole | volume e texture | germinabilità, carico di semi/tray, umidità e muffe |
| Colore/intensità | senape, cavolo rosso | ristorazione e mix premium | pigmentazione, fotoperiodo, sensorialità |
| Aromatiche a basso volume | basilico, shiso | premium personalizzato | ciclo più lungo, germinazione irregolare, alta richiesta d'area |
| Sperimentazione futura | amaranto, rucola, mizuna | diversificazione | resa/mercato non verificati |

**Esclusioni senza valutazione di commestibilità:** non utilizzare colture con porzioni giovanili tossiche o specie non caratterizzate, incluso qualunque mix botanico non tracciato. Richiedere valutazione specialistica per specie/varietà, allergeni e restrizioni d'uso. Non attribuire automaticamente idoneità alimentare ai semi “da giardino”, trattati con fitosanitari o inadatti al consumo.

### A2. Specifica minima sementi

- Identità botanica e varietale, fornitore e provenienza per lotto.
- Conformità all'uso alimentare previsto; trattamenti e eventuali residui da escludere ove incompatibili.
- Germinabilità, certificati e informazioni sull'igiene del seme in base alla valutazione rischio.
- Documenti commerciali, lotto, data e condizioni di conservazione.
- Riesame fornitore e gestione richiami del seme; nessuna semina di lotti bloccati.
- Valutazione microbiologica basata su rischi (es. Salmonella, STEC, Listeria, qualità dell'acqua), definite con professionista alimentare/laboratorio.
- La “sanificazione del seme” non è automaticamente efficace, né sostituisce seme conforme: eventuali procedure devono essere validate da specialista.

## B. Disegno sperimentale — dalla ricerca al modello produttivo

### B1. Variabili indipendenti da testare

| Fattore | Alternative esplorative | Criteri |
|---|---|---|
| Varietà e lotto di seme | ≥2 lotti rappresentativi | separare differenze genotipiche da lotti contaminati |
| Densità semina | almeno 3 densità calibrate sulla specie | kg vendibile/m² e incidenza costo seme |
| Substrato | prodotti alimentari idonei vs tappetini certificati | sicurezza, ritenzione idrica, smaltimento |
| Irrigazione | impulsi/frequenza e monitoraggio umidità | uniformità, acqua/kg, rischio marciumi |
| Luce | almeno 2 PPFD e fotoperiodi per DLI | resa, morfologia, costo kWh/kg |
| Temperatura/UR | almeno 2 finestre climatiche | scarti, tempo ciclo, condensazione |
| Nutrizione | regimi basati su ricetta e qualità acqua | pH, EC, resa e nutrienti residui |
| Raccolta | stadio cotiledoni vs prima foglia idonea | massa, gusto, durata commerciale |

**Non effettuare combinazioni esplorative non controllate che rendono impossibile attribuire i risultati a un fattore.** Disegnare blocchi randomizzati per posizione dei rack e registrare lotto seme, rack e giorno.

### B2. Protocollo prova lotto minimo

1. Formalizzare obiettivo e ipotesi, quantità di repliche e unità sperimentale (vassoio).
2. Registrare fornitore, codice lotto seme, ricetta semina e peso secco di seme/area.
3. Misurare peso substrato, acqua somministrata, EC e pH se applicabile; usare bilance con verifica.
4. Registrare giorno zero e tasso di emersione/germinazione su campioni rappresentativi.
5. Campionare PPFD/DLI e clima **all'altezza chioma** con strumento calibrato per i rack.
6. Misurare deformazioni, muffe, odori, ingiallimenti, mortalità e infestazioni in sicurezza.
7. Misurare data di raccolta, peso lordo, peso commerciale, resi, qualità microbiologica e shelf-life validata.
8. Misurare kWh LED, HVAC, acqua, manodopera e packaging per batch.
9. Documentare risultati con intervalli e deviazione, non solo una media vincente.
10. Approvare ricetta per singola specie solo dopo controllo QA, consistenza su ripetizioni e prezzo netto sostenibile.

### B3. Dati obbligatori e metriche

- `germination_rate = germinated_seeds / tested_seeds`, con campione documentato.
- `fresh_yield_gross_kg_m2 = fresh_cut_mass / tray_surface_m2`.
- `saleable_yield_kg_m2 = accepted_cut_mass / tray_surface_m2`.
- `days_to_harvest = harvest_date - sowing_date`.
- `crop_days_per_kg = sum(occupied_tray_area_m2 * days) / saleable_kg`.
- `loss_rate = rejected_mass / gross_harvest_mass`.
- `sellthrough = sold_mass / saleable_harvest_mass`.
- `seed_cost_kg_sold = seed_invoice_costs / sold_mass`.
- `electricity_kWh_kg_sold = metered_kWh / sold_mass`.
- `water_L_kg_sold = metered_L / sold_mass`.
- `direct_labor_min_tray = stopwatch_active_minutes / processed_trays`.

Non equiparare raccolto vendibile a raccolto già fatturato: registrare separatamente `harvested`, `accepted`, `packed`, `delivered`, `invoiced`, `returned`, `discarded`.

## C. SOP standard: flusso lotti

### SOP-01 — Qualifica fornitori e ingresso

Verificare documentazione, lotto, imballo integro, pulizia mezzo, contenuto etichetta, condizioni conservative. Archiviare registri e attribuire `supplier_lot_id`. In caso di scostamenti: **quarantena, non utilizzo**. Decisione di rilascio QA documentata.

### SOP-02 — Preparazione locale e vassoi

Verificare superfici sanificabili, pulizia attrezzature, frequenza e prodotto autorizzato per disinfezione, concentrazioni e risciacquo secondo scheda tecnica; evitare residui chimici sul prodotto. Equipaggiamento e DPI. Distinguere zone sporche/pulite e lavaggio dei vassoi.

### SOP-03 — Semina

Bilancia tarata, ricetta per specie/lotto, densità annotata, distribuzione uniforme, substrato identificato, timestamp. Separazione fisica lotti. Nessuna sostituzione silenziosa di seme o miscela.

### SOP-04 — Germinazione

Gestione condizioni di pre-germinazione e fotoperiodo per specie, registrazione umidità e temperatura, prevenzione ristagni e contaminazioni. Controllo qualità quotidiano; escludere lotti sospetti e gestire avversità con esperto agronomico. Evitare il riuso di acqua contaminata.

### SOP-05 — Crescita in rack

Confermare specie/lotto, rack, area e ciclo; setpoint PPFD, DLI, temperatura, UR, ventilazione e irrigazione validati dalla ricetta. **Allarme e isolamento** per deviazioni critiche. Verificare bagnatura, alghe, condensa, muffe e temperature di parte alta e bassa rack; sostituire strumenti non calibrati.

### SOP-06 — Raccolta e packing

Controllo igiene operatori e utensili, raccolta sopra il substrato senza trascinamento radici/semi, pesatura tara/lordo/netto, classificazione, eventuali analisi secondo piano, packaging con materiale idoneo, lotto univoco e etichetta conforme. In assenza di personale, refrigerazione o condizioni valide → blocco del raccolto.

### SOP-07 — Trasporto e vendita

Ordini già acquisiti, quantità/kg in pick list, picking FEFO, catena del freddo misurata, registro di trasporto e consegna; limitare distanze e soste fuori specifica. Policy resi/richiamo con evento documentato, note di credito e imputazione perdite.

### SOP-08 — Ritiro/richiamo alimentare

Registro `seed lot -> tray -> harvest batch -> pack batch -> invoice -> customer`. Simulazione recall in sede di collaudo con ricerca completa delle confezioni; gestione di prodotti sospetti e autorità competenti secondo piano igienico.

### SOP-09 — Stop impianto / blackout / dati mancanti

Interruzione luci, ventilazione o raffreddamento: individuare prodotti esposti, limitare accesso nelle aree a rischio (specie in ipogeo), valutare sicurezza operatori, attivare procedure di emergenza. Non attribuire temperatura e CO₂ virtuali a sensori offline; lotti potenzialmente compromessi in quarantena.

### SOP-10 — Valorizzazione substrati FIKALYNDIA

Nessuna introduzione automatica di biomasse di fico d'India/altre biomasse come substrato alimentare. Servono caratterizzazione microbiologica e chimica, prove fito-tossicità, trattamento di processo, confronto resa e costi, eventuali normative di sottoprodotti e tracciabilità.

## D. Conservazione e shelf-life

La shelf-life varia per varietà, temperatura, integrità e packaging. Studi rilevano perdita di qualità assai più rapida a temperatura superiore a quella refrigerata. È documentato, ad esempio, che condizioni a 4°C e packaging adeguato migliorano il mantenimento di alcuni microgreens, ma **non esiste una durata di validità comune a tutte le colture**.

- Fonte: Turner et al., Microgreen nutrition, food safety, and shelf life, 2020: https://onlinelibrary.wiley.com/doi/full/10.1111/1750-3841.15049.
- Fonte 2026 su cress e packaging MAP: https://www.sciencedirect.com/science/article/pii/S2772753X2600033X.
- Studi su specie diverse non autorizzano a garantire 15/21 giorni sul prodotto IPOGEO.

**SOP per shelf-life:** prove in condizioni realistiche di confezionamento e temperatura (normali e abuso prevedibile), analisi microbiologiche e sensoriali, giorni di campionamento predefiniti, definizione criteri scarto, data da riportare in etichetta e riesame stagionale.

## E. Microgreens vs sprouts — punto regolatorio decisivo

Reg. UE 208/2013 definisce i **sprouts** come prodotto ottenuto dalla germinazione di semi sviluppati in acqua/altro mezzo, **raccolto prima delle foglie vere** e consumato interamente **compreso il seme**. I microgreens recisi sono categoria tecnico-commerciale diversa; non classificare il prodotto solo dal termine di marketing.

- Reg. UE 208/2013: https://eur-lex.europa.eu/eli/reg_impl/2013/208/oj
- Reg. UE 210/2013 (stabilimenti sprouts): https://eur-lex.europa.eu/eli/reg/2013/210/oj/eng
- Orientamenti ESSA pubblicati in sede UE escludono microgreens e shoots dal proprio campo specifico sprouts: https://eur-lex.europa.eu/legal-content/EN/TXT/?qid=1773271652394&uri=CELEX%3A52017XX0708%2801%29

**La non applicazione di una specifica disciplina per sprouts NON significa che i microgreens siano esenti dagli obblighi di sicurezza alimentare e tracciabilità.** Verificare la classificazione commerciale effettiva di ogni formato, specie e modalità di vendita con ASL/SUAP competenti.

## F. KPI e decisione varietale

Accettare in catalogo continuativo una varietà solo se:
1. nessun blocco sicurezza/microbiologia aperto;
2. resa e tempi stabili su prove replicate;
3. costo pieno incluse occupazione rack, elettricità, lavoro e resi inferiore al prezzo netto realisticamente incassabile;
4. shelf-life validata per confezione e canale;
5. domanda documentata per ciclo;
6. bilanci idrici e ambientali veri.

La decisione è **specie × canale × formato × calendario**, non “il microgreen X è sempre redditizio”.
