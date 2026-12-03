# IPOGEO-P03 — Botanica, agronomia sperimentale e SOP di coltivazione/trasformazione

**Versione:** 1.0 • **10 ottobre 2026**  
**Dominio:** coltivazione e prima lavorazione di piante officinali, aromatiche e da profumo; trasformazioni ulteriori solo quando autorizzate.  
**Riferimento qualitativo:** EMA, Guideline GACP per materiali vegetali di origine erboristica, **Revisione 1 pubblicata 12/08/2025**, con esplicita attenzione anche alla coltivazione indoor. https://www.ema.europa.eu/en/scientific-guidelines/good-agricultural-collection-practice-starting-materials-herbal-origin

## 1. Origine e identificazione botanica

La parola “officinale” non costituisce un certificato di idoneità a uso alimentare, medicinale o cosmetico. Per ogni filiera indicare:
- denominazione scientifica accettata, autori, famiglia, specie/varietà/cultivar, eventuale chemotipo;
- materiale di propagazione, provenienza, fornitori e identificazione documentata;
- parte botanica utilizzata: `folium`, `herba`, `flos`, `fructus`, ecc., con verifica normativa specifica;
- destinazione commerciale e normativa: alimento aromatico, tisana o infuso alimentare, ingrediente di prodotto soggetto a legge specifica;
- allergenicità/rischi, contaminanti, fitofarmaci autorizzati, residui, metalli pesanti, micotossine secondo rischio;
- attività distinta di raccolta da coltivazione, soprattutto per materiale spontaneo.

Un'indicazione in monografia EMA riguarda l'uso e la qualità di una sostanza vegetale in un contesto farmaceutico: **non autorizza l'impresa IPOGEO a produrre/vendere medicinali**.

## 2. Matrice delle specie candidate

| Specie botanica | Target coltura | Possibile formato | Sperimentazioni obbligatorie |
|---|---|---|---|
| *Ocimum basilicum* | lotti giovani da taglio | foglia fresca / essiccato in piccola scala | clima, resa regrowth, carica microbica, post-raccolta |
| *Mentha × piperita* | talee / tagli ripetuti | fresco e foglia essiccata | olio volatile, aroma, raccolta, contaminanti |
| *Melissa officinalis* | talee o seme | foglie fresche e secche | perdita aroma, brunitura, resa sostanza secca |
| *Salvia officinalis* | pianta madre e coltura prevalente esterna | foglia/parte verde essiccata | chemiotipi, lotti specie, sicurezza d'impiego |
| *Thymus vulgaris* | prevalente esterno | sommità aromatiche | essiccazione e standardizzazione botanica |
| *Salvia rosmarinus* (sin. *Rosmarinus officinalis*) | esterno/serra | foglie e sommità | tempo tagli, portamento, efficacia raccolta |
| *Calendula officinalis* | pilota separato | fiori essiccati | parte botanica, impiego consentito, ore/uomo, stabilità colore |

**Esclusioni espressamente iniziali**: piante psicoattive o controllate, specie non correttamente identificate, parti tossiche, raccolte spontanee senza autorizzazioni e lotti senza traccia dei trattamenti agricoli. Non dedurre un beneficio terapeutico dalla denominazione officinale.

### 2.1 Studio decisionale specie × modalità

Per ogni candidata misurare:
1. ricavo netto €/kg per canale e parte botanica;
2. tagli/anno e kg fresco vendibile/m²×anno;
3. kg secco ottenibile/kg fresco per umidità iniziale/finale;
4. manodopera minuti/kg;
5. consumo energetico kWh/kg e acqua L/kg;
6. qualifica botanica e microbiologica;
7. stagionalità forniture esterne;
8. occupazione dryer kg-giorni, sterilizzazioni e cambio lotto.

**NO-GO per coltura indoor** se, dopo prezzo commerciale documentato, il margine marginale per m²/giorno è negativo rispetto alla medesima biomassa di provenienza esterna.

## 3. Disegno di prove colturali controllate

### 3.1 Ipotesi base da falsificare

Su **144 m² equivalenti di area coltivata** (48×3 livelli), assumendo 12 raccolte equivalenti annue, utilizzazione media 80% e 2,00 kg/m²/raccolta: 2.764,8 kg grezzi/anno. I dati non sono stati misurati e non valgono per tutte le specie.

- minimo due cicli indipendenti per specie e due lotti di seme/talee;
- confronto illuminazione (DLI, PPFD) con produttività e qualità sotto temperatura/UR controllata;
- distinzione fra taglio singolo e regrowth: ogni taglio di una pianta va associato al precedente e alla storia della coltura;
- analisi di tessuti, fitopatie, fitotossicità e eventuali infestanti per substrato;
- valutazione qualità organolettica e componenti aromatiche quando richiesto dal buyer;
- quantità e deviazione standard su unità sperimentale tracciata, con controlli e repliche;
- verifica di condizioni di salute/sicurezza del personale separate dai setpoint vegetali.

### 3.2 Registro lotto

```text
botanical_lot_id,latin_taxon,cultivar,chemotype,plant_part,origin,
seed_cutting_lot,supplier_id,area_id,media_lot,water_source,
growing_recipe_rev,illumination_log,climate_log,plant_protection_log,
sown_at,transplanted_at,cut_number,harvested_at,fresh_gross_kg,
fresh_saleable_kg,diverted_to_dryer_kg,QC_status,disposal_reason
```

Le masse devono essere calcolate e pesate, non stimate da conteggi o da immagini.

## 4. Gestione fornitori e approvvigionamento esterno

**28.000 kg/anno** di biomassa fresca di terzi è una ipotesi strategica, non offerta né accordo.

Contratti minimi:
- specie, parte commerciale, luogo e metodo coltivazione, sostenibilità e diritti sulle certificazioni;
- requisiti fitosanitari e chimici, log book trattamenti, limite massimo residui applicabile;
- istruzioni di raccolta per ridurre contaminazione dal suolo, insetti, attrezzature;
- finestre di consegna con *lead time* massimo fra raccolta e ricevimento;
- temperatura trasporto, peso, lotto, umidità, eventuale accettazione differita;
- campionamento in ingresso, rifiuto e contestazione, prezzo correttivo, resi;
- responsabilità di ritiro e richiamo e contabilità dei prodotti scartati.

Prove di disponibilità stagionale: chiedere calendario settimanale, capacità picco e backup per specie. Un approvvigionamento aggregato di 28 t non è un flusso uniforme di 93 kg/giorno.

## 5. SOP sequenziali

**SOP-001 — Qualifica e ricevimento.** Verifica fornitore, documenti e origine della specie/parte, integrità, date di raccolta e trasporto, pulizia, peso su bilancia verificata, tracciabilità; quarantena lotti non conformi.

**SOP-002 — Propagazione.** Etichettatura di semi/talee e piante madri, controllo contenitori puliti e acqua, ambienti separati, densità e ricette, controllo infestanti e fitopatogeni, nessuna propagazione da specie sconosciute.

**SOP-003 — Coltivazione/ricrescita.** Setpoint per specie e fase, controllo PPFD, DLI, temperatura, UR, irrigazione, EC/pH dove necessari, note fitosanitarie, registrazione ogni raccolto e risemina/regrowth; pulizia rack e separazione aree.

**SOP-004 — Harvest.** Lavoro igienico, utensili disinfettati, taglio corretto per la parte botanica richiesta, segregazione lotti, pesatura e timestamp; allerta in caso di residui terra, insetti, muffa o corpi estranei.

**SOP-005 — Ricevimento da partner.** Cold chain/tempi secondo qualità contrattuale, controllo merci, campionamento, quarantena per presenza impurità o sospetti chimici; rifiuto dei carichi non sicuri.

**SOP-006 — Selezione e suddivisione per destinazione.** Nessuna trasformazione “automatica” da fresco a secco: decisione basata su varietà, qualità, prezzo e capacità dryer. Suddivisione sempre registrata in kg e lotto.

**SOP-007 — Essiccazione e controllo qualità.** Il ciclo viene progettato *per specie* con carico del dryer, temperatura/umidità/aria controllate, requisiti del committente, punto finale su umidità misurata o attività acqua; mass balance e perdita di qualità aromatica registrati. Evitare formulare una temperatura universale (ad es. 40°C) come obbligo valido per tutte le specie. In assenza di specifiche sicure, **non rilasciare** il lotto.

**SOP-008 — Stoccaggio secco.** Ambiente asciutto con controllo UR, infestanti, identificazione pallet/contenitore, divieto commistione lotti, FIFO/FEFO secondo shelf-life dimostrata, packaging food-grade.

**SOP-009 — Confezionamento fresco.** Shelf-life e condizioni refrigerate da validare sul prodotto specifico; carica microbica, igiene operatori, confezioni idonee, etichettatura; registrazione dei resi.

**SOP-010 — Spedizione.** Verifica ordine, SKU botanico, format commerciale autorizzato, documenti, lotto, storico temperatura per il fresco, cliente, consegna e pagamento.

**SOP-011 — Richiamo.** Test tracciabilità bilaterale `farm lot -> dryer batch -> pack lot -> buyer`; determinazione destinatari e quarantena; ruoli responsabili, simulazione e report di chiusura.

**SOP-012 — Pulizia e manutenzione.** Programma detergenti e sanitizzanti conformi all'uso, residui, line clearance fra specie, lotti e allergeni, prevenzione contaminazione crociata di aria/attrezzature; protezione lavoratori in caso di aromatici volatili e polveri.

## 6. Quality Assurance: evidenze minime

Per ciascun lotto essiccato:
- identità botanica e parte di pianta, lotto e provenienza;
- residui di pesticidi, micotossine/metalli pesanti e microbiologia secondo rischi e destinazione normativa;
- umidità / attività acqua secondo specifiche buyer e rischio di conservazione;
- corpo estraneo e purezza, tracciabilità del metodo di essiccazione;
- packaging e stabilità, eventuali composti marker su richiesta buyer e con metodologia analitica validata;
- certificato di analisi solo se ottenuto da misure di laboratorio reali.

Un'azienda che usa guide EMA GACP per migliorare la qualità **non diventa automaticamente GMP farmaceutica**. Per fornitura a farmaceutica occorre un sistema di qualità e contratti coerenti con il prodotto, la legislazione e l'acquirente.

## 7. Sostenibilità

Gli scarti di pianta, acqua di pulizia, substrati e packaging devono essere quantificati. Non presupporre che siano fertilizzanti vendibili o sottoprodotti tecnicamente idonei. La ricerca con residui di *Opuntia ficus-indica* di FIKALYNDIA parte da caratterizzazione chimica, microbiologica e prove agronomiche; non alterare il dossier master né dichiarare sinergie monetizzate.

## 8. Definition of Done agronomico

- [ ] almeno 2 prove indipendenti per specie e carico dryer;
- [ ] conversioni fresco/secco reali per specie e qualità;
- [ ] dati kg/m²/anno con prove di regrowth;
- [ ] test shelf-life fresco e secco, analisi sui lotti;
- [ ] prezzi, volumi e requisiti buyer documentati;
- [ ] schema di qualifica fornitore esterno e audit;
- [ ] GACP appropriata adottata e procedure necessarie verificate;
- [ ] rilascio QC dei primi lotti pilota.

**Stato effettivo 10/10/2026: tutte le caselle ancora aperte.**
